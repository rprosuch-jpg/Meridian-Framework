"""geminian-evals CLI entrypoint (Tier 1 lints, Tier 2 manifest/score, Tier 3 canary)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from geminian_tools.lint.runner import run_tier1_lints

from .tier2 import generate_tier2_manifest, score_tier2_results
from .tier3_canary import prepare_canary_run


def _cmd_lint(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve() if args.root else None
    report = run_tier1_lints(
        repo_root=root,
        l04_fail=args.l04_fail,
        save_report=not args.no_save,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


def _cmd_tier2_manifest(args: argparse.Namespace) -> int:
    out = Path(args.out).resolve() if args.out else None
    res = generate_tier2_manifest(pillar_filter=args.pillar, out_path=out)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def _cmd_tier2_score(args: argparse.Namespace) -> int:
    res = score_tier2_results(
        Path(args.results_dir).resolve(),
        save_baseline=args.save_baseline,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["firewall_leaks"] == 0 else 1


def _cmd_tier3_prepare(args: argparse.Namespace) -> int:
    res = prepare_canary_run()
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="geminian-evals", description="Geminian Tiered Evals CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_lint = sub.add_parser("lint", help="Run Tier 1 deterministic lints (L01..L10)")
    p_lint.add_argument("--root", default=None)
    p_lint.add_argument("--l04-fail", action="store_true")
    p_lint.add_argument("--no-save", action="store_true")
    p_lint.set_defaults(func=_cmd_lint)

    p_t2 = sub.add_parser("tier2", help="Tier 2 golden fixture replay")
    sub_t2 = p_t2.add_subparsers(dest="t2_cmd", required=True)

    p_t2m = sub_t2.add_parser("manifest", help="Generate Tier 2 fixture manifest in runtime scratch")
    p_t2m.add_argument("--pillar", default=None)
    p_t2m.add_argument("--out", default=None)
    p_t2m.set_defaults(func=_cmd_tier2_manifest)

    p_t2s = sub_t2.add_parser("score", help="Score Tier 2 JSON verdict outputs")
    p_t2s.add_argument("results_dir")
    p_t2s.add_argument("--save-baseline", action="store_true")
    p_t2s.set_defaults(func=_cmd_tier2_score)

    p_t3 = sub.add_parser("tier3", help="Tier 3 synthetic canary run")
    sub_t3 = p_t3.add_subparsers(dest="t3_cmd", required=True)
    p_t3p = sub_t3.add_parser("prepare", help="Create frozen synthetic canary run in runtime scratch")
    p_t3p.set_defaults(func=_cmd_tier3_prepare)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
