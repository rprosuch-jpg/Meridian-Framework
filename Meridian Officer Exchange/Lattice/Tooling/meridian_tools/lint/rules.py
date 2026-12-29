"""Deterministic Tier 1 lint rules L01 through L12."""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from meridian_tools.ctl.extract import extract_blocks_from_file
from meridian_tools.ctl.profiles import PROFILE_ALLOWLISTS
from meridian_tools.ctl.registry import find_current_registries, parse_registry_file
from meridian_tools.ctl.validate import validate_checkpoint_file
from meridian_tools.paths import resolve_tooling_root

_VERSION_TOKEN_RE = re.compile(r"\bv\d+\.\d+\b")
_VALE_RE = re.compile(r"\bVale\b")
_MURMUR_RE = re.compile(r"\bmurmur\w*\b", re.IGNORECASE)
_NOT_X_DASH_Y_RE = re.compile(r"\bNot\s+[^.\n—]{1,40}—[^.\n]{1,40}", re.IGNORECASE)
_INBOX_RE = re.compile(
    r"^TO_[A-Z0-9]+_FROM_[A-Z0-9]+__[a-zA-Z0-9_-]+__\d{8}__(OPEN|RESPONSE|RESOLVED|BLOCKED|TEST|ACTION_REQUIRED)\.md$"
)
_ROLE_VERSION_STRIP_RE = re.compile(r"\s+v\d+(?:\.\d+)*\b", re.IGNORECASE)
_CLOSED_MARKER_RE = re.compile(
    r"(CLOSED\s*/\s*ACCEPTED\s*&\s*CLEANED|Human-accepted|HUMAN ACCEPTED|PRODUCTION CLOSED|PHASE 5 COMPLETE|FINAL ACCEPTED)",
    re.IGNORECASE,
)

_HEAVY_DIR_NAMES = {"__pycache__", ".pytest_cache", "venv", ".venv"}
_HEAVY_EXTS = {".sqlite", ".sqlite3", ".npy", ".onnx"}
_REG_MAX_BYTES = 25_000
_REG_MAX_TRIGGER_CHARS = 120
_SKILL_MAX_BYTES = 5_632
_CORE_BOOT_MAX_BYTES = 78_000
_SINGLE_READ_MAX_BYTES = 46_080
_REG_RELEASE_BULLET_RE = re.compile(r"^\s*-\s+\*\*v\d+\.\d+\b")
_REG_INVENTORY_ROW_RE = re.compile(r"^\s*-\s+.+\|\s+.+\|\s+`[^`]+`\s+\|\s+.+\|\s+(.*)$")
_REG_CHANGELOG_PHRASE_RE = re.compile(
    r"\b(preserves\s+v\d+\.\d+|replaces\s+v\d+\.\d+|adds\s+Stage\s+\d|closes\s+.{1,40}\bgaps)\b",
    re.IGNORECASE,
)
_RETIRED_AUTHORITY_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Project Topology & Handoff Map", re.compile(r"\bProject\s+Topology\s*&\s*Handoff\s+Map\b", re.IGNORECASE)),
)


@dataclass
class LintFinding:
    rule_id: str
    severity: str  # "FAIL" | "WARN" | "INFO"
    message: str
    path: str | None = None
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        d: dict[str, Any] = {
            "rule_id": self.rule_id,
            "severity": self.severity,
            "message": self.message,
        }
        if self.path:
            d["path"] = self.path
        if self.details:
            d["details"] = self.details
        return d


def _rel(p: Path, root: Path) -> str:
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(p)


def _is_under_runtime(p: Path, root: Path) -> bool:
    runtime = (root / ".meridian_runtime").resolve()
    try:
        p.resolve().relative_to(runtime)
        return True
    except ValueError:
        return False


