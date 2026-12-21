"""Unit tests for geminian-ctl CLI, consumer profiles, firewall sentinel, and validation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from geminian_tools.ctl.cli import main as ctl_main
from geminian_tools.ctl.profiles import PROFILE_ALLOWLISTS, FirewallError, check_profile_access
from geminian_tools.ctl.validate import validate_checkpoint_text

SHA_1 = "1" * 64
SENTINEL = "BASTION_SENTINEL_7f3a"


def _sample_checkpoint_text() -> str:
    rc = {
        "schema": "geminian.run_contract/1",
        "run_id": "SYNTH_RUN_01",
        "created": "2026-12-21",
        "registry_version": "v6.36",
        "manuscript_path": "Geminian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
        "checkpoint_path": "Geminian — Prose/Synth/SYNTH_RUN_01_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Literary voice",
                "path": "Geminian Officer Exchange/Lattice/Production Artifacts/Work Execution/Literary_voice — v1.8 — CURRENT.md",
                "owner": "Lattice",
                "release": "v1.8",
            }
        ],
        "characters": [],
        "phase": {"current": 5, "status": "CLOSED / ACCEPTED & CLEANED"},
    }
    fw = {
        "schema": "geminian.firewalls/1",
        "run_id": "SYNTH_RUN_01",
        "scourge_visible_blocks": ["run_contract", "firewalls"],
        "anchors": [{"id": "A1", "text": "Anchor one", "owner": "Director", "binding": True}],
        "hard_constraints": [{"id": "HC1", "domain": "naming", "text": "No Vale"}],
    }
    bb = {
        "schema": "geminian.bastion_brief/1",
        "run_id": "SYNTH_RUN_01",
        "manuscript_sha256": SHA_1,
        "arc_diagnosis": f"Confidential brief containing {SENTINEL}",
        "preserve_anchors": ["Opener"],
        "assignments": [
            {
                "id": "BA1",
                "movement": "M1",
                "dramatic_force": f"Pushback {SENTINEL}",
                "binding_constraint": "Hold line",
                "fulfillment_note": "Fulfilled in M1",
            }
        ],
    }
    p4 = [
        {
            "schema": "geminian.phase4_verdict/1",
            "run_id": "SYNTH_RUN_01",
            "round": 1,
            "specialist": "Forge",
            "manuscript_path": "Geminian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "CHARACTER-CANON OK",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [{"character": "Reinhart", "unchanged_state": True}],
        },
        {
            "schema": "geminian.phase4_verdict/1",
            "run_id": "SYNTH_RUN_01",
            "round": 1,
            "specialist": "Scourge",
            "manuscript_path": "Geminian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "PROSE OK / INQUISITION CLEAR",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [],
        },
    ]
    p5 = {
        "schema": "geminian.phase5_receipt/1",
        "run_id": "SYNTH_RUN_01",
        "manuscript_sha256": SHA_1,
        "acceptance_basis": "standing_waiver",
        "character_actions": [
            {
                "character": "Reinhart",
                "officer": "Forge",
                "action": "skipped_zero_delta",
                "slice_verified": False,
            }
        ],
        "index_update_required": False,
        "gdoc_residue_found": 0,
        "closure_state": "CLOSED / ACCEPTED & CLEANED",
        "escalations": [],
    }
    return "\n".join(
        [
            "# SYNTHETIC CHECKPOINT",
            "## 1. Run Contract",
            "```json geminian:run_contract",
            json.dumps(rc, indent=2),
            "```",
            "## 2. Firewalls",
            "```json geminian:firewalls",
            json.dumps(fw, indent=2),
            "```",
            "## 5. Bastion Brief",
            "```json geminian:bastion_brief",
            json.dumps(bb, indent=2),
            "```",
            "## 7. Phase 4",
            "```json geminian:phase4_verdicts",
            json.dumps(p4, indent=2),
            "```",
            "## 8. Phase 5",
            "```json geminian:phase5_receipt",
            json.dumps(p5, indent=2),
            "```",
        ]
    )


def test_every_profile_denies_disallowed_blocks():
    all_blocks = {"run_contract", "firewalls", "bastion_brief", "phase4_verdicts", "phase5_receipt"}
    for profile, allowed in PROFILE_ALLOWLISTS.items():
        denied = all_blocks - allowed
        assert denied, f"Profile {profile} should deny at least one block"
        for blk in denied:
            with pytest.raises(FirewallError):
                check_profile_access(profile, [blk])


def test_scourge_firewall_sentinel_and_cli_denial(tmp_path: Path, capsys):
    cp = tmp_path / "SYNTH_RUN_01_CHECKPOINT.md"
    cp.write_text(_sample_checkpoint_text(), encoding="utf-8")

    # Denied block exits 1 and prints nothing to stdout
    rc_deny = ctl_main(["extract", str(cp), "--profile", "scourge", "--block", "bastion_brief"])
    captured = capsys.readouterr()
    assert rc_deny == 1
    assert captured.out.strip() == ""
    assert "FIREWALL" in captured.err

    # Allowed scourge payload contains zero sentinel leakage
    rc_ok = ctl_main(
        ["extract", str(cp), "--profile", "scourge", "--block", "run_contract", "--block", "firewalls"]
    )
    captured2 = capsys.readouterr()
    assert rc_ok == 0
    assert SENTINEL not in captured2.out
    assert "bastion_brief" not in captured2.out


def test_validate_ok_and_single_home_contradiction():
    text = _sample_checkpoint_text()
    res = validate_checkpoint_text(text)
    assert res.ok, res.errors

    # Contradictory prose Run ID triggers L06 failure
    bad_text = text + "\n**Run ID:** `WRONG_RUN_99`\n"
    res_bad = validate_checkpoint_text(bad_text)
    assert not res_bad.ok
    assert any("Single-home contradiction" in e for e in res_bad.errors)


def test_slice_and_hash_cli(tmp_path: Path, capsys):
    cp = tmp_path / "SYNTH_RUN_01_CHECKPOINT.md"
    cp.write_text(_sample_checkpoint_text(), encoding="utf-8")

    assert ctl_main(["slice", str(cp), "--block", "firewalls"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["block"] == "firewalls"
    assert out["end_line"] > out["start_line"] >= 1

    assert ctl_main(["hash", str(cp)]) == 0
    h_out = json.loads(capsys.readouterr().out)
    assert len(h_out["sha256"]) == 64
