"""Unit tests for all Geminian Pydantic v2 control-plane models (>=1 valid, >=2 invalid each)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from geminian_tools.models import (
    BastionBrief,
    Firewalls,
    InboxEnvelope,
    Phase4Verdict,
    Phase5Receipt,
    RunContract,
    SR5RetrievalResult,
)

SHA_A = "a" * 64
SHA_B = "b" * 64


def _valid_run_contract() -> dict:
    return {
        "schema": "geminian.run_contract/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "created": "2026-12-22",
        "registry_version": "v6.36",
        "manuscript_path": "Geminian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "checkpoint_path": "Geminian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Literary voice",
                "path": "Geminian Officer Exchange/Lattice/Production Artifacts/Work Execution/Literary_voice — v1.8 — CURRENT.md",
                "owner": "Director / Lattice",
                "release": "v1.8",
            }
        ],
        "characters": [
            {
                "name": "Reinhart",
                "dossier_paths": ["Geminian — Characters/Reinhart/Reinhart — Character — CURRENT.md"],
                "sheet_path": "Geminian — Characters/Reinhart/Reinhart — Meridian Mechanical Character Sheet — HUMAN ACCEPTED.md",
            }
        ],
        "phase": {"current": 4, "status": "PHASE_4_AUDIT"},
    }


def test_run_contract_valid_and_invalid():
    m = RunContract.model_validate(_valid_run_contract())
    assert m.run_id == "TRIO_BOOK_B34_20261222_G01"

    bad_path = _valid_run_contract()
    bad_path["manuscript_path"] = "D:\\Drive\\Geminian\\TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_path)

    bad_stem = _valid_run_contract()
    bad_stem["checkpoint_path"] = "Geminian — Prose/Trio Book — B34/OTHER_RUN_CHECKPOINT.md"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_stem)

    bad_extra = _valid_run_contract()
    bad_extra["unsolicited_field"] = "nope"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_extra)


def test_firewalls_valid_and_invalid():
    good = {
        "schema": "geminian.firewalls/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "scourge_visible_blocks": ["run_contract", "firewalls"],
        "anchors": [{"id": "A1", "text": "POV Reinhart", "owner": "Director", "binding": True}],
        "hard_constraints": [{"id": "HC1", "domain": "naming", "text": "No Vale"}],
    }
    assert Firewalls.model_validate(good).run_id == "TRIO_BOOK_B34_20261222_G01"

    bad_fw = dict(good, scourge_visible_blocks=["run_contract", "bastion_brief"])
    with pytest.raises(ValidationError):
        Firewalls.model_validate(bad_fw)

    bad_dom = dict(good, hard_constraints=[{"id": "HC1", "domain": "invalid_domain", "text": "x"}])
    with pytest.raises(ValidationError):
        Firewalls.model_validate(bad_dom)


def test_bastion_brief_valid_and_invalid():
    good = {
        "schema": "geminian.bastion_brief/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "manuscript_sha256": SHA_A,
        "arc_diagnosis": "Back-half tension drops before confrontation.",
        "preserve_anchors": ["Bay 3 opener"],
        "assignments": [
            {
                "id": "BA1",
                "movement": "Movement 4",
                "dramatic_force": "Opposition escalates",
                "binding_constraint": "Keep Trisha's cover intact",
                "fulfillment_note": None,
                "canon_clash_logged": None,
            }
        ],
    }
    assert BastionBrief.model_validate(good).assignments[0].id == "BA1"

    bad_sha = dict(good, manuscript_sha256="not-a-sha")
    with pytest.raises(ValidationError):
        BastionBrief.model_validate(bad_sha)

    bad_empty = dict(good, assignments=[])
    with pytest.raises(ValidationError):
        BastionBrief.model_validate(bad_empty)


def test_phase4_verdict_valid_and_invalid():
    good_ok = {
        "schema": "geminian.phase4_verdict/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "round": 1,
        "specialist": "Forge",
        "manuscript_path": "Geminian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "manuscript_sha256": SHA_A,
        "verdict": "OK",
        "verdict_code": "CHARACTER-CANON OK",
        "blocking_charges": [],
        "modified_scenes_checked": [{"start": 1, "end": 40}],
        "candidate_deltas": [
            {"character": "Fortress Rover", "unchanged_state": True}
        ],
    }
    assert Phase4Verdict.model_validate(good_ok).verdict == "OK"

    # Invalid 1: OK with blocking charge
    bad_ok_charge = dict(
        good_ok,
        blocking_charges=[
            {
                "id": "C1",
                "severity": "Major",
                "lines": {"start": 10, "end": 12},
                "rule_ref": "Canon §2",
                "evidence_quote": "wrong quote",
                "defect": "mismatch",
                "required_fix_constraint": "fix it",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_ok_charge)

    # Invalid 2: Scourge emitting candidate_deltas
    bad_scourge = dict(
        good_ok,
        specialist="Scourge",
        verdict_code="PROSE OK / INQUISITION CLEAR",
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_scourge)

    # Invalid 3: unchanged_state=True with target_path
    bad_delta = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": True,
                "target_path": "Geminian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_delta)

    # Invalid 4: extra creative_pitch rejected
    bad_extra = dict(good_ok, creative_pitch="Maybe add a car chase")
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_extra)


def test_phase5_receipt_valid_and_invalid():
    good = {
        "schema": "geminian.phase5_receipt/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "manuscript_sha256": SHA_A,
        "acceptance_basis": "standing_waiver",
        "character_actions": [
            {
                "character": "Reinhart",
                "officer": "Forge",
                "action": "patched",
                "target_path": "Geminian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "slice_verified": True,
            },
            {
                "character": "Fortress Rover",
                "officer": "Rufus",
                "action": "skipped_zero_delta",
                "slice_verified": False,
            },
        ],
        "index_update_required": False,
        "gdoc_residue_found": 0,
        "closure_state": "CLOSED / ACCEPTED & CLEANED",
        "escalations": [],
    }
    assert Phase5Receipt.model_validate(good).closure_state == "CLOSED / ACCEPTED & CLEANED"

    # Invalid 1: CLOSED with gdoc_residue_found > 0
    bad_gdoc = dict(good, gdoc_residue_found=1)
    with pytest.raises(ValidationError):
        Phase5Receipt.model_validate(bad_gdoc)

    # Invalid 2: patched without slice_verified
    bad_patch = dict(
        good,
        character_actions=[
            {
                "character": "Reinhart",
                "officer": "Forge",
                "action": "patched",
                "target_path": "Geminian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "slice_verified": False,
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase5Receipt.model_validate(bad_patch)


def test_sr5_retrieval_result_valid_and_invalid():
    good = {
        "schema": "geminian.sr5_retrieval_result/1",
        "query": "focus addiction magic ceiling",
        "mode": "hybrid",
        "filters_applied": {"spoiler_gm": False},
        "index_version": "1.0",
        "embed_model": "BAAI/bge-small-en-v1.5",
        "hits": [
            {
                "chunk_id": "abc1234567890def",
                "source_file": "shadowrunfiftheditioncorerulebook_V2.txt",
                "book_title": "Shadowrun Fifth Edition Core Rulebook",
                "chapter": "MAGIC",
                "section_heading": "FOCI",
                "pdf_page": 318,
                "printed_page_hint": "318",
                "start_line": 1000,
                "end_line": 1045,
                "score_rrf": 0.032,
                "content_type": "rules_mechanic",
                "spoiler_gm": False,
                "conditional_canon": False,
                "evidence_label": "UNVERIFIED_LOCATOR",
                "excerpt": "Synthetic placeholder excerpt for schema test.",
            }
        ],
    }
    assert SR5RetrievalResult.model_validate(good).hits[0].evidence_label == "UNVERIFIED_LOCATOR"

    # Invalid 1: evidence_label forged as RULE-VERIFIED
    bad_lbl = dict(good, hits=[dict(good["hits"][0], evidence_label="RULE-VERIFIED")])
    with pytest.raises(ValidationError):
        SR5RetrievalResult.model_validate(bad_lbl)

    # Invalid 2: end_line < start_line
    bad_lines = dict(good, hits=[dict(good["hits"][0], start_line=1050, end_line=1040)])
    with pytest.raises(ValidationError):
        SR5RetrievalResult.model_validate(bad_lines)


def test_inbox_envelope_valid_and_invalid():
    good = {
        "schema": "geminian.inbox_envelope/1",
        "date": "2026-12-21",
        "from_officer": "LATTICE",
        "to_officer": "ARCHIBALD",
        "workstream": "TEST",
        "lifecycle_status": "OPEN",
    }
    assert InboxEnvelope.model_validate(good).to_officer == "ARCHIBALD"

    with pytest.raises(ValidationError):
        InboxEnvelope.model_validate({"schema": "geminian.inbox_envelope/1", "date": "2026-12-21"})

    with pytest.raises(ValidationError):
        InboxEnvelope.model_validate(dict(good, bogus="x"))
