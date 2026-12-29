"""Fenced JSON control-block extraction for *_CHECKPOINT.md files."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

_FENCE_OPEN_RE = re.compile(r"^(`{3,})\s*json\s+meridian:([a-z0-9_]+)\s*$")
_FENCE_CLOSE_RE = re.compile(r"^(`{3,})\s*$")


class ExtractionError(ValueError):
    """Raised on malformed, duplicate, or unclosed control blocks."""


@dataclass(frozen=True)
class ExtractedBlock:
    name: str
    start_line: int  # 1-based inclusive fence opening line
    end_line: int    # 1-based inclusive fence closing line
    raw_json: str
    data: Any


def extract_blocks_from_text(text: str) -> dict[str, ExtractedBlock]:
    """Parse all ```json meridian:<name> blocks from Markdown text."""
    lines = text.splitlines()
    blocks: dict[str, ExtractedBlock] = {}
    in_block = False
    fence_len = 0
    block_name = ""
    start_line = 0
    buf: list[str] = []

    for idx, line in enumerate(lines, start=1):
        if not in_block:
            m = _FENCE_OPEN_RE.match(line.strip())
            if m:
                fence_len = len(m.group(1))
                block_name = m.group(2)
                if block_name in blocks:
                    raise ExtractionError(
                        f"Duplicate control block 'meridian:{block_name}' at line {idx} "
                        f"(first seen at line {blocks[block_name].start_line})"
                    )
                in_block = True
                start_line = idx
                buf = []
        else:
            mc = _FENCE_CLOSE_RE.match(line.strip())
            if mc and len(mc.group(1)) >= fence_len:
                raw = "\n".join(buf)
                try:
                    parsed = json.loads(raw)
                except json.JSONDecodeError as exc:
                    raise ExtractionError(
                        f"Invalid JSON in block 'meridian:{block_name}' "
                        f"(lines {start_line}-{idx}): {exc}"
                    ) from exc
                blocks[block_name] = ExtractedBlock(
                    name=block_name,
                    start_line=start_line,
                    end_line=idx,
                    raw_json=raw,
                    data=parsed,
                )
                in_block = False
            else:
                buf.append(line)

    if in_block:
        raise ExtractionError(
            f"Unclosed control block 'meridian:{block_name}' starting at line {start_line}"
        )
    return blocks


def extract_blocks_from_file(path: Path) -> dict[str, ExtractedBlock]:
    text = path.read_text(encoding="utf-8")
    return extract_blocks_from_text(text)


def strip_control_blocks(text: str) -> str:
    """Return checkpoint text with all meridian:* fenced blocks removed (for prose checks)."""
    lines = text.splitlines()
    out: list[str] = []
    in_block = False
    fence_len = 0
    for line in lines:
        if not in_block:
            m = _FENCE_OPEN_RE.match(line.strip())
            if m:
                in_block = True
                fence_len = len(m.group(1))
                continue
            out.append(line)
        else:
            mc = _FENCE_CLOSE_RE.match(line.strip())
            if mc and len(mc.group(1)) >= fence_len:
                in_block = False
    return "\n".join(out)
