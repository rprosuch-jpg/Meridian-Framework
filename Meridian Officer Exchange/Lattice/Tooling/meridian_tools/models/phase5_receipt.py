"""Pydantic model for meridian:phase5_receipt control block."""

from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from .common import RelPath, Sha256, StrictModel


class CharacterAction(StrictModel):
    character: str = Field(
        min_length=1,
        description=(
            "Character name (Forge/Rufus) or durable place / project world entity name (Atlas)."
        ),
    )
    officer: Literal["Forge", "Rufus", "Atlas"]
    action: Literal["skipped_zero_delta", "patched", "held_for_director"]
    target_path: RelPath | None = None
    slice_verified: bool

    @model_validator(mode="after")
    def _check_action_invariants(self) -> "CharacterAction":
        if self.action == "patched":
            if not self.slice_verified:
                raise ValueError("action='patched' requires slice_verified=true")
            if self.target_path is None:
                raise ValueError("action='patched' requires target_path")
        return self


class Phase5Receipt(StrictModel):
    schema_id: Literal["meridian.phase5_receipt/1"] = Field(
        default="meridian.phase5_receipt/1",
        alias="schema",
    )
    run_id: str = Field(min_length=1)
    manuscript_sha256: Sha256
    acceptance_basis: Literal["standing_waiver", "explicit_director"]
    character_actions: list[CharacterAction] = Field(default_factory=list)
    index_update_required: bool
    gdoc_residue_found: int = Field(ge=0)
    closure_state: Literal["CLOSED / ACCEPTED & CLEANED", "PARTIAL_HOLD"]
    escalations: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_closure_invariants(self) -> "Phase5Receipt":
        if self.closure_state == "CLOSED / ACCEPTED & CLEANED":
            if self.escalations:
                raise ValueError(
                    "closure_state='CLOSED / ACCEPTED & CLEANED' requires escalations=[]"
                )
            if self.gdoc_residue_found != 0:
                raise ValueError(
                    "closure_state='CLOSED / ACCEPTED & CLEANED' requires gdoc_residue_found=0"
                )
        return self
