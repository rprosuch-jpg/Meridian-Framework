"""Unit tests for meridian-ctl CLI, consumer profiles, firewall sentinel, and validation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from meridian_tools.ctl.cli import main as ctl_main
from meridian_tools.ctl.profiles import (
    PROFILE_ALLOWLISTS,
    FirewallError,
    check_profile_access,
    shape_for_profile,
)
from meridian_tools.ctl.validate import validate_checkpoint_text

SHA_1 = "1" * 64
SENTINEL = "BASTION_SENTINEL_7f3a"


def _sample_checkpoint_text() -> str:
    rc = {
        "schema": "meridian.run_contract/1",
        "run_id": "SYNTH_RUN_01",
        "created": "2026-12-21",
        "registry_version": "v6.36",
        "manuscript_path": "Meridian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
        "checkpoint_path": "Meridian — Prose/Synth/SYNTH_RUN_01_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Literary voice",
                "path": "Meridian Officer Exchange/Lattice/Production Artifacts/Work Execution/Literary_voice — v1.8 — CURRENT.md",
                "owner": "Lattice",
                "release": "v1.8",
            }
        ],
        "characters": [],
        "phase": {"current": 5, "status": "CLOSED / ACCEPTED & CLEANED"},
    }
    fw = {
        "schema": "meridian.firewalls/1",
        "run_id": "SYNTH_RUN_01",
        "scourge_visible_blocks": ["run_contract", "firewalls"],
        "anchors": [{"id": "A1", "text": "Anchor one", "owner": "Director", "binding": True}],
        "hard_constraints": [{"id": "HC1", "domain": "naming", "text": "No Vale"}],
    }
    bb = {
        "schema": "meridian.bastion_brief/1",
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
            "schema": "meridian.phase4_verdict/1",
            "run_id": "SYNTH_RUN_01",
            "round": 1,
            "specialist": "Forge",
            "manuscript_path": "Meridian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "CHARACTER-CANON OK",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [{"character": "Reinhart", "unchanged_state": True}],
        },
        {
            "schema": "meridian.phase4_verdict/1",
            "run_id": "SYNTH_RUN_01",
            "round": 1,
            "specialist": "Scourge",
            "manuscript_path": "Meridian — Prose/Synth/SYNTH_RUN_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "PROSE OK / INQUISITION CLEAR",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [],
        },
    ]
    p5 = {
        "schema": "meridian.phase5_receipt/1",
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
            "```json meridian:run_contract",
            json.dumps(rc, indent=2),
            "```",
            "## 2. Firewalls",
            "```json meridian:firewalls",
            json.dumps(fw, indent=2),
            "```",
            "## 5. Bastion Brief",
            "```json meridian:bastion_brief",
            json.dumps(bb, indent=2),
            "```",
            "## 7. Phase 4",
            "```json meridian:phase4_verdicts",
            json.dumps(p4, indent=2),
            "```",
            "## 8. Phase 5",
            "```json meridian:phase5_receipt",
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


def test_phase5_promoter_selective_round2_preserves_round1_deltas():
    sha_2 = "2" * 64
    blocks = {
        "phase4_verdicts": [
            {
                "specialist": "Forge",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "CHARACTER-CANON OK",
                "candidate_deltas": [
                    {
                        "character": "Reinhart",
                        "unchanged_state": False,
                        "target_path": "Meridian — Characters/Reinhart/Reinhart — Narrative — CURRENT.md",
                        "target_section": "Active State & Live Friction",
                        "delta_type": "narrative_update",
                        "proposed_delta": "Logged post-run friction beat.",
                        "tag_transition": "none",
                    }
                ],
            },
            {
                "specialist": "Rufus",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "HOLD",
                "verdict_code": "MECHANICS OK",
                "candidate_deltas": [
                    {
                        "character": "Reinhart",
                        "unchanged_state": False,
                        "delta_type": "resource_and_condition",
                        "proposed_delta": "Stale R1 nuyen estimate.",
                    }
                ],
            },
            {
                "specialist": "Scourge",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "HOLD",
                "verdict_code": "PROSE OK / INQUISITION CLEAR",
                "candidate_deltas": [],
            },
            {
                "specialist": "Rufus",
                "round": 2,
                "manuscript_sha256": sha_2,
                "verdict": "OK",
                "verdict_code": "MECHANICS OK",
                "candidate_deltas": [
                    {
                        "character": "Reinhart",
                        "unchanged_state": False,
                        "delta_type": "resource_and_condition",
                        "proposed_delta": "Deducted 500 nuyen.",
                    }
                ],
            },
            {
                "specialist": "Scourge",
                "round": 2,
                "manuscript_sha256": sha_2,
                "verdict": "OK",
                "verdict_code": "PROSE OK / INQUISITION CLEAR",
                "candidate_deltas": [],
            },
        ]
    }

    # Forge cleared in Round 1 while Rufus & Scourge ran Round 2: must NOT return []
    forge_shaped = shape_for_profile("phase5_promoter", blocks, officer="Forge")
    forge_verdicts = forge_shaped["phase4_verdicts"]
    assert len(forge_verdicts) == 1
    assert forge_verdicts[0]["specialist"] == "Forge"
    assert forge_verdicts[0]["round"] == 1
    assert forge_verdicts[0]["candidate_deltas"][0]["proposed_delta"] == "Logged post-run friction beat."

    # Rufus ran Round 1 HOLD and Round 2 OK: must return only Round 2 OK
    rufus_shaped = shape_for_profile("phase5_promoter", blocks, officer="Rufus")
    rufus_verdicts = rufus_shaped["phase4_verdicts"]
    assert len(rufus_verdicts) == 1
    assert rufus_verdicts[0]["round"] == 2
    assert rufus_verdicts[0]["candidate_deltas"][0]["delta_type"] == "resource_and_condition"
    assert rufus_verdicts[0]["candidate_deltas"][0]["proposed_delta"] == "Deducted 500 nuyen."

    # Unfiltered phase5_promoter selects each specialist's own latest round
    all_shaped = shape_for_profile("phase5_promoter", blocks)
    by_spec = {v["specialist"]: v["round"] for v in all_shaped["phase4_verdicts"]}
    assert by_spec == {"Forge": 1, "Rufus": 2, "Scourge": 2}


def test_phase5_promoter_officer_atlas_actionable_and_zero_delta(tmp_path: Path, capsys):
    sha_2 = "2" * 64
    blocks = {
        "phase4_verdicts": [
            {
                "specialist": "Atlas",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "LORE OK",
                "candidate_deltas": [
                    {
                        "character": "Harbor Crane Garage",
                        "unchanged_state": False,
                        "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                        "target_section": "§00, §2",
                        "delta_type": "place_state_update",
                        "proposed_delta": "§00 & §2: Rear bay roller shutter reinforced with welded steel crossbar.",
                        "tag_transition": "ESTABLISHED_REWRITE",
                    }
                ],
            },
            {
                "specialist": "Rufus",
                "round": 2,
                "manuscript_sha256": sha_2,
                "verdict": "OK",
                "verdict_code": "MECHANICS OK",
                "candidate_deltas": [],
            },
        ]
    }
    atlas_shaped = shape_for_profile("phase5_promoter", blocks, officer="Atlas")
    assert len(atlas_shaped["phase4_verdicts"]) == 1
    assert atlas_shaped["phase4_verdicts"][0]["specialist"] == "Atlas"
    assert atlas_shaped["phase4_verdicts"][0]["candidate_deltas"][0]["delta_type"] == "place_state_update"

    # CLI test: meridian-ctl extract --profile phase5_promoter --officer Atlas
    cp = tmp_path / "SYNTH_ATLAS_CHECKPOINT.md"
    rc = {
        "schema": "meridian.run_contract/1",
        "run_id": "SYNTH_ATLAS_01",
        "created": "2026-12-29",
        "registry_version": "v6.60",
        "manuscript_path": "Meridian — Prose/Synth/SYNTH_ATLAS_01_MANUSCRIPT.md",
        "checkpoint_path": "Meridian — Prose/Synth/SYNTH_ATLAS_01_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Durable Place",
                "path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                "owner": "Atlas",
                "release": "CURRENT",
            }
        ],
        "characters": [],
        "phase": {"current": 5, "status": "PHASE_5_PROMOTION"},
    }
    p4 = [
        {
            "schema": "meridian.phase4_verdict/1",
            "run_id": "SYNTH_ATLAS_01",
            "round": 1,
            "specialist": "Atlas",
            "manuscript_path": "Meridian — Prose/Synth/SYNTH_ATLAS_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "LORE OK",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [
                {
                    "character": "Harbor Crane Garage",
                    "unchanged_state": False,
                    "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                    "target_section": "§00",
                    "delta_type": "world_pressure_and_discovery",
                    "proposed_delta": "§00: Local Knight Errant patrol interest heightened after alarm.",
                    "tag_transition": "ESTABLISHED_REWRITE",
                }
            ],
        },
        {
            "schema": "meridian.phase4_verdict/1",
            "run_id": "SYNTH_ATLAS_01",
            "round": 1,
            "specialist": "Forge",
            "manuscript_path": "Meridian — Prose/Synth/SYNTH_ATLAS_01_MANUSCRIPT.md",
            "manuscript_sha256": SHA_1,
            "verdict": "OK",
            "verdict_code": "CHARACTER-CANON OK",
            "blocking_charges": [],
            "modified_scenes_checked": [],
            "candidate_deltas": [{"character": "Reinhart", "unchanged_state": True}],
        },
    ]
    cp.write_text(
        "```json meridian:run_contract\n"
        + json.dumps(rc, indent=2)
        + "\n```\n```json meridian:phase4_verdicts\n"
        + json.dumps(p4, indent=2)
        + "\n```\n",
        encoding="utf-8",
    )
    assert validate_checkpoint_text(cp.read_text(encoding="utf-8")).ok
    code = ctl_main(
        [
            "extract",
            str(cp),
            "--profile",
            "phase5_promoter",
            "--officer",
            "Atlas",
            "--block",
            "run_contract",
            "--block",
            "phase4_verdicts",
        ]
    )
    assert code == 0
    extracted = json.loads(capsys.readouterr().out)
    assert len(extracted["phase4_verdicts"]) == 1
    assert extracted["phase4_verdicts"][0]["specialist"] == "Atlas"
    assert extracted["phase4_verdicts"][0]["candidate_deltas"][0]["delta_type"] == "world_pressure_and_discovery"

    # Zero-delta Atlas case: extract returns empty candidate_deltas so Phase 5 skips Atlas
    zero_blocks = {
        "phase4_verdicts": [
            {
                "specialist": "Atlas",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "LORE OK",
                "candidate_deltas": [],
            }
        ]
    }
    zero_shaped = shape_for_profile("phase5_promoter", zero_blocks, officer="Atlas")
    assert len(zero_shaped["phase4_verdicts"]) == 1
    assert zero_shaped["phase4_verdicts"][0]["candidate_deltas"] == []
    assert "coupled_conflicts" not in zero_shaped


def test_phase5_promoter_coupled_conflict_detection():
    blocks = {
        "phase4_verdicts": [
            {
                "specialist": "Rufus",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "MECHANICS OK",
                "candidate_deltas": [
                    {
                        "character": "Reinhart",
                        "unchanged_state": False,
                        "target_path": "Meridian — Characters/Reinhart/Reinhart — Mechanical Sheet — CURRENT.md",
                        "target_section": "§05",
                        "delta_type": "asset_and_ware",
                        "proposed_delta": "Installed obvious cyberarm.",
                        "source_lines": [{"start": 100, "end": 130}],
                        "conflict_flag": True,
                        "escalation_reason": "Obvious somatic cyberware requires Director adjudication.",
                    }
                ],
            },
            {
                "specialist": "Forge",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "CHARACTER-CANON OK",
                "candidate_deltas": [
                    {
                        "character": "Reinhart",
                        "unchanged_state": False,
                        "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                        "target_section": "§9",
                        "delta_type": "established_shift",
                        "proposed_delta": "Adjusts physical stance to favor new limb.",
                        "tag_transition": "ESTABLISHED_REWRITE",
                        "source_lines": [{"start": 110, "end": 125}],
                    },
                    {
                        "character": "Trisha",
                        "unchanged_state": False,
                        "target_path": "Meridian — Characters/Trisha/Trisha — Narrative — CURRENT.md",
                        "target_section": "Active State & Live Friction",
                        "delta_type": "narrative_update",
                        "proposed_delta": "Unrelated scene update.",
                        "tag_transition": "none",
                        "source_lines": [{"start": 300, "end": 320}],
                    },
                ],
            },
            {
                "specialist": "Atlas",
                "round": 1,
                "manuscript_sha256": SHA_1,
                "verdict": "OK",
                "verdict_code": "LORE OK",
                "candidate_deltas": [
                    {
                        "character": "Harbor Clinic",
                        "unchanged_state": False,
                        "target_path": "Meridian — Artifact Storage/Book 2/Harbor Clinic — CURRENT.md",
                        "target_section": "§00",
                        "delta_type": "place_state_update",
                        "proposed_delta": "Operating bay logs surgery debt.",
                        "tag_transition": "ESTABLISHED_REWRITE",
                        "source_lines": [{"start": 120, "end": 140}],
                    }
                ],
            },
        ]
    }

    # Even when filtered to --officer Forge, coupled_conflicts surfaces Rufus's conflict + coupled siblings
    forge_shaped = shape_for_profile("phase5_promoter", blocks, officer="Forge")
    assert "coupled_conflicts" in forge_shaped
    cc = forge_shaped["coupled_conflicts"]
    assert len(cc["conflicted_deltas"]) == 1
    assert cc["conflicted_deltas"][0]["specialist"] == "Rufus"
    coupled_keys = {(d["specialist"], d["character"]) for d in cc["coupled_sibling_deltas"]}
    assert coupled_keys == {("Forge", "Reinhart"), ("Atlas", "Harbor Clinic")}
    reinhart_entry = next(d for d in cc["coupled_sibling_deltas"] if d["specialist"] == "Forge")
    assert set(reinhart_entry["coupled_with"][0]["via"]) == {"character", "source_lines"}
    atlas_entry = next(d for d in cc["coupled_sibling_deltas"] if d["specialist"] == "Atlas")
    assert atlas_entry["coupled_with"][0]["via"] == ["source_lines"]
