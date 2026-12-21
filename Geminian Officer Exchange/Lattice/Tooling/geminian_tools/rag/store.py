"""Single-file SQLite store (FTS5 BM25 + sqlite-vec dense) for SR5 Hybrid RAG."""

from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import sqlite3
import struct
from pathlib import Path
from typing import Any

import numpy as np
import sqlite_vec

from geminian_tools.paths import resolve_geminian_root, resolve_runtime_root

from .chunker import CHUNKER_VERSION, ChunkRecord, chunk_book_file, load_corpus_config
from .embed import DEFAULT_EMBED_MODEL, MODEL_DIMS, embed_texts


def _serialize_f32(vec: np.ndarray) -> bytes:
    return struct.pack(f"<{len(vec)}f", *vec.tolist())


def open_store(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)
    conn.execute("PRAGMA journal_mode=DELETE;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def init_schema(conn: sqlite3.Connection, embed_dim: int) -> None:
    conn.executescript(
        f"""
        CREATE TABLE IF NOT EXISTS chunks (
            rowid_id INTEGER PRIMARY KEY AUTOINCREMENT,
            chunk_id TEXT UNIQUE NOT NULL,
            book_id TEXT NOT NULL,
            source_file TEXT NOT NULL,
            book_title TEXT NOT NULL,
            edition TEXT NOT NULL,
            domain_tags TEXT NOT NULL,
            chapter TEXT,
            section_heading TEXT,
            pdf_page INTEGER NOT NULL,
            printed_page_hint TEXT,
            printed_page_status TEXT NOT NULL,
            start_line INTEGER NOT NULL,
            end_line INTEGER NOT NULL,
            content_type TEXT NOT NULL,
            spoiler_gm INTEGER NOT NULL,
            conditional_canon INTEGER NOT NULL,
            token_count INTEGER NOT NULL,
            source_sha256 TEXT NOT NULL,
            text TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_chunks_book ON chunks(book_id);
        CREATE INDEX IF NOT EXISTS idx_chunks_ctype ON chunks(content_type);
        CREATE INDEX IF NOT EXISTS idx_chunks_spoiler ON chunks(spoiler_gm);

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            chunk_id UNINDEXED,
            book_title,
            chapter,
            section_heading,
            text,
            tokenize="unicode61 tokenchars '-'"
        );

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_vec USING vec0(
            embedding float[{embed_dim}]
        );
        """
    )


def _delete_book(conn: sqlite3.Connection, book_id: str) -> None:
    rows = conn.execute("SELECT rowid_id, chunk_id FROM chunks WHERE book_id = ?", (book_id,)).fetchall()
    if not rows:
        return
    rids = [r["rowid_id"] for r in rows]
    placeholders = ",".join("?" for _ in rids)
    conn.execute(f"DELETE FROM chunks_fts WHERE rowid IN ({placeholders})", rids)
    conn.execute(f"DELETE FROM chunks_vec WHERE rowid IN ({placeholders})", rids)
    conn.execute("DELETE FROM chunks WHERE book_id = ?", (book_id,))


def _insert_chunks(conn: sqlite3.Connection, chunks: list[ChunkRecord], vecs: np.ndarray) -> None:
    for rec, vec in zip(chunks, vecs):
        cur = conn.execute(
            """
            INSERT INTO chunks (
                chunk_id, book_id, source_file, book_title, edition, domain_tags,
                chapter, section_heading, pdf_page, printed_page_hint, printed_page_status,
                start_line, end_line, content_type, spoiler_gm, conditional_canon,
                token_count, source_sha256, text
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                rec.chunk_id,
                rec.book_id,
                rec.source_file,
                rec.book_title,
                rec.edition,
                json.dumps(rec.domain_tags),
                rec.chapter,
                rec.section_heading,
                rec.pdf_page,
                rec.printed_page_hint,
                rec.printed_page_status,
                rec.start_line,
                rec.end_line,
                rec.content_type,
                1 if rec.spoiler_gm else 0,
                1 if rec.conditional_canon else 0,
                rec.token_count,
                rec.source_sha256,
                rec.text,
            ),
        )
        rid = cur.lastrowid
        conn.execute(
            "INSERT INTO chunks_fts(rowid, chunk_id, book_title, chapter, section_heading, text) VALUES (?, ?, ?, ?, ?, ?)",
            (rid, rec.chunk_id, rec.book_title, rec.chapter or "", rec.section_heading or "", rec.text),
        )
        conn.execute(
            "INSERT INTO chunks_vec(rowid, embedding) VALUES (?, ?)",
            (rid, _serialize_f32(vec)),
        )


def index_books(
    *,
    book_ids: list[str] | None = None,
    rebuild: bool = False,
    model_name: str = DEFAULT_EMBED_MODEL,
    db_path: Path | None = None,
    manifest_path: Path | None = None,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    root = repo_root or resolve_geminian_root()
    runtime = resolve_runtime_root(root)
    idx_dir = runtime / "sr5_index"
    idx_dir.mkdir(parents=True, exist_ok=True)
    target_db = db_path or (idx_dir / "sr5.sqlite")
    target_manifest = manifest_path or (idx_dir / "manifest.json")

    cfg = load_corpus_config()
    all_books = {b["book_id"]: b for b in cfg["books"]}
    selected_ids = book_ids if book_ids else list(all_books.keys())
    unknown = [b for b in selected_ids if b not in all_books]
    if unknown:
        raise ValueError(f"Unknown book_id(s): {unknown}")

    embed_dim = MODEL_DIMS.get(model_name, 384)
    books_dir = root / "Shadowrun Books"

    # Atomic write-and-swap via temp DB to avoid Drive sync lock contention
    tmp_db = target_db.with_suffix(".sqlite.tmp")
    if tmp_db.exists():
        tmp_db.unlink()
    if not rebuild and target_db.is_file():
        shutil.copy2(target_db, tmp_db)

    manifest: dict[str, Any] = {}
    if not rebuild and target_manifest.is_file():
        manifest = json.loads(target_manifest.read_text(encoding="utf-8"))
    books_meta: dict[str, Any] = manifest.get("books", {}) if not rebuild else {}

    t0 = dt.datetime.now(dt.timezone.utc)
    conn = open_store(tmp_db)
    try:
        init_schema(conn, embed_dim)
        total_chunks_added = 0
        for bid in selected_ids:
            bcfg = all_books[bid]
            txt_path = books_dir / bcfg["source_file"]
            if not txt_path.is_file():
                raise FileNotFoundError(f"Missing SR5 extract: {txt_path}")
            source_sha, chunks = chunk_book_file(
                txt_path,
                bcfg,
                default_strip_patterns=cfg.get("default_strip_patterns", []),
                default_header_patterns=cfg.get("default_running_header_patterns", []),
            )
            vecs = embed_texts(
                [c.embed_text for c in chunks],
                model_name=model_name,
                cache_dir=runtime / "models",
            )
            with conn:
                _delete_book(conn, bid)
                _insert_chunks(conn, chunks, vecs)
            total_chunks_added += len(chunks)
            books_meta[bid] = {
                "source_file": bcfg["source_file"],
                "book_title": bcfg["book_title"],
                "source_sha256": source_sha,
                "chunk_count": len(chunks),
            }
        total_rows = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    finally:
        conn.close()

    os.replace(tmp_db, target_db)
    elapsed_s = round((dt.datetime.now(dt.timezone.utc) - t0).total_seconds(), 2)

    new_manifest = {
        "index_version": "1.0",
        "chunker_version": CHUNKER_VERSION,
        "embed_model": model_name,
        "embed_dim": embed_dim,
        "built_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "elapsed_seconds": elapsed_s,
        "total_chunks": total_rows,
        "books": books_meta,
    }
    target_manifest.write_text(json.dumps(new_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return new_manifest
