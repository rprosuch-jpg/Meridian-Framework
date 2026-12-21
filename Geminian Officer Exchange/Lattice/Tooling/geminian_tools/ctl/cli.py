"""geminian-ctl CLI: extract, slice, validate, validate-json, hash, backfill, registry, generate-schemas."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from geminian_tools.models import MODEL_REGISTRY
from geminian_tools.paths import (
    resolve_geminian_root,
    resolve_runtime_root,
    resolve_tooling_root,
)

from .backfill import backfill_checkpoint, render_backfill_markdown
from .extract import ExtractionError, extract_blocks_from_file
from .hashing import sha256_file
from .profiles import FirewallError, check_profile_access, shape_for_profile
from .registry import find_current_registries, parse_registry_file
from .validate import validate_checkpoint_file, validate_json_payload


def _emit(obj: Any) -> None:
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def _cmd_extract(args: argparse.Namespace) -> int:
    cp = Path(args.checkpoint)
    if not cp.is_file():
        print(f"ERROR: checkpoint not found: {cp}", file=sys.stderr)
        return 2
    requested: list[str] = args.block
    if args.profile:
        try:
            check_profile_access(args.profile, requested)
        except FirewallError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    try:
        blocks = extract_blocks_from_file(cp)
    except ExtractionError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    missing = [b for b in requested if b not in blocks]
    if missing:
        print(f"ERROR: missing block(s) {missing} in {cp}", file=sys.stderr)
        return 1

    payload = {b: blocks[b].data for b in requested}
    if args.profile:
        payload = shape_for_profile(args.profile, payload, officer=args.officer)
    _emit(payload)
    return 0


def _cmd_slice(args: argparse.Namespace) -> int:
    cp = Path(args.checkpoint)
    if not cp.is_file():
        print(f"ERROR: checkpoint not found: {cp}", file=sys.stderr)
        return 2
    try:
        blocks = extract_blocks_from_file(cp)
    except ExtractionError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.block not in blocks:
        print(f"ERROR: block '{args.block}' not found in {cp}", file=sys.stderr)
        return 1
    blk = blocks[args.block]
    _emit({"block": blk.name, "start_line": blk.start_line, "end_line": blk.end_line})
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    cp = Path(args.checkpoint)
    if not cp.is_file():
        print(f"ERROR: checkpoint not found: {cp}", file=sys.stderr)
        return 2
    repo_root = None
    try:
        repo_root = resolve_geminian_root()
    except FileNotFoundError:
        pass
    res = validate_checkpoint_file(cp, repo_root=repo_root, strict=args.strict)
    _emit(res.to_dict())
    return 0 if res.ok else 1


def _cmd_validate_json(args: argparse.Namespace) -> int:
    if args.file == "-" or args.file is None:
        raw = sys.stdin.read()
    else:
        p = Path(args.file)
        if not p.is_file():
            print(f"ERROR: file not found: {p}", file=sys.stderr)
            return 2
        raw = p.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        _emit({"ok": False, "errors": [f"JSON parse error: {exc}"]})
        return 1
    errors = validate_json_payload(args.model, data)
    _emit({"ok": len(errors) == 0, "model": args.model, "errors": errors})
    return 0 if not errors else 1


def _cmd_hash(args: argparse.Namespace) -> int:
    p = Path(args.file)
    if not p.is_file():
        print(f"ERROR: file not found: {p}", file=sys.stderr)
        return 2
    digest = sha256_file(p)
    _emit({"file": str(p), "sha256": digest})
    return 0


def _cmd_backfill(args: argparse.Namespace) -> int:
    cp = Path(args.checkpoint)
    if not cp.is_file():
        print(f"ERROR: checkpoint not found: {cp}", file=sys.stderr)
        return 2
    repo_root = resolve_geminian_root()
    runtime_root = resolve_runtime_root(repo_root)
    out_path = Path(args.out).resolve()

    # Refuse writing anywhere inside GEMINIAN_ROOT except inside runtime_root
    try:
        out_path.relative_to(repo_root)
        inside_repo = True
    except ValueError:
        inside_repo = False
    try:
        out_path.relative_to(runtime_root)
        inside_runtime = True
    except ValueError:
        inside_runtime = False

    if inside_repo and not inside_runtime:
        print(
            f"ERROR: backfill refuses --out inside GEMINIAN_ROOT outside runtime scratch: {out_path}",
            file=sys.stderr,
        )
        return 2

    blocks, gaps = backfill_checkpoint(cp, repo_root)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = render_backfill_markdown(blocks, gaps)
    out_path.write_text(rendered, encoding="utf-8")
    res = validate_checkpoint_file(out_path, repo_root=repo_root, strict=False)
    _emit(
        {
            "ok": res.ok,
            "source": str(cp),
            "out": str(out_path),
            "gaps_count": len(gaps),
            "gaps": gaps,
            "validation": res.to_dict(),
        }
    )
    return 0 if res.ok else 1


def _cmd_registry(args: argparse.Namespace) -> int:
    repo_root = resolve_geminian_root()
    regs = find_current_registries(repo_root)
    if len(regs) != 1:
        print(f"ERROR: expected 1 CURRENT Canonical Registry, found {len(regs)}", file=sys.stderr)
        return 1
    version, entries = parse_registry_file(regs[0])
    payload = {
        "registry_file": regs[0].relative_to(repo_root).as_posix(),
        "version": version,
        "count": len(entries),
        "entries": [e.to_dict() for e in entries],
    }
    _emit(payload)
    return 0


def _cmd_generate_schemas(args: argparse.Namespace) -> int:
    out_dir = Path(args.out) if args.out else (resolve_tooling_root() / "schemas")
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    for name, model_cls in sorted(MODEL_REGISTRY.items()):
        schema = model_cls.model_json_schema(by_alias=True)
        target = out_dir / f"{name}.schema.json"
        target.write_text(json.dumps(schema, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(str(target))
    _emit({"ok": True, "count": len(written), "files": written})
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="geminian-ctl", description="Geminian control-plane CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_ext = sub.add_parser("extract", help="Extract control blocks (with optional profile)")
    p_ext.add_argument("checkpoint")
    p_ext.add_argument("--block", action="append", required=True)
    p_ext.add_argument("--profile", default=None)
    p_ext.add_argument("--officer", default=None)
    p_ext.set_defaults(func=_cmd_extract)

    p_slc = sub.add_parser("slice", help="Return 1-based line range of a control block")
    p_slc.add_argument("checkpoint")
    p_slc.add_argument("--block", required=True)
    p_slc.set_defaults(func=_cmd_slice)

    p_val = sub.add_parser("validate", help="Validate all control blocks in a checkpoint")
    p_val.add_argument("checkpoint")
    p_val.add_argument("--strict", action="store_true")
    p_val.set_defaults(func=_cmd_validate)

    p_vj = sub.add_parser("validate-json", help="Validate a JSON payload against a model")
    p_vj.add_argument("--model", required=True)
    p_vj.add_argument("file", nargs="?", default="-")
    p_vj.set_defaults(func=_cmd_validate_json)

    p_hash = sub.add_parser("hash", help="Compute exact-byte SHA-256 of a file")
    p_hash.add_argument("file")
    p_hash.set_defaults(func=_cmd_hash)

    p_bf = sub.add_parser("backfill", help="Dry-run backfill of legacy checkpoint to runtime scratch")
    p_bf.add_argument("checkpoint")
    p_bf.add_argument("--out", required=True)
    p_bf.set_defaults(func=_cmd_backfill)

    p_reg = sub.add_parser("registry", help="Derive JSON inventory from CURRENT Canonical Registry")
    p_reg.add_argument("--json", action="store_true", dest="as_json")
    p_reg.set_defaults(func=_cmd_registry)

    p_gs = sub.add_parser("generate-schemas", help="Generate JSON Schema files from Pydantic models")
    p_gs.add_argument("--out", default=None)
    p_gs.set_defaults(func=_cmd_generate_schemas)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
