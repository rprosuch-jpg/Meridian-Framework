"""Deterministic Layer 5 editorial pre-scan and zero-LLM-copy novel compilation."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .hashing import sha256_bytes, sha256_file

DEFAULT_CHUNK_MAX_BYTES = 40_000
DEFAULT_CHUNK_MAX_LINES = 750
SINGLE_BATCH_MAX_WORDS = 180_000
SINGLE_BATCH_MAX_BYTES = 1_100_000

_STOP_WORDS = frozenset(
    {
        "about", "above", "across", "after", "again", "against", "almost", "along",
        "already", "also", "although", "always", "among", "another", "around", "away",
        "back", "because", "been", "before", "behind", "being", "below", "beneath",
        "beside", "between", "beyond", "both", "came", "cannot", "come", "could",
        "didnt", "does", "doesnt", "doing", "done", "dont", "down", "during", "each",
        "either", "else", "enough", "even", "ever", "every", "everything", "first",
        "from", "front", "full", "gave", "give", "going", "gone", "good", "great",
        "hadnt", "half", "hand", "hands", "have", "havent", "having", "head", "here",
        "herself", "himself", "into", "isnt", "itself", "just", "keep", "kept", "knew",
        "know", "last", "later", "least", "left", "less", "like", "line", "little",
        "long", "look", "looked", "looking", "made", "make", "making", "many", "might",
        "more", "most", "much", "must", "myself", "near", "need", "never", "next",
        "nothing", "once", "only", "onto", "open", "other", "others", "ourselves",
        "over", "part", "past", "place", "point", "pull", "pulled", "push", "pushed",
        "quite", "rather", "really", "right", "room", "said", "same", "second", "seen",
        "several", "shall", "should", "side", "since", "small", "some", "someone",
        "something", "sometimes", "soon", "still", "such", "sure", "take", "taken",
        "taking", "tell", "than", "that", "thats", "their", "theirs", "them",
        "themselves", "then", "there", "theres", "these", "they", "theyd", "theyll",
        "theyre", "theyve", "thing", "things", "think", "this", "those", "though",
        "thought", "three", "through", "time", "told", "took", "toward", "towards",
        "turn", "turned", "under", "until", "upon", "used", "using", "very", "want",
        "wanted", "wasnt", "water", "well", "went", "were", "werent", "what", "whats",
        "when", "where", "whether", "which", "while", "whole", "whom", "whose", "will",
        "with", "within", "without", "wont", "word", "words", "work", "would",
        "wouldnt", "year", "years", "your", "yourself",
    }
)

_NON_NAME_CAPS = frozenset(
    {
        "After", "Again", "All", "Almost", "Already", "Also", "Always", "And", "Another",
        "Any", "Anyone", "Anything", "Around", "Back", "Because", "Before", "Behind",
        "Beneath", "Beside", "Between", "Beyond", "Both", "But", "Chapter", "Could",
        "Did", "Does", "Don", "Down", "During", "Each", "Either", "Enough", "Even",
        "Every", "Everyone", "Everything", "Few", "First", "For", "From", "Get", "Good",
        "Got", "Great", "Had", "Half", "Has", "Have", "Her", "Here", "Hers", "Him",
        "His", "How", "However", "Instead", "Into", "Its", "Just", "Keep", "Last",
        "Later", "Left", "Less", "Let", "Like", "Little", "Long", "Look", "Made",
        "Make", "Many", "Maybe", "Might", "More", "Most", "Much", "Must", "Never",
        "New", "Next", "Night", "None", "Nor", "Not", "Nothing", "Now", "Off", "Old",
        "Once", "One", "Only", "Onto", "Open", "Other", "Our", "Out", "Outside", "Over",
        "Part", "Past", "Perhaps", "Please", "Quite", "Rather", "Really", "Right",
        "Same", "Second", "See", "Several", "She", "Should", "Since", "Small", "Some",
        "Someone", "Something", "Sometimes", "Soon", "Still", "Stop", "Such", "Sure",
        "Take", "Tell", "Ten", "Than", "Thank", "Thanks", "That", "The", "Their",
        "Them", "Then", "There", "These", "They", "Thing", "Think", "This", "Those",
        "Though", "Three", "Through", "Time", "Today", "Tomorrow", "Tonight", "Too",
        "Toward", "Towards", "Two", "Under", "Until", "Upon", "Very", "Wait", "Want",
        "Was", "Watch", "Well", "Were", "What", "When", "Where", "Whether", "Which",
        "While", "Who", "Whole", "Why", "Will", "With", "Within", "Without", "Would",
        "Yeah", "Yes", "Yesterday", "Yet", "You", "Your",
    }
)

_HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")
_WORD_TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]")
_MID_SENTENCE_CAP_RE = re.compile(
    r"(?<=[a-z,;:\)\"'\u201d\u2019]\s)([A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,})?)"
)
_RESIDUAL_BANNER_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("working_draft_banner", re.compile(r"\bWORKING\s+DRAFT\b", re.IGNORECASE)),
    ("nonoperative_banner", re.compile(r"\bNONOPERATIVE\b", re.IGNORECASE)),
    ("status_metadata_line", re.compile(r"^\*\*Status:\*\*", re.IGNORECASE)),
    ("workspace_path_metadata", re.compile(r"^\*\*Workspace\s+path:\*\*", re.IGNORECASE)),
    ("checkpoint_marker", re.compile(r"_CHECKPOINT\.md\b")),
]


@dataclass
class SafeChunk:
    index: int
    start_line: int
    end_line: int
    byte_count: int
    line_count: int


@dataclass
class UnitScan:
    unit_id: str
    filename: str
    path: str
    sha256: str
    bytes: int
    lines: int
    words: int
    chunks: list[SafeChunk]
    oversized_lines: list[int]
    headings: list[dict[str, Any]]


def compute_safe_chunks(
    text: str,
    max_bytes: int = DEFAULT_CHUNK_MAX_BYTES,
    max_lines: int = DEFAULT_CHUNK_MAX_LINES,
) -> tuple[list[SafeChunk], list[int]]:
    """Partition text into contiguous 1-based line chunks <= max_bytes and <= max_lines."""
    raw_lines = text.splitlines(keepends=True)
    if not raw_lines:
        return [SafeChunk(index=1, start_line=1, end_line=1, byte_count=0, line_count=0)], []

    chunks: list[SafeChunk] = []
    oversized: list[int] = []
    cur_start = 1
    cur_bytes = 0
    cur_lines = 0

    for idx, line in enumerate(raw_lines, start=1):
        lb = len(line.encode("utf-8"))
        if lb > max_bytes:
            oversized.append(idx)
        if cur_lines > 0 and (cur_bytes + lb > max_bytes or cur_lines + 1 > max_lines):
            chunks.append(
                SafeChunk(
                    index=len(chunks) + 1,
                    start_line=cur_start,
                    end_line=idx - 1,
                    byte_count=cur_bytes,
                    line_count=cur_lines,
                )
            )
            cur_start = idx
            cur_bytes = lb
            cur_lines = 1
        else:
            cur_bytes += lb
            cur_lines += 1

    if cur_lines > 0:
        chunks.append(
            SafeChunk(
                index=len(chunks) + 1,
                start_line=cur_start,
                end_line=len(raw_lines),
                byte_count=cur_bytes,
                line_count=cur_lines,
            )
        )
    return chunks, oversized


def _normalize_word(tok: str) -> str:
    return tok.lower().replace("'", "").replace("-", "")


def scan_units(
    unit_paths: list[Path],
    *,
    chunk_max_bytes: int = DEFAULT_CHUNK_MAX_BYTES,
    chunk_max_lines: int = DEFAULT_CHUNK_MAX_LINES,
    top_n: int = 25,
) -> dict[str, Any]:
    """Run deterministic metrics, safe read_file chunking, and Layer 5 saturation/style sweeps."""
    units: list[UnitScan] = []
    word_counts: Counter[str] = Counter()
    word_unit_spread: dict[str, Counter[str]] = defaultdict(Counter)
    bigram_counts: Counter[str] = Counter()
    bigram_units: dict[str, set[str]] = defaultdict(set)
    trigram_counts: Counter[str] = Counter()
    trigram_units: dict[str, set[str]] = defaultdict(set)
    name_counts: Counter[str] = Counter()
    name_units: dict[str, Counter[str]] = defaultdict(Counter)
    surface_variants: dict[str, Counter[str]] = defaultdict(Counter)
    style_counters: dict[str, Counter[str]] = defaultdict(Counter)

    unit_texts_cache: list[tuple[str, str]] = []
    confirmed_names: set[str] = set()

    for idx, p in enumerate(unit_paths, start=1):
        uid = f"U{idx:02d}"
        raw_bytes = p.read_bytes()
        text = raw_bytes.decode("utf-8-sig")
        unit_texts_cache.append((uid, text))
        line_list = text.splitlines()
        words = text.split()
        chunks, oversized = compute_safe_chunks(
            text, max_bytes=chunk_max_bytes, max_lines=chunk_max_lines
        )

        headings: list[dict[str, Any]] = []
        for lno, line in enumerate(line_list, start=1):
            m = _HEADING_RE.match(line.strip())
            if m:
                headings.append({"line": lno, "level": len(m.group(1)), "text": m.group(2).strip()})

        units.append(
            UnitScan(
                unit_id=uid,
                filename=p.name,
                path=p.as_posix(),
                sha256=sha256_bytes(raw_bytes),
                bytes=len(raw_bytes),
                lines=len(line_list),
                words=len(words),
                chunks=chunks,
                oversized_lines=oversized,
                headings=headings,
            )
        )

        # Style punctuation parity per unit
        style_counters["straight_double_quotes"][uid] = text.count('"')
        style_counters["curly_double_quotes"][uid] = text.count("\u201c") + text.count("\u201d")
        style_counters["em_dashes"][uid] = text.count("\u2014")
        style_counters["double_hyphens"][uid] = text.count("--")

        # Token sweeps
        raw_tokens = _WORD_TOKEN_RE.findall(text)
        lower_tokens: list[str] = []
        for tok in raw_tokens:
            low = tok.lower()
            lower_tokens.append(low)
            norm = _normalize_word(tok)
            if len(norm) >= 4 and norm not in _STOP_WORDS:
                word_counts[low] += 1
                word_unit_spread[low][uid] += 1
            if "-" in low and len(norm) >= 5:
                surface_variants[norm][low] += 1
            elif len(low) >= 5 and low.isalpha():
                surface_variants[low][low] += 1

        # 2-grams and 3-grams
        for i in range(len(lower_tokens) - 1):
            a, b = lower_tokens[i], lower_tokens[i + 1]
            na, nb = _normalize_word(a), _normalize_word(b)
            if na in _STOP_WORDS and nb in _STOP_WORDS:
                continue
            if len(na) < 3 or len(nb) < 3:
                continue
            bg = f"{a} {b}"
            bigram_counts[bg] += 1
            bigram_units[bg].add(uid)
            # Also track spaced bigram variant against hyphenated/fused forms
            fused = na + nb
            if len(fused) >= 6:
                surface_variants[fused][bg] += 1

        for i in range(len(lower_tokens) - 2):
            a, b, c = lower_tokens[i], lower_tokens[i + 1], lower_tokens[i + 2]
            if all(_normalize_word(x) in _STOP_WORDS for x in (a, b, c)):
                continue
            tg = f"{a} {b} {c}"
            trigram_counts[tg] += 1
            trigram_units[tg].add(uid)

        # Discover mid-sentence capitalized proper-name candidates
        for m in _MID_SENTENCE_CAP_RE.finditer(text):
            cand = m.group(1).strip()
            parts = cand.split()
            if parts[0] in _NON_NAME_CAPS:
                continue
            confirmed_names.add(cand)

    # Count all word-boundary occurrences (including sentence-initial) for confirmed proper names
    for nm in confirmed_names:
        pat = re.compile(rf"\b{re.escape(nm)}\b")
        for uid, utext in unit_texts_cache:
            hits = len(pat.findall(utext))
            if hits:
                name_counts[nm] += hits
                name_units[nm][uid] += hits

    min_unit_spread = 2 if len(units) >= 2 else 1

    recurring_words = [
        {
            "token": tok,
            "total": cnt,
            "units": len(word_unit_spread[tok]),
            "per_unit": dict(sorted(word_unit_spread[tok].items())),
        }
        for tok, cnt in word_counts.most_common()
        if len(word_unit_spread[tok]) >= min_unit_spread
    ][:top_n]

    recurring_bigrams = [
        {"phrase": bg, "total": cnt, "units": len(bigram_units[bg])}
        for bg, cnt in bigram_counts.most_common()
        if len(bigram_units[bg]) >= min_unit_spread and cnt >= 4
    ][:top_n]

    recurring_trigrams = [
        {"phrase": tg, "total": cnt, "units": len(trigram_units[tg])}
        for tg, cnt in trigram_counts.most_common()
        if len(trigram_units[tg]) >= min_unit_spread and cnt >= 3
    ][:top_n]

    recurring_names = [
        {
            "name": nm,
            "total": cnt,
            "units": len(name_units[nm]),
            "per_unit": dict(sorted(name_units[nm].items())),
        }
        for nm, cnt in name_counts.most_common()
        if len(name_units[nm]) >= 2
    ][: top_n * 2]

    single_unit_names = [
        {
            "name": nm,
            "total": cnt,
            "unit": next(iter(name_units[nm].keys())),
        }
        for nm, cnt in name_counts.most_common()
        if len(name_units[nm]) == 1 and cnt >= 2
    ][: top_n * 2]

    orthographic_variants = []
    for root, forms in sorted(surface_variants.items()):
        # Keep only roots with genuine hyphenated vs unhyphenated/spaced conflicts
        if len(forms) >= 2 and any("-" in f for f in forms):
            orthographic_variants.append({"root": root, "variants": dict(forms.most_common())})
    orthographic_variants.sort(key=lambda x: sum(x["variants"].values()), reverse=True)
    orthographic_variants = orthographic_variants[:top_n]

    total_words = sum(u.words for u in units)
    total_lines = sum(u.lines for u in units)
    total_bytes = sum(u.bytes for u in units)
    total_chunks = sum(len(u.chunks) for u in units)
    ingest_mode = (
        "SINGLE_BATCH"
        if total_words <= SINGLE_BATCH_MAX_WORDS and total_bytes <= SINGLE_BATCH_MAX_BYTES
        else "ZONED_FALLBACK"
    )

    return {
        "ok": True,
        "summary": {
            "total_units": len(units),
            "total_words": total_words,
            "total_lines": total_lines,
            "total_bytes": total_bytes,
            "total_chunks": total_chunks,
            "chunk_max_bytes": chunk_max_bytes,
            "chunk_max_lines": chunk_max_lines,
            "stage2_ingest_mode": ingest_mode,
        },
        "units": [asdict(u) for u in units],
        "layer5": {
            "recurring_words": recurring_words,
            "recurring_bigrams": recurring_bigrams,
            "recurring_trigrams": recurring_trigrams,
            "recurring_names": recurring_names,
            "single_unit_names": single_unit_names,
            "orthographic_variants": orthographic_variants,
            "punctuation_parity": {k: dict(sorted(v.items())) for k, v in style_counters.items()},
        },
    }


def render_scan_markdown(scan: dict[str, Any]) -> str:
    """Render deterministic Stage 1 Layer 5 sweep & pre-computed chunk table as compact Markdown."""
    s = scan["summary"]
    lines: list[str] = [
        "# LAYER 5 DETERMINISTIC SWEEP & PRE-COMPUTED CHUNK TABLE",
        f"- **Units:** {s['total_units']} | **Words:** {s['total_words']:,} | **Lines:** {s['total_lines']:,} | **Bytes:** {s['total_bytes']:,}",
        f"- **Safe `read_file` Chunks (`<= {s['chunk_max_bytes']:,} B`, `<= {s['chunk_max_lines']} L`):** {s['total_chunks']} | **Stage 2 Ingest Mode:** `{s['stage2_ingest_mode']}`",
        "",
        "## 1. Per-Unit Metrics, SHA-256 & Safe `read_file` Chunk Coordinates",
        "| Unit | File | Words | Lines | Bytes | Safe Chunks (`Start-End`) | SHA-256 (12) |",
        "|---|---|---:|---:|---:|---|---|",
    ]
    for u in scan["units"]:
        chunk_str = ", ".join(f"L{c['start_line']}-L{c['end_line']}" for c in u["chunks"])
        lines.append(
            f"| {u['unit_id']} | `{u['filename']}` | {u['words']:,} | {u['lines']:,} | {u['bytes']:,} | {chunk_str} | `{u['sha256'][:12]}` |"
        )

    l5 = scan["layer5"]
    lines.extend(["", "## 2. Recurring Lexical Crutches (Cross-Unit)", "| Token | Total | Units | Distribution |", "|---|---:|---:|---|"])
    for item in l5["recurring_words"]:
        dist = ", ".join(f"{k}:{v}" for k, v in item["per_unit"].items())
        lines.append(f"| `{item['token']}` | {item['total']} | {item['units']} | {dist} |")

    lines.extend(["", "## 3. Recurring Multi-Word Phrases (2-gram / 3-gram)", "| Phrase | Total | Units |", "|---|---:|---:|"])
    for item in l5["recurring_bigrams"][:15] + l5["recurring_trigrams"][:15]:
        lines.append(f"| `{item['phrase']}` | {item['total']} | {item['units']} |")

    lines.extend(["", "## 4. Proper-Name Census", "### Recurring Across Units", "| Name | Total | Units |", "|---|---:|---:|"])
    for item in l5["recurring_names"]:
        lines.append(f"| {item['name']} | {item['total']} | {item['units']} |")

    lines.extend(["", "### Single-Unit Candidates (Cast-Debt Check)", "| Name | Mentions | Unit |", "|---|---:|---|"])
    for item in l5["single_unit_names"]:
        lines.append(f"| {item['name']} | {item['total']} | {item['unit']} |")

    lines.extend(["", "## 5. Orthographic & Hyphenation Variance"])
    if l5["orthographic_variants"]:
        lines.extend(["| Root | Observed Forms |", "|---|---|"])
        for item in l5["orthographic_variants"]:
            forms = ", ".join(f"`{k}` ({v})" for k, v in item["variants"].items())
            lines.append(f"| `{item['root']}` | {forms} |")
    else:
        lines.append("- None detected.")

    lines.extend(["", "## 6. Punctuation Parity (Per Unit)"])
    for metric, counts in l5["punctuation_parity"].items():
        summary_str = ", ".join(f"{k}:{v}" for k, v in counts.items() if v > 0) or "all 0"
        lines.append(f"- **{metric}:** {summary_str}")

    return "\n".join(lines) + "\n"


def compile_units(
    unit_paths: list[Path],
    out_path: Path,
    *,
    book_title: str | None = None,
    chapter_prefix: str = "## Chapter",
    allow_top_h1: bool = False,
    expected_hashes: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Deterministically compile ordered modular working units into one UTF-8 book .md file."""
    errors: list[str] = []
    unit_texts: list[tuple[str, Path, str, int]] = []

    if expected_hashes:
        for p in unit_paths:
            exp = expected_hashes.get(p.name) or expected_hashes.get(p.as_posix()) or expected_hashes.get(str(p))
            if exp:
                actual = sha256_file(p)
                if actual.lower() != exp.lower():
                    errors.append(f"SHA-256 mismatch for {p.name}: expected {exp[:12]}, got {actual[:12]}")

    chap_re = re.compile(
        rf"^{re.escape(chapter_prefix)}(?:\s+\d+)?(?:\s*[:\u2014\u2013-]\s*(.*))?$",
        re.IGNORECASE,
    )

    for idx, p in enumerate(unit_paths, start=1):
        uid = f"U{idx:02d}"
        text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        for lno, raw_line in enumerate(text.splitlines(), start=1):
            stripped = raw_line.strip()
            if not allow_top_h1 and stripped.startswith("# ") and not stripped.startswith("##"):
                errors.append(f"{uid} ({p.name}:{lno}): residual top-level '# ' standalone title header")
            for label, pat in _RESIDUAL_BANNER_PATTERNS:
                if pat.search(stripped):
                    errors.append(f"{uid} ({p.name}:{lno}): residual {label} detected")
        cleaned = text.strip("\n")
        unit_texts.append((uid, p, cleaned, len(cleaned.split())))

    if errors:
        return {"ok": False, "errors": errors, "out": out_path.as_posix()}

    compiled_sections: list[str] = []
    if book_title:
        compiled_sections.append(f"# {book_title.strip()}")

    chapter_num = 0
    chapters: list[dict[str, Any]] = []
    unit_boundaries: list[dict[str, Any]] = []

    running_line = 1
    if book_title:
        running_line += 2  # "# Title" + blank separator line

    for idx, (uid, p, cleaned, orig_words) in enumerate(unit_texts):
        out_lines: list[str] = []
        raw_lines = cleaned.split("\n")
        # Prevent double scene break '***' at unit join
        if idx > 0 and compiled_sections:
            prev_last = compiled_sections[-1].splitlines()[-1].strip() if compiled_sections[-1].splitlines() else ""
            if prev_last in {"***", "---"} and raw_lines and raw_lines[0].strip() in {"***", "---"}:
                raw_lines = raw_lines[1:]
                while raw_lines and not raw_lines[0].strip():
                    raw_lines = raw_lines[1:]

        start_line = running_line
        for line in raw_lines:
            m = chap_re.match(line.strip())
            if m:
                chapter_num += 1
                subtitle = (m.group(1) or "").strip()
                new_heading = (
                    f"{chapter_prefix} {chapter_num} — {subtitle}"
                    if subtitle
                    else f"{chapter_prefix} {chapter_num}"
                )
                chapters.append(
                    {
                        "chapter": chapter_num,
                        "line": running_line + len(out_lines),
                        "unit_id": uid,
                        "heading": new_heading,
                    }
                )
                out_lines.append(new_heading)
            else:
                out_lines.append(line)

        section_text = "\n".join(out_lines)
        end_line = start_line + len(out_lines) - 1
        unit_boundaries.append(
            {
                "unit_id": uid,
                "filename": p.name,
                "start_line": start_line,
                "end_line": end_line,
                "source_words": orig_words,
            }
        )
        compiled_sections.append(section_text)
        running_line = end_line + 2  # account for '\n\n' join

    final_text = "\n\n".join(compiled_sections) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(final_text, encoding="utf-8", newline="\n")

    final_bytes = out_path.read_bytes()
    source_word_sum = sum(u[3] for u in unit_texts)
    compiled_words = len(final_text.split())

    return {
        "ok": True,
        "out": out_path.as_posix(),
        "sha256": sha256_bytes(final_bytes),
        "bytes": len(final_bytes),
        "lines": len(final_text.splitlines()),
        "source_words_sum": source_word_sum,
        "compiled_words": compiled_words,
        "word_delta": compiled_words - source_word_sum,
        "chapter_count": chapter_num,
        "chapters": chapters,
        "unit_boundaries": unit_boundaries,
    }
