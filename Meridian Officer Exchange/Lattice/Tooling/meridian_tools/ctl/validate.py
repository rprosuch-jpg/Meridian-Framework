"""Validation of control blocks, cross-block invariants, and single-home prose checks."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from meridian_tools.models import (
    BastionBrief,
    Firewalls,
    MODEL_REGISTRY,
    Phase4Verdicts,
    Phase5Receipt,
    RunContract,
)

from .extract import ExtractionError, extract_blocks_from_text, strip_control_blocks

_SHA_IN_PROSE_RE = re.compile(r"\b[0-9a-fA-F]{64}\b")
_RUN_ID_PROSE_RE = re.compile(r"\*\*Run ID:\*\*\s*`?([A-Za-z0-9_.-]+)`?")


@dataclass
class ValidationResult:
    ok: bool
    legacy_skipped: bool = False
    blocks_found: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "legacy_skipped": self.legacy_skipped,
            "blocks_found": self.blocks_found,
            "errors": self.errors,
            "warnings": self.warnings,
        }


def validate_json_payload(model_name: str, payload: Any) -> list[str]:
    """Validate an arbitrary decoded JSON payload against a registered model."""
    if model_name not in MODEL_REGISTRY:
        return [f"Unknown model '{model_name}'. Valid: {sorted(MODEL_REGISTRY)}"]
    model_cls = MODEL_REGISTRY[model_name]
    try:
        model_cls.model_validate(payload)
        return []
    except ValidationError as exc:
        errs: list[str] = []
        for e in exc.errors():
            loc = ".".join(str(x) for x in e.get("loc", ()))
            errs.append(f"{loc or '<root>'}: {e.get('msg')}")
        return errs


def validate_checkpoint_text(
    text: str,
    *,
    repo_root: Path | None = None,
    strict: bool = False,
) -> ValidationResult:
    """Validate all control blocks and cross-block invariants in checkpoint text."""
    try:
        blocks = extract_blocks_from_text(text)
    except ExtractionError as exc:
        return ValidationResult(ok=False, errors=[str(exc)])

    if not blocks:
        return ValidationResult(ok=True, legacy_skipped=True)

    errors: list[str] = []
    warnings: list[str] = []
    parsed: dict[str, Any] = {}

    for name, blk in blocks.items():
        if name not in MODEL_REGISTRY:
            errors.append(f"Unknown control block name 'meridian:{name}' at line {blk.start_line}")
            continue
        model_cls = MODEL_REGISTRY[name]
        try:
            parsed[name] = model_cls.model_validate(blk.data)
        except ValidationError as exc:
            for e in exc.errors():
                loc = ".".join(str(x) for x in e.get("loc", ()))
                errors.append(f"{name}.{loc or '<root>'}: {e.get('msg')}")

    # Cross-block invariants
    rc: RunContract | None = parsed.get("run_contract")
    fw: Firewalls | None = parsed.get("firewalls")
    bb: BastionBrief | None = parsed.get("bastion_brief")
    p4: Phase4Verdicts | None = parsed.get("phase4_verdicts")
    p5: Phase5Receipt | None = parsed.get("phase5_receipt")

    run_ids: dict[str, str] = {}
    if rc:
        run_ids["run_contract"] = rc.run_id
    if fw:
        run_ids["firewalls"] = fw.run_id
    if bb:
        run_ids["bastion_brief"] = bb.run_id
    if p4:
        for idx, v in enumerate(p4.root):
            run_ids[f"phase4_verdicts[{idx}]"] = v.run_id
    if p5:
        run_ids["phase5_receipt"] = p5.run_id

    if len(set(run_ids.values())) > 1:
        errors.append(f"Cross-block run_id mismatch: {run_ids}")

    # Pinned source existence check when repo_root is provided
    if rc and repo_root is not None:
        for src in rc.pinned_sources:
            if not (repo_root / src.path).exists():
                msg = f"run_contract pinned_source missing on disk: {src.path}"
                if strict:
                    errors.append(msg)
                else:
                    warnings.append(msg)

    # Bastion fulfillment completeness when phase.current >= 3
    if rc and bb and rc.phase.current >= 3:
        unfilled = [a.id for a in bb.assignments if not a.fulfillment_note]
        if unfilled:
            errors.append(
                f"phase.current={rc.phase.current} >= 3 requires non-null fulfillment_note "
                f"for all bastion_brief assignments; missing: {unfilled}"
            )

    # Phase 4 -> Phase 5 SHA chain
    if p4 and p4.root and p5:
        max_round = max(v.round for v in p4.root)
        last_round_shas = {v.manuscript_sha256 for v in p4.root if v.round == max_round}
        if len(last_round_shas) > 1:
            errors.append(
                f"phase4_verdicts round {max_round} has inconsistent manuscript_sha256 values"
            )
        elif last_round_shas and p5.manuscript_sha256 not in last_round_shas:
            errors.append(
                f"phase5_receipt.manuscript_sha256 ({p5.manuscript_sha256}) does not match "
                f"last phase4_verdicts round ({next(iter(last_round_shas))})"
            )

    # Single-home prose contradiction check (L06)
    prose_only = strip_control_blocks(text)
    if rc:
        for m in _RUN_ID_PROSE_RE.finditer(prose_only):
            if m.group(1) != rc.run_id:
                errors.append(
                    f"Single-home contradiction: prose Run ID '{m.group(1)}' != "
                    f"run_contract.run_id '{rc.run_id}'"
                )
    if p5:
        prose_shas = {s.lower() for s in _SHA_IN_PROSE_RE.findall(prose_only)}
        known_shas = {p5.manuscript_sha256}
        if bb:
            known_shas.add(bb.manuscript_sha256)
        if p4:
            known_shas.update(v.manuscript_sha256 for v in p4.root)
        stray_shas = prose_shas - known_shas
        if stray_shas:
            errors.append(
                f"Single-home contradiction: prose cites SHA-256 not present in control blocks: "
                f"{sorted(stray_shas)}"
            )

    return ValidationResult(
        ok=len(errors) == 0,
        legacy_skipped=False,
        blocks_found=list(blocks.keys()),
        errors=errors,
        warnings=warnings,
    )


def validate_checkpoint_file(
    path: Path,
    *,
    repo_root: Path | None = None,
    strict: bool = False,
) -> ValidationResult:
    text = path.read_text(encoding="utf-8")
    return validate_checkpoint_text(text, repo_root=repo_root, strict=strict)
