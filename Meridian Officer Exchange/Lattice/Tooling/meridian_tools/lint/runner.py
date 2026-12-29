"""Tier 1 deterministic lint runner."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

from meridian_tools.paths import resolve_meridian_root, resolve_runtime_root

from .rules import (
    LintFinding,
    check_l01_registry_paths,
    check_l02_single_current,
    check_l03_gdoc_stubs,
    check_l04_hardcoded_versions,
    check_l05_negative_canon_vale,
    check_l06_checkpoint_blocks,
    check_l07_firewall_integrity,
    check_l08_tic_density_report,
    check_l09_inbox_filenames,
    check_l10_drive_hygiene,
    check_l11_registry_hygiene,
    check_l12_governance_budgets,
)


def run_tier1_lints(
    repo_root: Path | None = None,
    *,
    l04_fail: bool = False,
    save_report: bool = True,
) -> dict[str, Any]:
    root = (repo_root or resolve_meridian_root()).resolve()
    findings: list[LintFinding] = []
    findings.extend(check_l01_registry_paths(root))
    findings.extend(check_l02_single_current(root))
    findings.extend(check_l03_gdoc_stubs(root))
    findings.extend(check_l04_hardcoded_versions(root, fail_mode=l04_fail))
    findings.extend(check_l05_negative_canon_vale(root))
    findings.extend(check_l06_checkpoint_blocks(root))
    findings.extend(check_l07_firewall_integrity(root))
    findings.extend(check_l08_tic_density_report(root))
    findings.extend(check_l09_inbox_filenames(root))
    findings.extend(check_l10_drive_hygiene(root))
    findings.extend(check_l11_registry_hygiene(root))
    findings.extend(check_l12_governance_budgets(root))

    fail_count = sum(1 for f in findings if f.severity == "FAIL")
    warn_count = sum(1 for f in findings if f.severity == "WARN")

    report: dict[str, Any] = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "repo_root": str(root),
        "ok": fail_count == 0,
        "fail_count": fail_count,
        "warn_count": warn_count,
        "findings": [f.to_dict() for f in findings],
    }

    if save_report:
        runtime = resolve_runtime_root(root)
        ts_slug = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_dir = runtime / "evals" / "results" / f"lint_{ts_slug}"
        out_dir.mkdir(parents=True, exist_ok=True)
        report_path = out_dir / "tier1_lint_report.json"
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        report["report_path"] = str(report_path)

    return report