def _load_exemptions(root: Path, key: str = "l05_negative_canon_exempt_paths") -> set[str]:
    try:
        ex_path = resolve_tooling_root(root) / "evals" / "lint_exemptions.json"
        if ex_path.is_file():
            data = json.loads(ex_path.read_text(encoding="utf-8"))
            return set(data.get(key, []))
    except Exception:
        pass
    return set()


def check_l01_registry_paths(root: Path) -> list[LintFinding]:
    regs = find_current_registries(root)
    if len(regs) != 1:
        return []  # Reported by L02
    _, entries = parse_registry_file(regs[0])
    findings: list[LintFinding] = []
    for e in entries:
        target = root / e.workspace_path
        if not target.exists():
            findings.append(
                LintFinding(
                    rule_id="L01",
                    severity="FAIL",
                    message=f"Registry path missing on disk for role '{e.source_role}'",
                    path=e.workspace_path,
                )
            )
    return findings


def check_l02_single_current(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    regs = find_current_registries(root)
    if len(regs) != 1:
        findings.append(
            LintFinding(
                rule_id="L02",
                severity="FAIL",
                message=f"Expected exactly 1 CURRENT Canonical Registry, found {len(regs)}",
                details={"found": [_rel(r, root) for r in regs]},
            )
        )

    # Check active lanes for competing CURRENT siblings sharing the same role stem
    lanes: list[Path] = []
    gov = root / "Meridian — Governance Sources"
    if gov.is_dir():
        lanes.append(gov)
    ex = root / "Meridian Officer Exchange"
    if ex.is_dir():
        lanes.append(ex)
        for p in ex.rglob("Active Sources"):
            if p.is_dir() and "Archive" not in p.parts:
                lanes.append(p)
        prod = ex / "Lattice" / "Production Artifacts"
        if prod.is_dir():
            for p in prod.iterdir():
                if p.is_dir():
                    lanes.append(p)

    for lane in lanes:
        stems: dict[str, list[str]] = {}
        for f in lane.iterdir():
            if not f.is_file() or f.suffix.lower() != ".md":
                continue
            if "CURRENT" not in f.name:
                continue
            stem = _ROLE_VERSION_STRIP_RE.sub("", f.stem).strip()
            stem = re.sub(r"\s+", " ", stem)
            stems.setdefault(stem, []).append(f.name)
        for stem, names in stems.items():
            if len(names) > 1:
                findings.append(
                    LintFinding(
                        rule_id="L02",
                        severity="FAIL",
                        message=f"Competing CURRENT files for role stem '{stem}' in {_rel(lane, root)}",
                        path=_rel(lane, root),
                        details={"files": sorted(names)},
                    )
                )
    return findings


def _walk_repo(root: Path, *, skip_archives: bool = False):
    """Fast os.walk pruning .meridian_runtime (and optionally historical Archive lanes)."""
    for dirpath, dirnames, filenames in os.walk(root):
        cur = Path(dirpath)
        pruned: list[str] = []
        for d in dirnames:
            if d == ".meridian_runtime":
                continue
            if skip_archives and d == "Archive":
                continue
            pruned.append(d)
        dirnames[:] = pruned
        yield cur, dirnames, filenames


def check_l03_gdoc_stubs(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    for cur, _, filenames in _walk_repo(root, skip_archives=True):
        for fn in sorted(filenames):
            if fn.lower().endswith(".gdoc"):
                findings.append(
                    LintFinding(
                        rule_id="L03",
                        severity="WARN",
                        message="Stray .gdoc stub detected in active lane (report to Archibald; do not delete)",
                        path=_rel(cur / fn, root),
                    )
                )
    return findings


def check_l04_hardcoded_versions(root: Path, *, fail_mode: bool = False) -> list[LintFinding]:
    sev = "FAIL" if fail_mode else "WARN"
    findings: list[LintFinding] = []

    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for sk in sorted(skills_dir.glob("*/SKILL.md")):
            # Exclude external non-Meridian personal assistant skill (Iris)
            if sk.parent.name.lower() == "iris":
                continue
            hits: list[str] = []
            for ln in sk.read_text(encoding="utf-8").splitlines():
                if "retired" in ln.lower() or "provenance" in ln.lower():
                    continue
                hits.extend(_VERSION_TOKEN_RE.findall(ln))
            if hits:
                findings.append(
                    LintFinding(
                        rule_id="L04",
                        severity=sev,
                        message=f"Hardcoded version string(s) in skill: {sorted(set(hits))}",
                        path=_rel(sk, root),
                    )
                )

    ex_dir = root / "Meridian Officer Exchange"
    if ex_dir.is_dir():
        for emap in sorted(ex_dir.glob("*Source Dependency & Handoff Map*CURRENT.md")):
            lines = emap.read_text(encoding="utf-8").splitlines()
            # Skip top header block (lines 1..10) which carries self-version & release scope
            body_hits: list[str] = []
            for idx, line in enumerate(lines[10:], start=11):
                if "Retired" in line or "provenance" in line.lower():
                    continue
                for m in _VERSION_TOKEN_RE.findall(line):
                    body_hits.append(f"L{idx}:{m}")
            if body_hits:
                findings.append(
                    LintFinding(
                        rule_id="L04",
                        severity=sev,
                        message=f"Hardcoded version string(s) in Exchange Map standing prose: {body_hits[:8]}",
                        path=_rel(emap, root),
                        details={"count": len(body_hits)},
                    )
                )
    return findings


def check_l05_negative_canon_vale(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    exempt = _load_exemptions(root)
    prose_dir = root / "Meridian — Prose"
    if not prose_dir.is_dir():
        return findings

    for f in sorted(prose_dir.rglob("*.md")):
        name = f.name
        if not (name.endswith("_MANUSCRIPT.md") or "Blueprint" in name):
            continue
        rel = _rel(f, root)
        if rel in exempt:
            continue
        text = f.read_text(encoding="utf-8")
        # Ignore negative-canon guardrail mentions like 'zero "Vale"' or 'no "Vale"'
        hits: list[int] = []
        for idx, line in enumerate(text.splitlines(), start=1):
            if _VALE_RE.search(line):
                low = line.lower()
                if any(
                    tok in low
                    for tok in ('zero "vale"', "zero 'vale'", 'no "vale"', "no 'vale'", "prohibiting", "negative canon", "firewall")
                ):
                    continue
                hits.append(idx)
        if hits:
            # Check sibling checkpoint / historical folder naming for CLOSED status
            is_closed = (
                "Book — Human-Accepted Scripts" in rel
                or bool(re.search(r"2026-11-|Ripley [1-6]|Lamarqe|B1[4-9]|B2[0-9]|B3[0-3]", rel))
            )
            if not is_closed:
                for cp in f.parent.glob("*_CHECKPOINT.md"):
                    if _CLOSED_MARKER_RE.search(cp.read_text(encoding="utf-8")):
                        is_closed = True
                        break
            findings.append(
                LintFinding(
                    rule_id="L05",
                    severity="WARN" if is_closed else "FAIL",
                    message=f"Negative-canon '\\bVale\\b' hit(s) at lines {hits[:10]}",
                    path=rel,
                    details={"lines": hits, "closed_run": is_closed},
                )
            )
    return findings


def check_l06_checkpoint_blocks(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    prose_dir = root / "Meridian — Prose"
    if not prose_dir.is_dir():
        return findings

    for cp in sorted(prose_dir.rglob("*_CHECKPOINT.md")):
        text = cp.read_text(encoding="utf-8")
        is_closed = bool(_CLOSED_MARKER_RE.search(text))
        res = validate_checkpoint_file(cp, repo_root=root, strict=False)
        if res.legacy_skipped:
            continue
        if not res.ok:
            findings.append(
                LintFinding(
                    rule_id="L06",
                    severity="WARN" if is_closed else "FAIL",
                    message=f"Control-block validation failed ({len(res.errors)} error(s))",
                    path=_rel(cp, root),
                    details={"errors": res.errors},
                )
            )
    return findings


def check_l07_firewall_integrity(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    if "bastion_brief" in PROFILE_ALLOWLISTS.get("scourge", frozenset()):
        findings.append(
            LintFinding(
                rule_id="L07",
                severity="FAIL",
                message="FIREWALL VIOLATION: PROFILE_ALLOWLISTS['scourge'] includes 'bastion_brief'",
            )
        )

    prose_dir = root / "Meridian — Prose"
    if prose_dir.is_dir():
        for cp in sorted(prose_dir.rglob("*_CHECKPOINT.md")):
            try:
                blocks = extract_blocks_from_file(cp)
            except Exception:
                continue
            fw = blocks.get("firewalls")
            if fw and isinstance(fw.data, dict):
                vis = fw.data.get("scourge_visible_blocks", [])
                if "bastion_brief" in vis:
                    findings.append(
                        LintFinding(
                            rule_id="L07",
                            severity="FAIL",
                            message="FIREWALL VIOLATION: firewalls.scourge_visible_blocks includes 'bastion_brief'",
                            path=_rel(cp, root),
                        )
                    )
    return findings


def check_l08_tic_density_report(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    prose_dir = root / "Meridian — Prose"
    if not prose_dir.is_dir():
        return findings

    # Diagnostic report-only across recent manuscripts (never FAIL, never a quota)
    for ms in sorted(prose_dir.rglob("*_MANUSCRIPT.md")):
        if "Book — Human-Accepted Scripts" in _rel(ms, root):
            continue
        text = ms.read_text(encoding="utf-8")
        murmurs = len(_MURMUR_RE.findall(text))
        not_x_y = len(_NOT_X_DASH_Y_RE.findall(text))
        if murmurs >= 5 or not_x_y >= 10:
            findings.append(
                LintFinding(
                    rule_id="L08",
                    severity="WARN",
                    message=f"Diagnostic tic-density (report-only, non-quota): murmur*={murmurs}, Not-X—Y={not_x_y}",
                    path=_rel(ms, root),
                    details={"murmur_count": murmurs, "not_x_dash_y_count": not_x_y},
                )
            )
    return findings


def check_l09_inbox_filenames(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    inboxes = root / "Meridian Officer Exchange" / "Inboxes"
    if not inboxes.is_dir():
        return findings
    for f in sorted(inboxes.rglob("*.md")):
        if not _INBOX_RE.match(f.name):
            findings.append(
                LintFinding(
                    rule_id="L09",
                    severity="WARN",
                    message=f"Inbox filename does not match Mode C convention: {f.name}",
                    path=_rel(f, root),
                )
            )
    return findings


def check_l10_drive_hygiene(root: Path) -> list[LintFinding]:
    findings: list[LintFinding] = []
    # Authorized Option 1 runtime lane is root/.meridian_runtime/ only
    for cur, dirnames, filenames in _walk_repo(root, skip_archives=False):
        for d in list(dirnames):
            if d in _HEAVY_DIR_NAMES:
                findings.append(
                    LintFinding(
                        rule_id="L10",
                        severity="FAIL",
                        message=f"Forbidden runtime/cache directory outside .meridian_runtime/: {d}",
                        path=_rel(cur / d, root),
                    )
                )
        for fn in filenames:
            if Path(fn).suffix.lower() in _HEAVY_EXTS:
                findings.append(
                    LintFinding(
                        rule_id="L10",
                        severity="FAIL",
                        message=f"Forbidden binary index/model file outside .meridian_runtime/: {fn}",
                        path=_rel(cur / fn, root),
                    )
                )
    return findings


def check_l11_registry_hygiene(root: Path) -> list[LintFinding]:
    """Enforce File Mutation Standard §2.6 Live-State Only hygiene on CURRENT Canonical Registry."""
    findings: list[LintFinding] = []
    regs = find_current_registries(root)
    if len(regs) != 1:
        return findings  # Reported by L02
    reg_path = regs[0]
    rel = _rel(reg_path, root)
    raw = reg_path.read_text(encoding="utf-8")
    byte_len = len(raw.encode("utf-8"))

    if byte_len > _REG_MAX_BYTES:
        findings.append(
            LintFinding(
                rule_id="L11",
                severity="FAIL",
                message=f"Canonical Registry exceeds {_REG_MAX_BYTES}-byte live-state budget ({byte_len} bytes)",
                path=rel,
                details={"bytes": byte_len, "max_bytes": _REG_MAX_BYTES},
            )
        )

    in_release_section = False
    release_bullets: list[int] = []
    for idx, line in enumerate(raw.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("## "):
            in_release_section = stripped.upper().startswith("## RELEASE AND PROVENANCE CONTROL")
            continue

        if in_release_section and _REG_RELEASE_BULLET_RE.match(line):
            release_bullets.append(idx)
            continue

        m = _REG_INVENTORY_ROW_RE.match(line)
        if m:
            trigger_col = m.group(1).strip()
            if len(trigger_col) > _REG_MAX_TRIGGER_CHARS:
                findings.append(
                    LintFinding(
                        rule_id="L11",
                        severity="FAIL",
                        message=f"Registry inventory row L{idx} trigger column exceeds {_REG_MAX_TRIGGER_CHARS} chars ({len(trigger_col)} chars); keep trigger concise",
                        path=rel,
                        details={"line": idx, "chars": len(trigger_col), "max_chars": _REG_MAX_TRIGGER_CHARS},
                    )
                )
            elif _REG_CHANGELOG_PHRASE_RE.search(trigger_col):
                findings.append(
                    LintFinding(
                        rule_id="L11",
                        severity="FAIL",
                        message=f"Registry inventory row L{idx} contains changelog/diff phrasing in trigger column",
                        path=rel,
                        details={"line": idx},
                    )
                )

    if len(release_bullets) > 1:
        findings.append(
            LintFinding(
                rule_id="L11",
                severity="FAIL",
                message=f"Canonical Registry RELEASE AND PROVENANCE CONTROL has {len(release_bullets)} release entries (max 1 current release + Prior Lineage pointer)",
                path=rel,
                details={"release_lines": release_bullets},
            )
        )

    # Retired-authority reference guard: live SKILL.md (all lines) and registered CURRENT .md bodies (after lines 1..10 Release scope header)
    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for sk in sorted(skills_dir.glob("*/SKILL.md")):
            if sk.parent.name.lower() == "iris":
                continue
            sk_lines = sk.read_text(encoding="utf-8").splitlines()
            for label, pat in _RETIRED_AUTHORITY_PATTERNS:
                hit_lines = [idx for idx, ln in enumerate(sk_lines, start=1) if pat.search(ln)]
                if hit_lines:
                    findings.append(
                        LintFinding(
                            rule_id="L11",
                            severity="FAIL",
                            message=f"Retired authority '{label}' referenced in skill at line(s) {hit_lines[:8]}",
                            path=_rel(sk, root),
                            details={"retired_authority": label, "lines": hit_lines},
                        )
                    )

    _, entries = parse_registry_file(reg_path)
    seen_targets: set[Path] = set()
    for e in entries:
        target = (root / e.workspace_path).resolve()
        if target in seen_targets or not target.is_file() or target.suffix.lower() != ".md":
            continue
        seen_targets.add(target)
        body_lines = target.read_text(encoding="utf-8").splitlines()
        for label, pat in _RETIRED_AUTHORITY_PATTERNS:
            hit_lines = [idx for idx, ln in enumerate(body_lines[10:], start=11) if pat.search(ln)]
            if hit_lines:
                findings.append(
                    LintFinding(
                        rule_id="L11",
                        severity="FAIL",
                        message=f"Retired authority '{label}' referenced in live registered body at line(s) {hit_lines[:8]}",
                        path=_rel(target, root),
                        details={"retired_authority": label, "lines": hit_lines},
                    )
                )

    return findings


def check_l12_governance_budgets(root: Path) -> list[LintFinding]:
    """Enforce thin-skill caps, shared core boot-set budget, and 46 KB single-read governance threshold."""
    findings: list[LintFinding] = []

    # 1. Thin skill ceiling (all Meridian skills; exclude external non-Meridian 'iris')
    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for sk in sorted(skills_dir.glob("*/SKILL.md")):
            if sk.parent.name.lower() == "iris":
                continue
            b = sk.stat().st_size
            if b > _SKILL_MAX_BYTES:
                findings.append(
                    LintFinding(
                        rule_id="L12",
                        severity="FAIL",
                        message=f"Skill exceeds {_SKILL_MAX_BYTES}-byte thin-skill budget ({b} bytes)",
                        path=_rel(sk, root),
                        details={"bytes": b, "max_bytes": _SKILL_MAX_BYTES},
                    )
                )

    # 2. Aggregate shared core boot-set ceiling
    core_files: list[Path] = []
    gemini = root / "GEMINI.md"
    if gemini.is_file():
        core_files.append(gemini)
    regs = find_current_registries(root)
    if len(regs) == 1:
        core_files.append(regs[0])
    gov = root / "Meridian — Governance Sources"
    if gov.is_dir():
        core_files.extend(sorted(gov.glob("Meridian Family Charter*CURRENT.md"))[:1])
    ex = root / "Meridian Officer Exchange"
    if ex.is_dir():
        core_files.extend(sorted(ex.glob("*Source Dependency & Handoff Map*CURRENT.md"))[:1])
        lat_act = ex / "Lattice" / "Active Sources"
        if lat_act.is_dir():
            core_files.extend(sorted(lat_act.glob("Meridian — File Mutation & Publication Standard*CURRENT.md"))[:1])

    if core_files:
        total_bytes = sum(p.stat().st_size for p in core_files)
        if total_bytes > _CORE_BOOT_MAX_BYTES:
            findings.append(
                LintFinding(
                    rule_id="L12",
                    severity="FAIL",
                    message=f"Shared core boot set exceeds {_CORE_BOOT_MAX_BYTES}-byte budget ({total_bytes} bytes across {len(core_files)} files)",
                    details={
                        "total_bytes": total_bytes,
                        "max_bytes": _CORE_BOOT_MAX_BYTES,
                        "files": {_rel(p, root): p.stat().st_size for p in core_files},
                    },
                )
            )

    # 3. Single-read durable governance ceiling (46 KB, mechanizing Archibald §4.5; WARN so Director/Archibald can schedule compression)
    exempt = _load_exemptions(root, "l12_slice_only_exempt_paths")
    scan_dirs: list[Path] = []
    if gov.is_dir():
        scan_dirs.append(gov)
    if ex.is_dir():
        for p in ex.rglob("Active Sources"):
            if p.is_dir() and "Archive" not in p.parts:
                scan_dirs.append(p)
        prod = ex / "Lattice" / "Production Artifacts"
        if prod.is_dir():
            scan_dirs.append(prod)

    seen: set[str] = set()
    for d in scan_dirs:
        for f in sorted(d.rglob("*.md")):
            if "Archive" in f.parts:
                continue
            rel = _rel(f, root)
            if rel in seen or rel in exempt:
                continue
            seen.add(rel)
            b = f.stat().st_size
            if b > _SINGLE_READ_MAX_BYTES:
                findings.append(
                    LintFinding(
                        rule_id="L12",
                        severity="WARN",
                        message=f"Single-read governance/method file exceeds {_SINGLE_READ_MAX_BYTES}-byte (46 KB) threshold ({b} bytes); flag for compression or slice-only classification",
                        path=rel,
                        details={"bytes": b, "max_bytes": _SINGLE_READ_MAX_BYTES},
                    )
                )
    return findings
