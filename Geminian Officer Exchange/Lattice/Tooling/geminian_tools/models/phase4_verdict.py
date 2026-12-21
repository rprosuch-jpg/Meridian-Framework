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
    character: str = Field(min_length=1)
    unchanged_state: bool
    target_path: RelPath | None = None
    target_section: str | None = None
    delta_type: str | None = None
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
        else:
            if self.delta_type is None or not self.delta_type.strip():
                raise ValueError("unchanged_state=false requires delta_type")
        if self.conflict_flag and not self.escalation_reason:
            raise ValueError("conflict_flag=true requires non-empty escalation_reason")
        return self


class Phase4Verdict(StrictModel):
    schema_id: Literal["geminian.phase4_verdict/1"] = Field(
        default="geminian.phase4_verdict/1",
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
        if self.candidate_deltas and self.specialist not in ("Forge", "Rufus"):
            raise ValueError(
                f"Only Forge and Rufus may emit candidate_deltas, not '{self.specialist}'"
            )
        return self


class Phase4Verdicts(RootModel[list[Phase4Verdict]]):
    """Array of append-only Phase 4 specialist verdict objects."""

    root: list[Phase4Verdict]
