"""Unit tests for meridian-ctl editorial scan and compile commands."""

from __future__ import annotations

import json
from pathlib import Path

from meridian_tools.ctl.cli import main as ctl_main
from meridian_tools.ctl.editorial import compute_safe_chunks


def test_compute_safe_chunks_respects_byte_and_line_caps():
    # 100 lines of ~100 bytes each = ~10,000 bytes
    text = "\n".join(f"Line {i:03d}: " + ("x" * 90) for i in range(1, 101)) + "\n"
    chunks, oversized = compute_safe_chunks(text, max_bytes=2500, max_lines=30)
    assert not oversized
    assert len(chunks) >= 4
    assert chunks[0].start_line == 1
    assert chunks[-1].end_line == 100
    for prev, cur in zip(chunks, chunks[1:]):
        assert cur.start_line == prev.end_line + 1
    for c in chunks:
        assert c.byte_count <= 2500
        assert c.line_count <= 30


def test_editorial_scan_detects_chunks_saturation_names_and_variants(tmp_path: Path, capsys):
    u1 = tmp_path / "U01.md"
    u2 = tmp_path / "U02.md"
    sweep = tmp_path / "LAYER5_SWEEP.md"

    u1.write_text(
        "## Chapter 1 — Rain\n\n"
        "Rain hammered the neon glass while Kestrel checked her comm-link twice. "
        "Kestrel watched the chrome alley and checked her commlink again. "
        "Near the dock, Barnaby waited beside the crate. Barnaby nodded once.\n\n"
        "Static crackled through the cold air. Static crackled through the cold air.\n",
        encoding="utf-8",
    )
    u2.write_text(
        "## Chapter 1 — Smoke\n\n"
        "Smoke curled above the neon glass while Kestrel tapped her commlink. "
        "Static crackled through the cold air as the rain hammered harder. "
        "Static crackled through the cold air.\n",
        encoding="utf-8",
    )

    rc = ctl_main(
        [
            "editorial",
            "scan",
            str(u1),
            str(u2),
            "--chunk-max-bytes",
            "200",
            "--out-sweep",
            str(sweep),
        ]
    )
    assert rc == 0
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is True
    assert out["summary"]["total_units"] == 2
    assert out["summary"]["stage2_ingest_mode"] == "SINGLE_BATCH"
    assert sweep.is_file()
    assert "LAYER 5 DETERMINISTIC SWEEP" in sweep.read_text(encoding="utf-8")

    # Recurring proper name vs single-unit name
    rec_names = {r["name"] for r in out["layer5"]["recurring_names"]}
    single_names = {r["name"] for r in out["layer5"]["single_unit_names"]}
    assert "Kestrel" in rec_names
    assert "Barnaby" in single_names

    # Hyphenation variant detection (comm-link vs commlink)
    roots = {v["root"]: v["variants"] for v in out["layer5"]["orthographic_variants"]}
    assert "commlink" in roots
    assert "comm-link" in roots["commlink"] and "commlink" in roots["commlink"]


def test_editorial_compile_renumbers_chapters_and_blocks_residual_headers(tmp_path: Path, capsys):
    u1 = tmp_path / "U01.md"
    u2 = tmp_path / "U02.md"
    out_book = tmp_path / "BOOK_COMPILED.md"

    # Residual H1 must fail cleanly
    u1.write_text("# Standalone Title\n\n## Chapter 1 — First\n\nAlpha prose.\n", encoding="utf-8")
    u2.write_text("## Chapter 1 — Second\n\nBeta prose.\n", encoding="utf-8")
    rc_bad = ctl_main(["editorial", "compile", str(u1), str(u2), "--out", str(out_book)])
    assert rc_bad == 1
    bad_out = json.loads(capsys.readouterr().out)
    assert bad_out["ok"] is False
    assert any("standalone title header" in e for e in bad_out["errors"])
    assert not out_book.exists()

    # Clean units compile with sequential chapter numbering and deduped scene break
    u1.write_text("## Chapter 1 — First\n\nAlpha prose line.\n\n***\n", encoding="utf-8")
    u2.write_text("***\n\n## Chapter 1 — Second\n\nBeta prose line.\n", encoding="utf-8")

    rc_ok = ctl_main(
        [
            "editorial",
            "compile",
            str(u1),
            str(u2),
            "--out",
            str(out_book),
            "--book-title",
            "Compiled Thriller",
        ]
    )
    assert rc_ok == 0
    ok_out = json.loads(capsys.readouterr().out)
    assert ok_out["ok"] is True
    assert ok_out["chapter_count"] == 2
    compiled_text = out_book.read_text(encoding="utf-8")
    assert "# Compiled Thriller" in compiled_text
    assert "## Chapter 1 — First" in compiled_text
    assert "## Chapter 2 — Second" in compiled_text
    assert "***\n\n***" not in compiled_text
    assert len(ok_out["unit_boundaries"]) == 2
