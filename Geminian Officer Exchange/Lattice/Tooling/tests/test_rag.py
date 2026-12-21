"""Unit tests for SR5 Hybrid RAG chunker (synthetic text only; zero copyrighted excerpts)."""

from __future__ import annotations

from pathlib import Path

from geminian_tools.rag.chunker import chunk_book_file


def test_chunker_strips_watermarks_and_tracks_pdf_pages_and_lines(tmp_path: Path):
    txt = tmp_path / "synth_book.txt"
    txt.write_text(
        "\n".join(
            [
                "42",
                ">> SYNTHETIC BOOK <<",
                "InMediaRes Productions LLC (Order #12345678)",
                "MAGIC RULES",
                "Synthetic paragraph about spellcasting limits and reagents.",
                "\f43",
                ">> SYNTHETIC BOOK <<",
                "InMediaRes Productions LLC (Order #12345678)",
                "GEAR TABLE",
                "NAME ACC DV AP MODE RC AVAIL COST",
                "Pistol-A 5 8P -1 SA 0 6R 700",
                "Pistol-B 6 9P -2 SA 1 8R 950",
            ]
        ),
        encoding="utf-8",
    )
    book_cfg = {
        "book_id": "synth",
        "source_file": "synth_book.txt",
        "book_title": "Synthetic Book",
        "domain_tags": ["magic", "gear"],
        "spoiler_gm": False,
        "conditional_canon": False,
        "strip_patterns": [],
        "running_header_patterns": [],
    }
    sha, chunks = chunk_book_file(
        txt,
        book_cfg,
        default_strip_patterns=[r"^InMediaRes Productions LLC \(Order #\d+\)$"],
        default_header_patterns=[r"^>>\s*[A-Z0-9 &:'\.\-]{3,50}\s*<<$"],
    )
    assert len(sha) == 64
    assert len(chunks) == 2

    # Page 1
    c1 = chunks[0]
    assert c1.pdf_page == 1
    assert c1.printed_page_hint == "42"
    assert "Order #12345678" not in c1.text
    assert ">> SYNTHETIC BOOK <<" not in c1.text
    assert c1.start_line == 4
    assert c1.end_line == 5

    # Page 2
    c2 = chunks[1]
    assert c2.pdf_page == 2
    assert c2.printed_page_hint == "43"
    assert c2.content_type == "gear_table"
    assert "NAME ACC DV AP" in c2.text
