"""Best-effort read-only backfill parser for legacy Markdown checkpoints (dry run only)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from geminian_tools.models import (
    AnchorItem,
    BastionAssignment,
    BastionBrief,
    CharacterAction,
    CharacterPin,
    Firewalls,
    HardConstraint,
    Phase4Verdict,
    Phase4Verdicts,
    Phase5Receipt,
    PhaseState,
    PinnedSource,
    RunContract,
)

from .hashing import sha256_file

_ZERO_SHA = "0" * 64
_SHA_RE = re.compile(r"\b([0-9a-fA-F]{64})\b")
_BACKTICK_PATH_RE = re.compile(r"`([^`]+?\.md)`")


def _extract_field(text: str, label: str) -> str | None:
    m = re.search(rf"\*\*{re.escape(label)}:\*\*\s*`?([^`\r\n]+?)`?\s*$", text, re.MULTILINE)
    return m.group(1).strip() if m else None


def _split_top_sections(text: str) -> dict[str, str]:
    """Split by ## N. headings into a dict keyed by lowercase heading text."""
    sections: dict[str, str] = {}
    current_key = "__header__"
    buf: list[str] = []
    for line in text.splitlines():
        if re.match(r"^##\s+\d+\.", line):
            sections[current_key] = "\n".join(buf)
            current_key = line.lstrip("#").strip().lower()
            buf = [line]
        else:
            buf.append(line)
    sections[current_key] = "\n".join(buf)
    return sections


def _find_section(sections: dict[str, str], *keywords: str) -> str:
    for k, v in sections.items():
        if all(kw in k for kw in keywords):
            return v
    return ""


