"""Pydantic model for geminian:run_contract control block."""

from __future__ import annotations

from pathlib import PurePosixPath
from typing import Literal

from pydantic import Field, model_validator

from .common import RelPath, StrictModel


class PinnedSource(StrictModel):
    role: str = Field(min_length=1)
    path: RelPath
    owner: str = Field(min_length=1)
    release: str = Field(min_length=1)


class CharacterPin(StrictModel):
    name: str = Field(min_length=1)
    dossier_paths: list[RelPath] = Field(default_factory=list)
    sheet_path: RelPath | None = None


class PhaseState(StrictModel):
    current: int = Field(ge=1, le=5)
    status: str = Field(min_length=1)


class RunContract(StrictModel):
    schema_id: Literal["geminian.run_contract/1"] = Field(
        default="geminian.run_contract/1",
        alias="schema",
    )
    run_id: str = Field(min_length=1)
    created: str = Field(min_length=1)
    registry_version: str = Field(min_length=1)
    manuscript_path: RelPath
    checkpoint_path: RelPath
    pinned_sources: list[PinnedSource] = Field(min_length=1)
    characters: list[CharacterPin] = Field(default_factory=list)
    phase: PhaseState

    @model_validator(mode="after")
    def _check_run_id_matches_paths(self) -> "RunContract":
        cp_stem = PurePosixPath(self.checkpoint_path).stem
        expected_cp = f"{self.run_id}_CHECKPOINT"
        if cp_stem != expected_cp and not cp_stem.startswith(self.run_id):
            raise ValueError(
                f"checkpoint_path stem '{cp_stem}' does not match run_id '{self.run_id}'"
            )
        ms_stem = PurePosixPath(self.manuscript_path).stem
        expected_ms = f"{self.run_id}_MANUSCRIPT"
        if ms_stem != expected_ms and not ms_stem.startswith(self.run_id):
            raise ValueError(
                f"manuscript_path stem '{ms_stem}' does not match run_id '{self.run_id}'"
            )
        return self
