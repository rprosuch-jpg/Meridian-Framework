"""Unit tests verifying every Tier 1 FAIL rule on seeded temporary repos."""

from __future__ import annotations

import json
from pathlib import Path

from geminian_tools.lint.runner import run_tier1_lints


def _make_clean_repo(tmp_path: Path) -> Path:
    (tmp_path / "GEMINI.md").write_text("# GEMINI\n", encoding="utf-8")
    gov = tmp_path / "Geminian — Governance Sources"
    gov.mkdir(parents=True)
    doc = tmp_path / "Geminian Officer Exchange" / "Lattice" / "Active Sources" / "Doc v1.0 — CURRENT.md"
    doc.parent.mkdir(parents=True)
    doc.write_text("# Doc\n", encoding="utf-8")
    (gov / "Canonical Registry v6.36 — CURRENT.md").write_text(
        "- Doc | v1.0 | `Geminian Officer Exchange/Lattice/Active Sources/Doc v1.0 — CURRENT.md` | Lattice | CURRENT\n",
        encoding="utf-8",
    )
    return tmp_path


def test_clean_seeded_repo_passes(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    rep = run_tier1_lints(repo, save_report=False)
    assert rep["ok"], rep["findings"]
    assert rep["fail_count"] == 0


def test_l01_missing_registry_path_fails(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    (repo / "Geminian — Governance Sources" / "Canonical Registry v6.36 — CURRENT.md").write_text(
        "- Ghost | v1.0 | `Geminian Officer Exchange/Ghost.md` | Lattice | CURRENT\n",
        encoding="utf-8",
    )
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L01" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l02_duplicate_current_fails(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    dup = repo / "Geminian Officer Exchange" / "Lattice" / "Active Sources" / "Doc v1.1 — CURRENT.md"
    dup.write_text("# Dup\n", encoding="utf-8")
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L02" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l05_active_vale_fails(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    ms = repo / "Geminian — Prose" / "ActiveRun" / "ACT_01_MANUSCRIPT.md"
    ms.parent.mkdir(parents=True)
    ms.write_text("Captain Vale stepped onto the dock.\n", encoding="utf-8")
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L05" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l06_and_l07_bad_checkpoint_and_firewall_fail(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    cp = repo / "Geminian — Prose" / "ActiveRun" / "ACT_01_CHECKPOINT.md"
    cp.parent.mkdir(parents=True)
    bad_fw = {
        "schema": "geminian.firewalls/1",
        "run_id": "ACT_01",
        "scourge_visible_blocks": ["run_contract", "bastion_brief"],
        "anchors": [],
        "hard_constraints": [],
    }
    cp.write_text(
        "```json geminian:firewalls\n" + json.dumps(bad_fw) + "\n```\n",
        encoding="utf-8",
    )
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    rule_ids = {f["rule_id"] for f in rep["findings"] if f["severity"] == "FAIL"}
    assert "L06" in rule_ids
    assert "L07" in rule_ids


def test_l10_drive_hygiene_fails_outside_runtime_and_allows_inside_runtime(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    # Inside .geminian_runtime is allowed
    ok_sqlite = repo / ".geminian_runtime" / "sr5_index" / "sr5.sqlite"
    ok_sqlite.parent.mkdir(parents=True)
    ok_sqlite.write_bytes(b"sqlite")
    rep_ok = run_tier1_lints(repo, save_report=False)
    assert rep_ok["ok"], rep_ok["findings"]

    # Outside .geminian_runtime fails L10
    bad_cache = repo / "Geminian Officer Exchange" / "Lattice" / "__pycache__"
    bad_cache.mkdir(parents=True)
    rep_bad = run_tier1_lints(repo, save_report=False)
    assert not rep_bad["ok"]
    assert any(f["rule_id"] == "L10" and f["severity"] == "FAIL" for f in rep_bad["findings"])
