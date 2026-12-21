"""Shared strict Pydantic v2 types for Geminian control-plane models."""

from __future__ import annotations

import re
from enum import Enum
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, model_validator

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_DRIVE_PREFIX_RE = re.compile(r"^[A-Za-z]:")


def _validate_rel_path(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("RelPath must be a non-empty string")
    if "\\" in value:
        raise ValueError("RelPath must use forward slashes ('/'), not backslashes")
    if _DRIVE_PREFIX_RE.match(value) or value.startswith("/"):
        raise ValueError("RelPath must be workspace-relative, not absolute")
    parts = value.split("/")
    if any(p == ".." for p in parts):
        raise ValueError("RelPath must not contain '..' parent traversal")
    return value


def _validate_sha256(value: str) -> str:
    if not isinstance(value, str) or not _SHA256_RE.match(value):
        raise ValueError("Sha256 must be exactly 64 lowercase hexadecimal characters")
    return value


RelPath = Annotated[str, AfterValidator(_validate_rel_path)]
Sha256 = Annotated[str, AfterValidator(_validate_sha256)]


class Officer(str, Enum):
    FORGE = "Forge"
    ATLAS = "Atlas"
    RUFUS = "Rufus"
    SCOURGE = "Scourge"
    VIRGIL = "Virgil"
    BASTION = "Bastion"
    ARCHIBALD = "Archibald"
    WORK = "Work"


class StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
        str_strip_whitespace=True,
    )


class LineRange(StrictModel):
    start: int = Field(ge=1)
    end: int = Field(ge=1)

    @model_validator(mode="after")
    def _check_order(self) -> "LineRange":
        if self.end < self.start:
            raise ValueError(f"LineRange end ({self.end}) must be >= start ({self.start})")
        return self
