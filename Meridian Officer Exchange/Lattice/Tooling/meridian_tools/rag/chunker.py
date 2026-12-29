"""Structure-aware chunker for Shadowrun Books/*.txt extracts (read-only)."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from meridian_tools.ctl.hashing import sha256_file

CHUNKER_VERSION = "1.0"

_PAGE_NUM_RE = re.compile(r"^\s*(\d{1,3})\s*$")
_HEADING_RE = re.compile(r"^[A-Z0-9][A-Z0-9 &'’:\-\(\)/\.]{2,58}$")
_TABLE_HDR_RE = re.compile(
    r"\b(ACC|DV|AP|MODE|RC|AMMO|AVAIL|COST|ESSENCE|CAPACITY|HANDLING|SPEED|ACCEL|BODY|ARMOR|PILOT|SENSOR)\b"
)
_SPELL_BLOCK_RE = re.compile(r"\b(Type:\s*[MP]|Range:\s*(LOS|T|Self)|Duration:\s*[ISP]|Drain:\s*F)", re.IGNORECASE)
_TOC_LINE_RE = re.compile(r"\.{4,}\s*\d{1,3}\s*$")


@dataclass
class ChunkRecord:
    chunk_id: str
    book_id: str
    source_file: str
    book_title: str
    edition: str
    domain_tags: list[str]
    chapter: str | None
    section_heading: str | None
    pdf_page: int
    printed_page_hint: str | None
    printed_page_status: str
    start_line: int
    end_line: int
    content_type: str
    spoiler_gm: bool
    conditional_canon: bool
    text: str
    embed_text: str
    token_count: int
    source_sha256: str


def load_corpus_config(config_path: Path | None = None) -> dict[str, Any]:
    path = config_path or (Path(__file__).parent / "corpus_config.json")
    return json.loads(path.read_text(encoding="utf-8"))


def _approx_tokens(text: str) -> int:
    return max(1, len(text.split()))


def _classify_page_special(lines: list[str]) -> str | None:
    joined = "\n".join(lines[:12]).upper()
    if "TABLE OF CONTENTS" in joined or sum(1 for ln in lines if _TOC_LINE_RE.search(ln)) >= 8:
        return "toc"
    if re.search(r"^\s*INDEX\s*$", joined, re.MULTILINE) and len(lines) > 20:
        return "index"
    if re.search(r"^\s*GLOSSARY\s*$", joined, re.MULTILINE):
        return "glossary"
    return None


def _is_table_line(line: str) -> bool:
    if len(_TABLE_HDR_RE.findall(line)) >= 3:
        return True
    nums = re.findall(r"\b\d+[A-Za-z¥/\-\+]*\b", line)
    return len(nums) >= 4 and len(line) < 140


def _classify_chunk_content(text: str, page_special: str | None) -> str:
    if page_special:
        return page_special
    if len(_TABLE_HDR_RE.findall(text)) >= 3 or sum(1 for ln in text.splitlines() if _is_table_line(ln)) >= 4:
        return "gear_table"
    if len(_SPELL_BLOCK_RE.findall(text)) >= 2:
        return "spell_power"
    if re.search(r"\b(Test|Threshold|Limit|Modifier|Dice Pool|Drain|Essence|Initiative|Action)\b", text):
        return "rules_mechanic"
    return "lore"


def chunk_book_file(
    txt_path: Path,
    book_cfg: dict[str, Any],
    *,
    default_strip_patterns: list[str],
    default_header_patterns: list[str],
    target_tokens: int = 450,
    overlap_tokens: int = 55,
) -> tuple[str, list[ChunkRecord]]:
    """Read a Shadowrun Books/*.txt file read-only and emit line-anchored chunks."""
    source_sha = sha256_file(txt_path)
    raw_text = txt_path.read_text(encoding="utf-8", errors="replace")

    strip_res = [
        re.compile(p) for p in (*default_strip_patterns, *book_cfg.get("strip_patterns", []))
    ]
    header_res = [
        re.compile(p)
        for p in (*default_header_patterns, *book_cfg.get("running_header_patterns", []))
    ]

    # Walk lines preserving exact 1-based line numbers and \f page boundaries
    pages: list[dict[str, Any]] = []
    cur_lines: list[tuple[int, str]] = []
    pdf_page = 1

    for line_no, raw_line in enumerate(raw_text.split("\n"), start=1):
        raw_line = raw_line.rstrip("\r")
        if "\f" in raw_line:
            parts = raw_line.split("\f")
            if parts[0]:
                cur_lines.append((line_no, parts[0]))
            if cur_lines:
                pages.append({"pdf_page": pdf_page, "lines": cur_lines})
            for mid in parts[1:-1]:
                pdf_page += 1
                pages.append({"pdf_page": pdf_page, "lines": [(line_no, mid)] if mid else []})
            pdf_page += 1
            cur_lines = [(line_no, parts[-1])] if parts[-1] else []
        else:
            cur_lines.append((line_no, raw_line))
    if cur_lines:
        pages.append({"pdf_page": pdf_page, "lines": cur_lines})

    book_id = book_cfg["book_id"]
    source_file = book_cfg["source_file"]
    book_title = book_cfg["book_title"]
    domain_tags = list(book_cfg.get("domain_tags", []))
    spoiler_gm = bool(book_cfg.get("spoiler_gm", False))
    conditional_canon = bool(book_cfg.get("conditional_canon", False))

    chunks: list[ChunkRecord] = []
    chapter: str | None = None
    section_heading: str | None = None
    seen_ids: set[str] = set()

    def _emit_chunk(
        buf: list[tuple[int, str]],
        p_page: int,
        p_hint: str | None,
        p_status: str,
        p_special: str | None,
        forced_type: str | None = None,
    ) -> None:
        if not buf:
            return
        text = "\n".join(s for _, s in buf).strip()
        if not text:
            return
        s_line = buf[0][0]
        e_line = buf[-1][0]
        cid_raw = f"{book_id}:{s_line}:{e_line}:{CHUNKER_VERSION}"
        cid = hashlib.sha256(cid_raw.encode("utf-8")).hexdigest()[:16]
        if cid in seen_ids:
            # Disambiguate rare same-line split
            cid = hashlib.sha256(f"{cid_raw}:{len(seen_ids)}".encode("utf-8")).hexdigest()[:16]
        seen_ids.add(cid)

        ctype = forced_type or _classify_chunk_content(text, p_special)
        ctx_parts = [book_title]
        if chapter:
            ctx_parts.append(chapter)
        if section_heading and section_heading != chapter:
            ctx_parts.append(section_heading)
        embed_text = " › ".join(ctx_parts) + "\n" + text

        chunks.append(
            ChunkRecord(
                chunk_id=cid,
                book_id=book_id,
                source_file=source_file,
                book_title=book_title,
                edition="SR5",
                domain_tags=domain_tags,
                chapter=chapter,
                section_heading=section_heading,
                pdf_page=p_page,
                printed_page_hint=p_hint,
                printed_page_status=p_status,
                start_line=s_line,
                end_line=e_line,
                content_type=ctype,
                spoiler_gm=spoiler_gm,
                conditional_canon=conditional_canon,
                text=text,
                embed_text=embed_text,
                token_count=_approx_tokens(text),
                source_sha256=source_sha,
            )
        )

    for page in pages:
        p_num: int = page["pdf_page"]
        raw_page_lines: list[tuple[int, str]] = page["lines"]
        if not raw_page_lines:
            continue

        # Parse printed_page_hint from head/tail standalone 1-3 digit line
        p_hint: str | None = None
        p_status = "absent"
        check_indices = list(range(min(3, len(raw_page_lines)))) + list(
            range(max(0, len(raw_page_lines) - 3), len(raw_page_lines))
        )
        for ci in check_indices:
            m = _PAGE_NUM_RE.match(raw_page_lines[ci][1])
            if m:
                p_hint = m.group(1)
                p_status = "parsed_hint"
                break

        # Filter watermarks and running headers while preserving original line numbers
        clean_lines: list[tuple[int, str]] = []
        for ln_no, ln_txt in raw_page_lines:
            s = ln_txt.strip()
            if not s:
                clean_lines.append((ln_no, ""))
                continue
            if any(r.match(s) for r in strip_res) or any(r.match(s) for r in header_res):
                continue
            if _PAGE_NUM_RE.match(s) and s == p_hint:
                continue
            clean_lines.append((ln_no, ln_txt.rstrip()))

        plain_texts = [t for _, t in clean_lines if t.strip()]
        if not plain_texts:
            continue
        p_special = _classify_page_special(plain_texts)

        # Accumulate chunks within page respecting headings & stat-table headers
        buf: list[tuple[int, str]] = []
        buf_tokens = 0
        active_table_hdr: tuple[int, str] | None = None

        for ln_no, ln_txt in clean_lines:
            stripped = ln_txt.strip()
            if not stripped:
                if buf and buf_tokens >= target_tokens:
                    _emit_chunk(buf, p_num, p_hint, p_status, p_special)
                    # Keep ~overlap_tokens tail lines
                    tail: list[tuple[int, str]] = []
                    t_tok = 0
                    for item in reversed(buf):
                        t_tok += _approx_tokens(item[1])
                        tail.append(item)
                        if t_tok >= overlap_tokens:
                            break
                    buf = list(reversed(tail))
                    buf_tokens = t_tok
                continue

            # Detect uppercase heading
            if (
                len(stripped) <= 60
                and _HEADING_RE.match(stripped)
                and not _is_table_line(stripped)
                and any(c.isalpha() for c in stripped)
            ):
                if buf and buf_tokens >= 80:
                    _emit_chunk(buf, p_num, p_hint, p_status, p_special)
                    buf = []
                    buf_tokens = 0
                if len(stripped.split()) <= 5 and stripped.isupper():
                    if chapter is None or buf_tokens == 0:
                        section_heading = stripped
                        if p_num <= 20 or len(stripped) <= 28:
                            chapter = chapter or stripped
                else:
                    section_heading = stripped
                active_table_hdr = None

            # Track stat-table column header for atomic row-group prepending
            if len(_TABLE_HDR_RE.findall(stripped)) >= 3:
                active_table_hdr = (ln_no, stripped)

            buf.append((ln_no, ln_txt))
            buf_tokens += _approx_tokens(stripped)

            if buf_tokens >= int(target_tokens * 1.25):
                _emit_chunk(buf, p_num, p_hint, p_status, p_special)
                if active_table_hdr is not None and _is_table_line(stripped):
                    buf = [active_table_hdr]
                    buf_tokens = _approx_tokens(active_table_hdr[1])
                else:
                    tail = []
                    t_tok = 0
                    for item in reversed(buf):
                        t_tok += _approx_tokens(item[1])
                        tail.append(item)
                        if t_tok >= overlap_tokens:
                            break
                    buf = list(reversed(tail))
                    buf_tokens = t_tok

        if buf:
            _emit_chunk(buf, p_num, p_hint, p_status, p_special)

    return source_sha, chunks
