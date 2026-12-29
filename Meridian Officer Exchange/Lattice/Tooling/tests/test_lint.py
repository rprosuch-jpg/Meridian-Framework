"""Unit tests verifying every Tier 1 FAIL rule on seeded temporary repos."""

from __future__ import annotations

import json
from pathlib import Path

from meridian_tools.lint.runner import run_tier1_lints


def _make_clean_repo(tmp_path: Path) -> Path:
    (tmp_path / "GEMINI.md").write_text("# GEMINI\n", encoding="utf-8")
    gov = tmp_path / "Meridian — Governance Sources"
    gov.mkdir(parents=True)
    doc = tmp_path / "Meridian Officer Exchange" / "Lattice" / "Active Sources" / "Doc v1.0 — CURRENT.md"
    doc.parent.mkdir(parents=True)
    doc.write_text("# Doc\n", encoding="utf-8")
    (gov / "Canonical Registry v6.36 — CURRENT.md").write_text(
        "- Doc | v1.0 | `Meridian Officer Exchange/Lattice/Active Sources/Doc v1.0 — CURRENT.md` | Lattice | CURRENT\n",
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
    (repo / "Meridian — Governance Sources" / "Canonical Registry v6.36 — CURRENT.md").write_text(
        "- Ghost | v1.0 | `Meridian Officer Exchange/Ghost.md` | Lattice | CURRENT\n",
        encoding="utf-8",
    )
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L01" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l02_duplicate_current_fails(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    dup = repo / "Meridian Officer Exchange" / "Lattice" / "Active Sources" / "Doc v1.1 — CURRENT.md"
    dup.write_text("# Dup\n", encoding="utf-8")
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L02" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l05_active_vale_fails(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    ms = repo / "Meridian — Prose" / "ActiveRun" / "ACT_01_MANUSCRIPT.md"
    ms.parent.mkdir(parents=True)
    ms.write_text("Captain Vale stepped onto the dock.\n", encoding="utf-8")
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    assert any(f["rule_id"] == "L05" and f["severity"] == "FAIL" for f in rep["findings"])


def test_l06_and_l07_bad_checkpoint_and_firewall_fail(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    cp = repo / "Meridian — Prose" / "ActiveRun" / "ACT_01_CHECKPOINT.md"
    cp.parent.mkdir(parents=True)
    bad_fw = {
        "schema": "meridian.firewalls/1",
        "run_id": "ACT_01",
        "scourge_visible_blocks": ["run_contract", "bastion_brief"],
        "anchors": [],
        "hard_constraints": [],
    }
    cp.write_text(
        "```json meridian:firewalls\n" + json.dumps(bad_fw) + "\n```\n",
        encoding="utf-8",
    )
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    rule_ids = {f["rule_id"] for f in rep["findings"] if f["severity"] == "FAIL"}
    assert "L06" in rule_ids
    assert "L07" in rule_ids


def test_l10_drive_hygiene_fails_outside_runtime_and_allows_inside_runtime(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    # Inside .meridian_runtime is allowed
    ok_sqlite = repo / ".meridian_runtime" / "sr5_index" / "sr5.sqlite"
    ok_sqlite.parent.mkdir(parents=True)
    ok_sqlite.write_bytes(b"sqlite")
    rep_ok = run_tier1_lints(repo, save_report=False)
    assert rep_ok["ok"], rep_ok["findings"]

    # Outside .meridian_runtime fails L10
    bad_cache = repo / "Meridian Officer Exchange" / "Lattice" / "__pycache__"
    bad_cache.mkdir(parents=True)
    rep_bad = run_tier1_lints(repo, save_report=False)
    assert not rep_bad["ok"]
    assert any(f["rule_id"] == "L10" and f["severity"] == "FAIL" for f in rep_bad["findings"])


def test_l11_registry_hygiene_catches_multi_release_and_bloated_rows(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    reg = repo / "Meridian — Governance Sources" / "Canonical Registry v6.36 — CURRENT.md"
    reg.write_text(
        "# CANONICAL REGISTRY v6.36 — CURRENT\n\n"
        "- Doc | v1.0 | `Meridian Officer Exchange/Lattice/Active Sources/Doc v1.0 — CURRENT.md` | Lattice | CURRENT — preserves v0.9 behavior\n\n"
        "## RELEASE AND PROVENANCE CONTROL\n"
        "- **v6.36 (29 December 2026) — Current:** Current change.\n"
        "- **v6.35 (28 December 2026) — Stacked:** Old release left behind.\n"
        "- **Prior Lineage (`v6.0`–`v6.34`):** Archived.\n",
        encoding="utf-8",
    )
    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    l11_msgs = [f["message"] for f in rep["findings"] if f["rule_id"] == "L11" and f["severity"] == "FAIL"]
    assert len(l11_msgs) == 2
    assert any("2 release entries" in m for m in l11_msgs)
    assert any("changelog/diff phrasing" in m for m in l11_msgs)


def test_l12_governance_budgets_catches_bloated_skill_boot_set_and_46kb_file(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    # 1. Bloated skill (> 5,632 bytes) -> FAIL
    sk = repo / ".agents" / "skills" / "work" / "SKILL.md"
    sk.parent.mkdir(parents=True)
    sk.write_text("# Work\n" + ("x" * 6000), encoding="utf-8")

    # 2. Oversized single-read governance file (> 46,080 bytes) -> WARN
    gov_big = repo / "Meridian Officer Exchange" / "Lattice" / "Active Sources" / "BigGuide v1.0 — CURRENT.md"
    gov_big.write_text("# Big\n" + ("y" * 47000), encoding="utf-8")

    # 3. Bloated shared core boot set (> 78,000 bytes) -> FAIL
    fam = repo / "Meridian — Governance Sources" / "Meridian Family Charter v3.14 — CURRENT.md"
    fam.write_text("# Family\n" + ("z" * 40000), encoding="utf-8")
    emap = repo / "Meridian Officer Exchange" / "Meridian Officer Exchange — Source Dependency & Handoff Map v8.21 — CURRENT.md"
    emap.write_text("# Map\n" + ("w" * 40000), encoding="utf-8")

    rep = run_tier1_lints(repo, save_report=False)
    assert not rep["ok"]
    l12_fails = [f for f in rep["findings"] if f["rule_id"] == "L12" and f["severity"] == "FAIL"]
    l12_warns = [f for f in rep["findings"] if f["rule_id"] == "L12" and f["severity"] == "WARN"]
    assert any("thin-skill budget" in f["message"] for f in l12_fails)
    assert any("Shared core boot set" in f["message"] for f in l12_fails)
    assert any("46 KB" in f["message"] for f in l12_warns)


def test_l11_retired_authority_reference_guard(tmp_path: Path):
    repo = _make_clean_repo(tmp_path)
    doc = repo / "Meridian Officer Exchange" / "Lattice" / "Active Sources" / "Doc v1.0 — CURRENT.md"
    # Header-only Release scope mention (lines 1..10) is permitted under File Mutation §2.6
    doc.write_text(
        "# Doc v1.0 — CURRENT\n"
        "**Release scope:** Removes retired Project Topology & Handoff Map reference.\n"
        + ("\n" * 10)
        + "Clean body text.\n",
        encoding="utf-8",
    )
    rep_ok = run_tier1_lints(repo, save_report=False)
    assert rep_ok["ok"], rep_ok["findings"]

    # Body mention (after line 10) in a registered CURRENT file -> FAIL
    doc.write_text(
        "# Doc v1.0 — CURRENT\n"
        + ("\n" * 10)
        + "See Project Topology & Handoff Map — CURRENT for routing.\n",
        encoding="utf-8",
    )
    # Mention anywhere in a Meridian SKILL.md -> FAIL
    sk = repo / ".agents" / "skills" / "lattice" / "SKILL.md"
    sk.parent.mkdir(parents=True)
    sk.write_text("# Lattice\nRead Project Topology & Handoff Map.\n", encoding="utf-8")

    rep_bad = run_tier1_lints(repo, save_report=False)
    assert not rep_bad["ok"]
    l11_fails = [f for f in rep_bad["findings"] if f["rule_id"] == "L11" and f["severity"] == "FAIL"]
    assert len(l11_fails) == 2
    assert any("live registered body" in f["message"] for f in l11_fails)
    assert any("in skill" in f["message"] for f in l11_fails)
