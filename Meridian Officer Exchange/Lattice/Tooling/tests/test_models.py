"""Unit tests for all Meridian Pydantic v2 control-plane models (>=1 valid, >=2 invalid each)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from meridian_tools.models import (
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
        "schema": "meridian.run_contract/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "created": "2026-12-22",
        "registry_version": "v6.36",
        "manuscript_path": "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "checkpoint_path": "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Literary voice",
                "path": "Meridian Officer Exchange/Lattice/Production Artifacts/Work Execution/Literary_voice — v1.8 — CURRENT.md",
                "owner": "Director / Lattice",
                "release": "v1.8",
            }
        ],
        "characters": [
            {
                "name": "Reinhart",
                "dossier_paths": ["Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md"],
                "sheet_path": "Meridian — Characters/Reinhart/Reinhart — Meridian Mechanical Character Sheet — HUMAN ACCEPTED.md",
            }
        ],
        "phase": {"current": 4, "status": "PHASE_4_AUDIT"},
    }


def test_run_contract_valid_and_invalid():
    m = RunContract.model_validate(_valid_run_contract())
    assert m.run_id == "TRIO_BOOK_B34_20261222_G01"

    bad_path = _valid_run_contract()
    bad_path["manuscript_path"] = "D:\\Drive\\Meridian\\TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_path)

    bad_stem = _valid_run_contract()
    bad_stem["checkpoint_path"] = "Meridian — Prose/Trio Book — B34/OTHER_RUN_CHECKPOINT.md"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_stem)

    bad_extra = _valid_run_contract()
    bad_extra["unsolicited_field"] = "nope"
    with pytest.raises(ValidationError):
        RunContract.model_validate(bad_extra)


def test_firewalls_valid_and_invalid():
    good = {
        "schema": "meridian.firewalls/1",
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
        "schema": "meridian.bastion_brief/1",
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
        "schema": "meridian.phase4_verdict/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "round": 1,
        "specialist": "Forge",
        "manuscript_path": "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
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
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_delta)

    # Invalid 4: extra creative_pitch rejected
    bad_extra = dict(good_ok, creative_pitch="Maybe add a car chase")
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_extra)

    # Valid Forge delta with proposed_delta and tag_transition using closed Forge enum
    good_forge_delta = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "target_section": "§6 Emotional Mechanics",
                "delta_type": "established_shift",
                "proposed_delta": "Still defaults to practical deflection, now pauses before dismissing direct concern.",
                "tag_transition": "ESTABLISHED_REWRITE",
                "source_lines": [{"start": 100, "end": 124}],
            }
        ],
    )
    parsed_forge = Phase4Verdict.model_validate(good_forge_delta)
    assert parsed_forge.candidate_deltas[0].proposed_delta.startswith("Still defaults")
    assert parsed_forge.candidate_deltas[0].tag_transition == "ESTABLISHED_REWRITE"

    # Valid Rufus mechanical delta with proposed_delta and closed Rufus delta_type enum
    good_rufus = {
        "schema": "meridian.phase4_verdict/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "round": 1,
        "specialist": "Rufus",
        "manuscript_path": "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "manuscript_sha256": SHA_A,
        "verdict": "OK",
        "verdict_code": "MECHANICS OK",
        "blocking_charges": [],
        "modified_scenes_checked": [],
        "candidate_deltas": [
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Meridian Mechanical Character Sheet — HUMAN ACCEPTED.md",
                "target_section": "§00, §07",
                "delta_type": "resource_and_condition",
                "proposed_delta": "§00 Liquid Nuyen: 5,000¥ → 3,500¥; §07: 12 rounds expended. Cascade: none.",
                "source_lines": [{"start": 40, "end": 55}],
            }
        ],
    }
    assert Phase4Verdict.model_validate(good_rufus).specialist == "Rufus"

    # Invalid 5: Forge delta must use closed 4-value delta_type enum even when tag_transition is None (bypass closed)
    bad_forge_enum = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "target_section": "§6",
                "delta_type": "flaw_counter_increment",
                "proposed_delta": "Incremented counter.",
                "tag_transition": "ESTABLISHED_REWRITE",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_forge_enum)

    bad_forge_null_tag_bypass = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "target_section": "§6",
                "delta_type": "established_shift",
                "proposed_delta": "Missing tag_transition should be rejected.",
                "tag_transition": None,
            }
        ],
    )
    with pytest.raises(ValidationError, match="non-null tag_transition"):
        Phase4Verdict.model_validate(bad_forge_null_tag_bypass)

    # Invalid 5b: Forge changed delta missing required target_path / target_section / proposed_delta
    complete_forge = good_forge_delta["candidate_deltas"][0]
    for missing_key, bad_val in (
        ("target_path", None),
        ("target_section", None),
        ("target_section", "   "),
        ("proposed_delta", None),
        ("tag_transition", None),
    ):
        with pytest.raises(ValidationError):
            Phase4Verdict.model_validate(
                dict(good_ok, candidate_deltas=[dict(complete_forge, **{missing_key: bad_val})])
            )

    # Invalid 5c: Forge lane isolation (must reside inside Meridian — Characters/, non-archive, non-index)
    for bad_char_path in (
        "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — CURRENT.md",
        "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "Meridian — Characters/Characters — Current Dossier Index — CURRENT.md",
        "Meridian — Characters/Reinhart/Archive/Old — SUPERSEDED.md",
        "Reinhart.md",
        "GEMINI.md",
    ):
        with pytest.raises(ValidationError, match="Meridian — Characters/"):
            Phase4Verdict.model_validate(
                dict(good_ok, candidate_deltas=[dict(complete_forge, target_path=bad_char_path)])
            )

    # Invalid 6: Rufus cannot set Forge tag_transition
    bad_rufus_tag = dict(
        good_rufus,
        candidate_deltas=[
            dict(good_rufus["candidate_deltas"][0], tag_transition="none")
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_rufus_tag)

    # Invalid 6b: Rufus changed delta must use closed 4-value delta_type enum
    bad_rufus_enum = dict(
        good_rufus,
        candidate_deltas=[
            dict(
                good_rufus["candidate_deltas"][0],
                delta_type="nuyen_and_ammo_reconciliation",
            )
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_rufus_enum)

    # Invalid 6c: Rufus changed delta missing required target_path / target_section / proposed_delta
    complete_rufus = good_rufus["candidate_deltas"][0]
    for missing_key, bad_val in (
        ("target_path", None),
        ("target_section", None),
        ("target_section", "   "),
        ("proposed_delta", None),
    ):
        with pytest.raises(ValidationError):
            Phase4Verdict.model_validate(
                dict(good_rufus, candidate_deltas=[dict(complete_rufus, **{missing_key: bad_val})])
            )

    # Invalid 6d: Rufus lane isolation (must reside inside Meridian — Characters/, non-archive, non-index)
    for bad_rufus_path in (
        "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — CURRENT.md",
        "Meridian — Prose/Trio Book — B34/TRIO_BOOK_B34_20261222_G01_MANUSCRIPT.md",
        "Meridian — Characters/Characters — Current Dossier Index — CURRENT.md",
        "Meridian — Characters/Reinhart/Archive/Old — SUPERSEDED.md",
        "Sheet.md",
    ):
        with pytest.raises(ValidationError, match="Meridian — Characters/"):
            Phase4Verdict.model_validate(
                dict(good_rufus, candidate_deltas=[dict(complete_rufus, target_path=bad_rufus_path)])
            )

    # Invalid 7: unchanged_state=True must not set proposed_delta or non-'none' tag_transition
    bad_unchanged_proposed = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": True,
                "proposed_delta": "Nothing changed.",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_unchanged_proposed)

    bad_unchanged_tag = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": True,
                "tag_transition": "OPEN_SHARPENED",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_unchanged_tag)

    # Invalid 8: LOCKED_ESCALATION requires conflict_flag=True and escalation_reason
    bad_locked_no_flag = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "target_section": "§4",
                "delta_type": "guardrail_update",
                "proposed_delta": "Broke locked moral limit under duress.",
                "tag_transition": "LOCKED_ESCALATION",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_locked_no_flag)

    good_locked_with_flag = dict(
        good_ok,
        candidate_deltas=[
            {
                "character": "Reinhart",
                "unchanged_state": False,
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "target_section": "§4",
                "delta_type": "guardrail_update",
                "proposed_delta": "Broke locked moral limit under duress.",
                "tag_transition": "LOCKED_ESCALATION",
                "conflict_flag": True,
                "escalation_reason": "Director approval required to alter LOCKED baseline.",
            }
        ],
    )
    assert Phase4Verdict.model_validate(good_locked_with_flag).candidate_deltas[0].conflict_flag is True


def test_phase4_verdict_atlas_living_world_deltas():
    base_atlas = {
        "schema": "meridian.phase4_verdict/1",
        "run_id": "BOOK2_B01_20261229_G01",
        "round": 1,
        "specialist": "Atlas",
        "manuscript_path": "Meridian — Prose/Book 2 — B01/BOOK2_B01_20261229_G01_MANUSCRIPT.md",
        "manuscript_sha256": SHA_A,
        "verdict": "OK",
        "verdict_code": "LORE OK",
        "blocking_charges": [],
        "modified_scenes_checked": [],
        "candidate_deltas": [],
    }

    # Valid 1: Zero-delta Atlas verdict (triggers Phase 5 zero-overhead skip)
    assert Phase4Verdict.model_validate(base_atlas).candidate_deltas == []

    # Valid 2: Unchanged-state Atlas verdict with null target_path / proposed_delta
    unchanged_atlas = dict(
        base_atlas,
        candidate_deltas=[{"character": "Harbor Crane Garage", "unchanged_state": True}],
    )
    assert Phase4Verdict.model_validate(unchanged_atlas).candidate_deltas[0].unchanged_state is True

    # Valid 3: All 4 closed ATLAS_DELTA_TYPES with TagTransition on pinned project Durable Place / Primer
    valid_deltas = [
        {
            "character": "Harbor Crane Garage",
            "unchanged_state": False,
            "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
            "target_section": "§00, §2",
            "delta_type": "place_state_update",
            "proposed_delta": "§00 & §2: Rear bay roller shutter now carries a welded steel crossbar lock installed after the break-in.",
            "tag_transition": "ESTABLISHED_REWRITE",
            "source_lines": [{"start": 120, "end": 148}],
        },
        {
            "character": "Harbor Crane Garage",
            "unchanged_state": False,
            "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
            "target_section": "§3",
            "delta_type": "tied_npc_update",
            "proposed_delta": "§3 Night Mechanic: Graduated from [OPEN] unnamed role to recurring named mechanic 'Maren Solis' (verified against Name DB); stays strictly shift-bound.",
            "tag_transition": "OPEN_TO_ESTABLISHED",
            "source_lines": [{"start": 180, "end": 210}],
        },
        {
            "character": "Ballard Canal Dockside Primer",
            "unchanged_state": False,
            "target_path": "Meridian — Artifact Storage/Book 2/Ballard Canal — Project Setting Primer — CURRENT.md",
            "target_section": "§00",
            "delta_type": "world_pressure_and_discovery",
            "proposed_delta": "§00 Local Heat: Knight Errant harbor patrol sweeps increased after the warehouse alarm; [OPEN] barge-slip shortcut hook sharpened.",
            "tag_transition": "OPEN_SHARPENED",
        },
        {
            "character": "Harbor Crane Garage",
            "unchanged_state": False,
            "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
            "target_section": "§1, §5",
            "delta_type": "world_guardrail_update",
            "proposed_delta": "§1 [REJECTED]: Garage roof has zero direct sightline to the naval lock gate; §5 era boundary noted.",
            "tag_transition": "NEW_GUARDRAIL",
        },
    ]
    parsed = Phase4Verdict.model_validate(dict(base_atlas, candidate_deltas=valid_deltas))
    assert len(parsed.candidate_deltas) == 4
    assert [d.delta_type for d in parsed.candidate_deltas] == [
        "place_state_update",
        "tied_npc_update",
        "world_pressure_and_discovery",
        "world_guardrail_update",
    ]

    # Valid 4: Atlas LOCKED_ESCALATION with conflict_flag=True and escalation_reason
    good_locked = dict(
        base_atlas,
        candidate_deltas=[
            {
                "character": "Harbor Crane Garage",
                "unchanged_state": False,
                "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                "target_section": "§2",
                "delta_type": "place_state_update",
                "proposed_delta": "Structural bulkhead destroyed by explosive breach, rendering the pinned place uninhabitable.",
                "tag_transition": "LOCKED_ESCALATION",
                "conflict_flag": True,
                "escalation_reason": "Permanent destruction of a pinned Durable Place requires Director adjudication.",
            }
        ],
    )
    assert Phase4Verdict.model_validate(good_locked).candidate_deltas[0].tag_transition == "LOCKED_ESCALATION"

    # Invalid 1: Atlas LOCKED_ESCALATION without conflict_flag=True
    bad_locked = dict(
        base_atlas,
        candidate_deltas=[
            {
                "character": "Harbor Crane Garage",
                "unchanged_state": False,
                "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                "target_section": "§2",
                "delta_type": "place_state_update",
                "proposed_delta": "Broke locked structural premise.",
                "tag_transition": "LOCKED_ESCALATION",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_locked)

    # Invalid 2: Atlas changed delta with invalid delta_type (not in ATLAS_DELTA_TYPES)
    bad_dtype = dict(
        base_atlas,
        candidate_deltas=[
            {
                "character": "Harbor Crane Garage",
                "unchanged_state": False,
                "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                "target_section": "§00",
                "delta_type": "narrative_update",
                "proposed_delta": "Wrong officer delta type.",
                "tag_transition": "none",
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase4Verdict.model_validate(bad_dtype)

    # Invalid 3: Atlas targeting anything outside Meridian — Artifact Storage/ allowlist or immutable baseline is rejected
    forbidden_paths = [
        "GEMINI.md",
        "StrayRootFile.md",
        "Unknown Root Lane/Custom Place — CURRENT.md",
        "Meridian Officer Exchange/Lattice/Production Artifacts/Setting References/Shadowrun_baseline.md",
        "Meridian Officer Exchange/Lattice/Production Artifacts/Setting References/Seattle 2075 Production Brief.md",
        "Meridian Officer Exchange/Lattice/Production Artifacts/Setting References/Seattle 2075 Unified Scene Reference — CURRENT — 2026-11-06.md",
        "Meridian Officer Exchange/Lattice/Production Artifacts/Literary Methods/Lexicon Switchboard — CURRENT.md",
        "Meridian Officer Exchange/Lattice/Production Artifacts/Setting References/Atlas — Sixth World Name Database v1.0 — CURRENT.md",
        "Shadowrun Books/shadowrunfiftheditioncorerulebook_V2.txt",
        "Meridian — Artifact Storage/Shadowrun_baseline.md",
        "Meridian — Artifact Storage/Seattle 2075 Production Brief.md",
        "Meridian — Artifact Storage/Seattle 2075 Unified Scene Reference — CURRENT.md",
        "Meridian — Artifact Storage/Lexicon I — CURRENT.md",
        "Meridian — Artifact Storage/Atlas — Sixth World Name Database v1.0 — CURRENT.md",
        "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
        "Meridian — Governance Sources/Meridian Family Charter v3.11 — CURRENT.md",
        "Meridian Officer Exchange/Atlas/Active Sources/Atlas — Shadowrun Lore Officer — Officer Charter v2.5 — CURRENT.md",
        "Meridian — Prose/Book 2 — B01/BOOK2_B01_20261229_G01_MANUSCRIPT.md",
        "Archive/Legacy Place — ARCHIVE.md",
        "Meridian — Artifact Storage/Book 2/Archive/Old Place — SUPERSEDED.md",
    ]
    for bad_path in forbidden_paths:
        bad_imm = dict(
            base_atlas,
            candidate_deltas=[
                {
                    "character": "Forbidden Target",
                    "unchanged_state": False,
                    "target_path": bad_path,
                    "target_section": "§1",
                    "delta_type": "place_state_update",
                    "proposed_delta": "Attempted mutation of forbidden lane or immutable baseline.",
                    "tag_transition": "ESTABLISHED_REWRITE",
                }
            ],
        )
        with pytest.raises(ValidationError, match="Meridian — Artifact Storage/"):
            Phase4Verdict.model_validate(bad_imm)

    # Valid 5: Legitimate Book 2 project setting primer whose filename starts with "Seattle 2075" passes
    good_seattle_project_primer = dict(
        base_atlas,
        candidate_deltas=[
            {
                "character": "Seattle 2075 — Ballard Canal Primer",
                "unchanged_state": False,
                "target_path": "Meridian — Artifact Storage/Book 2/Seattle 2075 — Ballard Canal Primer — CURRENT.md",
                "target_section": "§00",
                "delta_type": "world_pressure_and_discovery",
                "proposed_delta": "§00: Canal lock inspections tightened after night smuggling incident.",
                "tag_transition": "ESTABLISHED_REWRITE",
            }
        ],
    )
    assert Phase4Verdict.model_validate(good_seattle_project_primer).verdict == "OK"

    # Invalid 4: Atlas changed delta (unchanged_state=False) missing required Phase 5 handoff fields
    complete_delta = {
        "character": "Harbor Crane Garage",
        "unchanged_state": False,
        "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
        "target_section": "§00",
        "delta_type": "place_state_update",
        "proposed_delta": "§00: Welded crossbar installed on rear roller shutter.",
        "tag_transition": "ESTABLISHED_REWRITE",
    }
    for missing_key, bad_val in (
        ("target_path", None),
        ("target_section", None),
        ("target_section", "   "),
        ("proposed_delta", None),
        ("tag_transition", None),
    ):
        incomplete = dict(complete_delta, **{missing_key: bad_val})
        with pytest.raises(ValidationError):
            Phase4Verdict.model_validate(dict(base_atlas, candidate_deltas=[incomplete]))


def test_phase5_receipt_valid_and_invalid():
    good = {
        "schema": "meridian.phase5_receipt/1",
        "run_id": "TRIO_BOOK_B34_20261222_G01",
        "manuscript_sha256": SHA_A,
        "acceptance_basis": "standing_waiver",
        "character_actions": [
            {
                "character": "Reinhart",
                "officer": "Forge",
                "action": "patched",
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "slice_verified": True,
            },
            {
                "character": "Fortress Rover",
                "officer": "Rufus",
                "action": "skipped_zero_delta",
                "slice_verified": False,
            },
            {
                "character": "Harbor Crane Garage",
                "officer": "Atlas",
                "action": "patched",
                "target_path": "Meridian — Artifact Storage/Book 2/Harbor Crane Garage — Ballard Reference — CURRENT.md",
                "slice_verified": True,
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
                "target_path": "Meridian — Characters/Reinhart/Reinhart — Character — CURRENT.md",
                "slice_verified": False,
            }
        ],
    )
    with pytest.raises(ValidationError):
        Phase5Receipt.model_validate(bad_patch)


def test_sr5_retrieval_result_valid_and_invalid():
    good = {
        "schema": "meridian.sr5_retrieval_result/1",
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
        "schema": "meridian.inbox_envelope/1",
        "date": "2026-12-21",
        "from_officer": "LATTICE",
        "to_officer": "ARCHIBALD",
        "workstream": "TEST",
        "lifecycle_status": "OPEN",
    }
    assert InboxEnvelope.model_validate(good).to_officer == "ARCHIBALD"

    with pytest.raises(ValidationError):
        InboxEnvelope.model_validate({"schema": "meridian.inbox_envelope/1", "date": "2026-12-21"})

    with pytest.raises(ValidationError):
        InboxEnvelope.model_validate(dict(good, bogus="x"))
