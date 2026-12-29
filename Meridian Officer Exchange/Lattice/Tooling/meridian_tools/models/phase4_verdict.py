"""Pydantic models for Phase 4 specialist verdicts and candidate deltas."""

from __future__ import annotations

from typing import Literal

from pydantic import Field, RootModel, model_validator

from .common import LineRange, RelPath, Sha256, StrictModel

SpecialistName = Literal["Forge", "Atlas", "Rufus", "Scourge", "Virgil"]
VerdictCode = Literal[
    "CHARACTER-CANON OK",
    "LORE OK",
    "MECHANICS OK",
    "PROSE OK / INQUISITION CLEAR",
    "MACRO OK",
]

ForgeDeltaType = Literal[
    "narrative_update",
    "established_shift",
    "open_discovery",
    "guardrail_update",
]
FORGE_DELTA_TYPES: frozenset[str] = frozenset(
    {
        "narrative_update",
        "established_shift",
        "open_discovery",
        "guardrail_update",
    }
)
RufusDeltaType = Literal[
    "capability_advancement",
    "asset_and_ware",
    "resource_and_condition",
    "frontier_update",
]
RUFUS_DELTA_TYPES: frozenset[str] = frozenset(
    {
        "capability_advancement",
        "asset_and_ware",
        "resource_and_condition",
        "frontier_update",
    }
)
AtlasDeltaType = Literal[
    "place_state_update",
    "tied_npc_update",
    "world_pressure_and_discovery",
    "world_guardrail_update",
]
ATLAS_DELTA_TYPES: frozenset[str] = frozenset(
    {
        "place_state_update",
        "tied_npc_update",
        "world_pressure_and_discovery",
        "world_guardrail_update",
    }
)


_ALLOWED_ATLAS_ROOT = "meridian — artifact storage"
_ALLOWED_CHARACTER_ROOT = "meridian — characters"


def _is_allowed_atlas_target(path: str) -> bool:
    """Return True only for mutable project world artifacts inside Meridian — Artifact Storage/."""
    norm = path.replace("\\", "/").strip().lower()
    parts = [p for p in norm.split("/") if p]
    if len(parts) < 2 or parts[0] != _ALLOWED_ATLAS_ROOT:
        return False
    if "archive" in parts[1:-1] or "shadowrun books" in parts[1:-1]:
        return False
    basename = parts[-1]
    if basename in ("shadowrun_baseline.md", "seattle 2075 production brief.md"):
        return False
    if basename.startswith("seattle 2075 unified scene reference"):
        return False
    if basename.startswith("lexicon"):
        return False
    if "sixth world name database" in basename:
        return False
    return True


def _is_allowed_character_target(path: str) -> bool:
    """Return True only for active character dossiers/sheets inside Meridian — Characters/."""
    norm = path.replace("\\", "/").strip().lower()
    parts = [p for p in norm.split("/") if p]
    if len(parts) < 2 or parts[0] != _ALLOWED_CHARACTER_ROOT:
        return False
    if "archive" in parts[1:-1]:
        return False
    basename = parts[-1]
    if basename.startswith("characters — current dossier index"):
        return False
    return True


TagTransition = Literal[
    "none",
    "ESTABLISHED_REWRITE",
    "OPEN_TO_ESTABLISHED",
    "OPEN_SHARPENED",
    "NEW_GUARDRAIL",
    "LOCKED_ESCALATION",
]

_SPECIALIST_CODE_MAP: dict[str, str] = {
    "Forge": "CHARACTER-CANON OK",
    "Atlas": "LORE OK",
    "Rufus": "MECHANICS OK",
    "Scourge": "PROSE OK / INQUISITION CLEAR",
    "Virgil": "MACRO OK",
}


class BlockingCharge(StrictModel):
    id: str = Field(min_length=1)
    severity: Literal["Fatal", "Major"]
    lines: LineRange
    rule_ref: str = Field(min_length=1)
    evidence_quote: str = Field(min_length=1, max_length=300)
    defect: str = Field(min_length=1)
    required_fix_constraint: str = Field(min_length=1)


