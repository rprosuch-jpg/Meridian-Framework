"""Pydantic model for meridian:bastion_brief control block."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from .common import Sha256, StrictModel


class BastionAssignment(StrictModel):
    id: str = Field(min_length=1)
    movement: str = Field(min_length=1)
    dramatic_force: str = Field(min_length=1)
    binding_constraint: str = Field(min_length=1)
    fulfillment_note: str | None = None
    canon_clash_logged: str | None = None


class BastionBrief(StrictModel):
    schema_id: Literal["meridian.bastion_brief/1"] = Field(
        default="meridian.bastion_brief/1",
        alias="schema",
    )
    run_id: str = Field(min_length=1)
    manuscript_sha256: Sha256
    arc_diagnosis: str = Field(min_length=1)
    preserve_anchors: list[str] = Field(default_factory=list)
    assignments: list[BastionAssignment] = Field(min_length=1)