def backfill_checkpoint(
    checkpoint_path: Path,
    repo_root: Path,
) -> tuple[dict[str, Any], list[str]]:
    """Parse a legacy Markdown checkpoint into validated control blocks + parse gaps."""
    text = checkpoint_path.read_text(encoding="utf-8")
    sections = _split_top_sections(text)
    gaps: list[str] = []

    run_id = _extract_field(text, "Run ID") or checkpoint_path.stem.replace("_CHECKPOINT", "")
    created = _extract_field(text, "Date") or "UNKNOWN"
    stage_str = _extract_field(text, "Current Stage") or "CLOSED / ACCEPTED & CLEANED"

    ms_rel = _extract_field(text, "Manuscript File")
    cp_rel = _extract_field(text, "Checkpoint File") or checkpoint_path.resolve().relative_to(
        repo_root.resolve()
    ).as_posix()
    if not ms_rel:
        ms_rel = cp_rel.replace("_CHECKPOINT.md", "_MANUSCRIPT.md")
        gaps.append("Manuscript File header not found; inferred from checkpoint path")

    sec1 = _find_section(sections, "minimal deployment") or _find_section(sections, "pinned")
    reg_m = re.search(r"Canonical Registry\s+(v\d+\.\d+)", sec1 or text)
    reg_ver = reg_m.group(1) if reg_m else "UNKNOWN"
    if reg_ver == "UNKNOWN":
        gaps.append("Canonical Registry version not found in §1")

    pinned_sources: list[PinnedSource] = []
    for line in sec1.splitlines():
        pm = re.search(r"`([^`]+)`:\s*`([^`]+\.md)`", line)
        if pm:
            role = pm.group(1).strip()
            path = pm.group(2).strip().replace("\\", "/")
            if "/" not in path:
                continue
            vm = re.search(r"(v\d+\.\d+)", path)
            pinned_sources.append(
                PinnedSource(
                    role=role,
                    path=path,
                    owner="Lattice",
                    release=vm.group(1) if vm else "CURRENT",
                )
            )
    if not pinned_sources:
        gaps.append("No inline role:path pinned sources matched in §1; added fallback registry pin")
        pinned_sources.append(
            PinnedSource(
                role="Canonical Registry",
                path=f"Geminian — Governance Sources/Canonical Registry {reg_ver} — CURRENT.md",
                owner="Archibald",
                release=reg_ver,
            )
        )

    characters: list[CharacterPin] = []
    for line in sec1.splitlines():
        cm = re.match(r"^\s*-\s+\*\*([A-Za-z0-9 _-]+):\*\*\s*(.+)$", line)
        if cm and cm.group(1).strip() not in (
            "Governing Runtime",
            "Commissioned Conception & Blueprint Input",
            "Participating Character & Vehicle Authorities",
            "Triggered Conditional Supports Loaded",
        ):
            cname = cm.group(1).strip()
            paths = [p.replace("\\", "/") for p in _BACKTICK_PATH_RE.findall(cm.group(2))]
            if paths:
                dossiers = [p for p in paths if "Mechanical" not in p and "Vehicle Sheet" not in p]
                sheets = [p for p in paths if "Mechanical" in p or "Vehicle Sheet" in p]
                characters.append(
                    CharacterPin(
                        name=cname,
                        dossier_paths=dossiers,
                        sheet_path=sheets[0] if sheets else None,
                    )
                )

    phase_num = 5 if "CLOSED" in stage_str.upper() or "PHASE 5" in stage_str.upper() else 4
    rc = RunContract(
        run_id=run_id,
        created=created,
        registry_version=reg_ver,
        manuscript_path=ms_rel.replace("\\", "/"),
        checkpoint_path=cp_rel.replace("\\", "/"),
        pinned_sources=pinned_sources,
        characters=characters,
        phase=PhaseState(current=phase_num, status=stage_str),
    )

    # §2 Firewalls & Anchors
    sec2 = _find_section(sections, "firewall") or _find_section(sections, "anchor")
    anchors: list[AnchorItem] = []
    constraints: list[HardConstraint] = []
    a_idx = 1
    c_idx = 1
    in_fw = False
    for line in sec2.splitlines():
        if "Hard Firewall" in line:
            in_fw = True
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            anchors.append(
                AnchorItem(
                    id=f"A{a_idx}",
                    text=re.sub(r"^\s*\d+\.\s+", "", line).strip()[:240],
                    owner="Director",
                    binding=True,
                )
            )
            a_idx += 1
        elif in_fw and re.match(r"^\s*-\s+", line):
            constraints.append(
                HardConstraint(
                    id=f"HC{c_idx}",
                    domain="canon",
                    text=re.sub(r"^\s*-\s+", "", line).strip()[:240],
                )
            )
            c_idx += 1
    if not anchors:
        gaps.append("No numbered Core Prescribed Anchors parsed from §2")
    fw = Firewalls(
        run_id=run_id,
        scourge_visible_blocks=["run_contract", "firewalls"],
        anchors=anchors,
        hard_constraints=constraints,
    )

    # Manuscript SHA
    ms_abs = repo_root / rc.manuscript_path
    actual_sha = sha256_file(ms_abs) if ms_abs.is_file() else _ZERO_SHA
    header_shas = _SHA_RE.findall(text)
    cleared_sha = header_shas[0].lower() if header_shas else actual_sha

    # §5 Bastion brief
    sec5 = _find_section(sections, "bastion")
    assignments: list[BastionAssignment] = []
    if sec5:
        if re.search(r"^#\s+BASTION", sec5, re.MULTILINE):
            gaps.append("Heading drift detected in §5: nested top-level '#' heading (B31 pattern)")
        if re.search(r"^###\s+5\.\d+", sec5, re.MULTILINE):
            gaps.append("Heading drift detected in §5: '### 5.x' numbering")
        elif re.search(r"^####\s+\d+\.", sec5, re.MULTILINE):
            gaps.append("Heading drift detected in §5: '#### 1./2./3.' numbering")

        # Extract assignments loosely from bold numbered/bulleted items
        assign_matches = re.findall(
            r"(?:^[-*]\s+|\n\d+\.\s+)\*\*([^*]+)\*\*:?\s*([^\n]+)", sec5
        )
        for idx, (title, body) in enumerate(assign_matches[:8], start=1):
            if any(k in title.lower() for k in ("fulfill", "preserve", "note")):
                continue
            assignments.append(
                BastionAssignment(
                    id=f"BA{idx}",
                    movement=title.strip()[:80],
                    dramatic_force=body.strip()[:160],
                    binding_constraint=body.strip()[:200],
                    fulfillment_note="Legacy backfill: fulfilled in Phase 2 (see prose log)",
                )
            )
    if not assignments:
        gaps.append("Bastion assignments could not be structured reliably from §5 prose; emitted placeholder")
        assignments.append(
            BastionAssignment(
                id="BA1",
                movement="Legacy §5",
                dramatic_force="Unstructured legacy Bastion brief",
                binding_constraint="See legacy checkpoint §5",
                fulfillment_note="Legacy backfill",
            )
        )
    bb = BastionBrief(
        run_id=run_id,
        manuscript_sha256=cleared_sha,
        arc_diagnosis="Backfilled from legacy §5 Bastion Dramatic Direction Brief",
        preserve_anchors=["See legacy §5 Preserve Anchors"],
        assignments=assignments,
    )

    # Phase 4 verdicts (note B32 put Phase 4 in ## 6!)
    sec_p4 = _find_section(sections, "phase 4")
    if sec_p4 and sec_p4.lstrip().startswith("## 6."):
        gaps.append("Heading drift detected: Phase 4 section is numbered '## 6.' instead of '## 7.' (Phase 3 omitted)")
    p4_list: list[Phase4Verdict] = []
    spec_codes = [
        ("Forge", "CHARACTER-CANON OK"),
        ("Atlas", "LORE OK"),
        ("Rufus", "MECHANICS OK"),
        ("Scourge", "PROSE OK / INQUISITION CLEAR"),
    ]
    for spec, code in spec_codes:
        if code in sec_p4 or f"**{spec}" in sec_p4:
            p4_list.append(
                Phase4Verdict(
                    run_id=run_id,
                    round=1,
                    specialist=spec,  # type: ignore[arg-type]
                    manuscript_path=rc.manuscript_path,
                    manuscript_sha256=cleared_sha,
                    verdict="OK",
                    verdict_code=code,  # type: ignore[arg-type]
                    blocking_charges=[],
                    modified_scenes_checked=[],
                    candidate_deltas=[],
                )
            )
        else:
            gaps.append(f"Phase 4 verdict for {spec} not matched in Phase 4 section")
    p4 = Phase4Verdicts(root=p4_list)

    # Phase 5 receipt
    sec_p5 = _find_section(sections, "phase 5")
    if not sec_p5:
        gaps.append("No dedicated '## 8. Phase 5' section found (legacy closure may be absent or inline)")
    char_actions: list[CharacterAction] = []
    for ch in characters:
        if ch.dossier_paths:
            char_actions.append(
                CharacterAction(
                    character=ch.name,
                    officer="Forge",
                    action="patched",
                    target_path=ch.dossier_paths[0],
                    slice_verified=True,
                )
            )
    p5 = Phase5Receipt(
        run_id=run_id,
        manuscript_sha256=cleared_sha,
        acceptance_basis="standing_waiver",
        character_actions=char_actions,
        index_update_required=False,
        gdoc_residue_found=0,
        closure_state="CLOSED / ACCEPTED & CLEANED",
        escalations=[],
    )

    blocks = {
        "run_contract": rc.model_dump(by_alias=True),
        "firewalls": fw.model_dump(by_alias=True),
        "bastion_brief": bb.model_dump(by_alias=True),
        "phase4_verdicts": p4.model_dump(by_alias=True),
        "phase5_receipt": p5.model_dump(by_alias=True),
    }
    return blocks, gaps


def render_backfill_markdown(blocks: dict[str, Any], gaps: list[str]) -> str:
    parts = ["# BACKFILL DRY-RUN OUTPUT (NON-OPERATIVE)", ""]
    if gaps:
        parts.append("## Parse Gaps Logged")
        for g in gaps:
            parts.append(f"- {g}")
        parts.append("")
    for name, payload in blocks.items():
        parts.append(f"## {name}")
        parts.append(f"```json geminian:{name}")
        parts.append(json.dumps(payload, indent=2, ensure_ascii=False))
        parts.append("```")
        parts.append("")
    return "\n".join(parts)
