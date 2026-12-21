"""Pydantic model for geminian:firewalls control block."""

from __future__ import annotations

from typing import Literal

from pydantic import Field, field_validator

from .common import StrictModel


class AnchorItem(StrictModel):
    id: str = Field(min_length=1)
    text: str = Field(min_length=1)
    owner: str = Field(min_length=1)
    binding: bool = True


class HardConstraint(StrictModel):
    id: str = Field(min_length=1)
    domain: Literal["canon", "lore", "mechanics", "naming"]
    text: str = Field(min_length=1)


class Firewalls(StrictModel):
    schema_id: Literal["geminian.firewalls/1"] = Field(
        default="geminian.firewalls/1",
        alias="schema",
    )
    run_id: str = Field(min_length=1)
    scourge_visible_blocks: list[str] = Field(
        default_factory=lambda: ["run_contract", "firewalls"]
    )
    anchors: list[AnchorItem] = Field(default_factory=list)
    hard_constraints: list[HardConstraint] = Field(default_factory=list)

    @field_validator("scourge_visible_blocks")
    @classmethod
    def _deny_bastion_brief(cls, value: list[str]) -> list[str]:
        if "bastion_brief" in value:
            raise ValueError(
                "FIREWALL VIOLATION: scourge_visible_blocks must never contain 'bastion_brief'"
            )
        return value