class CandidateDelta(StrictModel):
    character: str = Field(
        min_length=1,
        description=(
            "Character name (Forge/Rufus) or durable place / project world entity name (Atlas)."
        ),
    )
    unchanged_state: bool
    target_path: RelPath | None = Field(
        default=None,
        description=(
            "Required when unchanged_state=false (null when unchanged_state=true). "
            "Forge/Rufus must target 'Meridian — Characters/'; Atlas must target 'Meridian — Artifact Storage/' "
            "(excluding archive subfolders and immutable published baselines)."
        ),
    )
    target_section: str | None = Field(
        default=None,
        description="Required non-empty target heading/section span(s) when unchanged_state=false.",
    )
    delta_type: str | None = Field(
        default=None,
        description=(
            "Required closed officer enum when unchanged_state=false: "
            "Forge (narrative_update|established_shift|open_discovery|guardrail_update), "
            "Rufus (capability_advancement|asset_and_ware|resource_and_condition|frontier_update), "
            "Atlas (place_state_update|tied_npc_update|world_pressure_and_discovery|world_guardrail_update)."
        ),
    )
    proposed_delta: str | None = Field(
        default=None,
        min_length=1,
        description="Required self-contained Phase 5 edit payload when unchanged_state=false (null when unchanged_state=true).",
    )
    tag_transition: TagTransition | None = Field(
        default=None,
        description="Required for Forge and Atlas when unchanged_state=false; must be null for Rufus.",
    )
    source_lines: list[LineRange] = Field(default_factory=list)
    conflict_flag: bool = False
    escalation_reason: str | None = None

    @model_validator(mode="after")
    def _check_delta_invariants(self) -> "CandidateDelta":
        if self.unchanged_state:
            if self.target_path is not None or self.target_section is not None:
                raise ValueError(
                    "unchanged_state=true must not set target_path or target_section"
                )
            if self.proposed_delta is not None:
                raise ValueError("unchanged_state=true must not set proposed_delta")
            if self.tag_transition is not None and self.tag_transition != "none":
                raise ValueError(
                    "unchanged_state=true must not set a non-'none' tag_transition"
                )
        else:
            if self.delta_type is None or not self.delta_type.strip():
                raise ValueError("unchanged_state=false requires delta_type")
        if self.tag_transition == "LOCKED_ESCALATION" and not self.conflict_flag:
            raise ValueError(
                "tag_transition='LOCKED_ESCALATION' requires conflict_flag=true and escalation_reason"
            )
        if self.conflict_flag and not self.escalation_reason:
            raise ValueError("conflict_flag=true requires non-empty escalation_reason")
        return self


