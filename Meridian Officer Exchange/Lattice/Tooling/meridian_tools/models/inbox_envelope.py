"""Pydantic model for optional Mode C inbox envelope linting."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from .common import StrictModel


class InboxEnvelope(StrictModel):
    schema_id: Literal["meridian.inbox_envelope/1"] = Field(
        default="meridian.inbox_envelope/1",
        alias="schema",
    )
    date: str = Field(min_length=1)
    from_officer: str = Field(min_length=1)
    to_officer: str = Field(min_length=1)
    workstream: str = Field(min_length=1)
    lifecycle_status: str = Field(min_length=1)
    disposition_note: str | None = None
