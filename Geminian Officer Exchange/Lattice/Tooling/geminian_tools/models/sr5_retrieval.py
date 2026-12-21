"""Pydantic model for sr5-search CLI retrieval output."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import Field, model_validator

from .common import StrictModel

ContentType = Literal[
    "rules_mechanic",
    "gear_table",
    "spell_power",
    "lore",
    "fiction_sidebar",
    "toc",
    "index",
    "glossary",
    "other",
]


class SR5Hit(StrictModel):
    chunk_id: str = Field(min_length=1)
    source_file: str = Field(min_length=1)
    book_title: str = Field(min_length=1)
    chapter: str | None = None
    section_heading: str | None = None
    pdf_page: int = Field(ge=1)
    printed_page_hint: str | None = None
    start_line: int = Field(ge=1)
    end_line: int = Field(ge=1)
    score_rrf: float
    content_type: ContentType
    spoiler_gm: bool
    conditional_canon: bool
    evidence_label: Literal["UNVERIFIED_LOCATOR"] = "UNVERIFIED_LOCATOR"
    excerpt: str = Field(max_length=400)

    @model_validator(mode="after")
    def _check_lines(self) -> "SR5Hit":
        if self.end_line < self.start_line:
            raise ValueError(
                f"end_line ({self.end_line}) must be >= start_line ({self.start_line})"
            )
        return self


class SR5RetrievalResult(StrictModel):
    schema_id: Literal["geminian.sr5_retrieval_result/1"] = Field(
        default="geminian.sr5_retrieval_result/1",
        alias="schema",
    )
    query: str = Field(min_length=1)
    mode: Literal["hybrid", "lexical", "semantic"]
    filters_applied: dict[str, Any] = Field(default_factory=dict)
    index_version: str = Field(min_length=1)
    embed_model: str = Field(min_length=1)
    hits: list[SR5Hit] = Field(default_factory=list)