class Phase4Verdict(StrictModel):
    schema_id: Literal["meridian.phase4_verdict/1"] = Field(
        default="meridian.phase4_verdict/1",
        alias="schema",
    )
    run_id: str = Field(min_length=1)
    round: int = Field(ge=1)
    specialist: SpecialistName
    manuscript_path: RelPath
    manuscript_sha256: Sha256
    verdict: Literal["OK", "HOLD"]
    verdict_code: VerdictCode
    blocking_charges: list[BlockingCharge] = Field(default_factory=list)
    modified_scenes_checked: list[LineRange] = Field(default_factory=list)
    candidate_deltas: list[CandidateDelta] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_verdict_invariants(self) -> "Phase4Verdict":
        expected_code = _SPECIALIST_CODE_MAP[self.specialist]
        if self.verdict_code != expected_code:
            raise ValueError(
                f"specialist '{self.specialist}' must use verdict_code '{expected_code}', "
                f"got '{self.verdict_code}'"
            )
        if self.verdict == "OK" and len(self.blocking_charges) > 0:
            raise ValueError("verdict='OK' requires blocking_charges=[]")
        if self.verdict == "HOLD" and len(self.blocking_charges) == 0:
            raise ValueError("verdict='HOLD' requires at least one blocking_charge")
        if self.candidate_deltas and self.specialist not in ("Forge", "Rufus", "Atlas"):
            raise ValueError(
                f"Only Forge, Rufus, and Atlas may emit candidate_deltas, not '{self.specialist}'"
            )
        if self.specialist == "Rufus":
            for idx, d in enumerate(self.candidate_deltas):
                if d.tag_transition is not None:
                    raise ValueError(
                        f"candidate_deltas[{idx}]: only Forge and Atlas may set tag_transition, not 'Rufus'"
                    )
                if d.target_path is not None and not _is_allowed_character_target(d.target_path):
                    raise ValueError(
                        f"candidate_deltas[{idx}]: Rufus target_path must reside inside "
                        f"'Meridian — Characters/' (non-archive), got '{d.target_path}'"
                    )
                if not d.unchanged_state:
                    if d.target_path is None:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Rufus changed delta requires non-null target_path"
                        )
                    if d.target_section is None or not d.target_section.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Rufus changed delta requires non-empty target_section"
                        )
                    if d.proposed_delta is None or not d.proposed_delta.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Rufus changed delta requires non-empty proposed_delta"
                        )
                    if d.delta_type not in RUFUS_DELTA_TYPES:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Rufus changed delta must use "
                            f"closed delta_type in {sorted(RUFUS_DELTA_TYPES)}, got '{d.delta_type}'"
                        )
        elif self.specialist == "Forge":
            for idx, d in enumerate(self.candidate_deltas):
                if d.target_path is not None and not _is_allowed_character_target(d.target_path):
                    raise ValueError(
                        f"candidate_deltas[{idx}]: Forge target_path must reside inside "
                        f"'Meridian — Characters/' (non-archive), got '{d.target_path}'"
                    )
                if not d.unchanged_state:
                    if d.target_path is None:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Forge changed delta requires non-null target_path"
                        )
                    if d.target_section is None or not d.target_section.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Forge changed delta requires non-empty target_section"
                        )
                    if d.proposed_delta is None or not d.proposed_delta.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Forge changed delta requires non-empty proposed_delta"
                        )
                    if d.tag_transition is None:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Forge changed delta requires non-null tag_transition"
                        )
                    if d.delta_type not in FORGE_DELTA_TYPES:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Forge changed delta must use "
                            f"closed delta_type in {sorted(FORGE_DELTA_TYPES)}, got '{d.delta_type}'"
                        )
        elif self.specialist == "Atlas":
            for idx, d in enumerate(self.candidate_deltas):
                if d.target_path is not None and not _is_allowed_atlas_target(d.target_path):
                    raise ValueError(
                        f"candidate_deltas[{idx}]: Atlas target_path must reside inside "
                        f"'Meridian — Artifact Storage/' (non-archive, excluding immutable published baselines), "
                        f"got '{d.target_path}'"
                    )
                if not d.unchanged_state:
                    if d.target_path is None:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Atlas changed delta requires non-null target_path"
                        )
                    if d.target_section is None or not d.target_section.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Atlas changed delta requires non-empty target_section"
                        )
                    if d.proposed_delta is None or not d.proposed_delta.strip():
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Atlas changed delta requires non-empty proposed_delta"
                        )
                    if d.tag_transition is None:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Atlas changed delta requires non-null tag_transition"
                        )
                    if d.delta_type not in ATLAS_DELTA_TYPES:
                        raise ValueError(
                            f"candidate_deltas[{idx}]: Atlas changed delta must use "
                            f"closed delta_type in {sorted(ATLAS_DELTA_TYPES)}, got '{d.delta_type}'"
                        )
        return self


class Phase4Verdicts(RootModel[list[Phase4Verdict]]):
    """Array of append-only Phase 4 specialist verdict objects."""

    root: list[Phase4Verdict]
