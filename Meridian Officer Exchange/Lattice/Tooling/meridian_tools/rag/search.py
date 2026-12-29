"""Hybrid BM25 + dense vector + RRF retrieval CLI engine."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from meridian_tools.models import SR5Hit, SR5RetrievalResult
from meridian_tools.paths import resolve_meridian_root, resolve_runtime_root

from .embed import DEFAULT_EMBED_MODEL, embed_texts
from .store import _serialize_f32, open_store

_FTS_TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-']*")
_EXCLUDED_DEFAULT_TYPES = ("toc", "index", "glossary")
_STOPWORDS = frozenset(
    {
        "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
        "have", "how", "in", "is", "it", "of", "on", "or", "that", "the",
        "their", "to", "what", "when", "where", "which", "while", "who",
        "why", "with", "your",
    }
)


def _build_fts_queries(query: str) -> list[str]:
    raw_tokens = _FTS_TOKEN_RE.findall(query)
    tokens = [t for t in raw_tokens if t.lower() not in _STOPWORDS] or raw_tokens
    if not tokens:
        return ['""']
    quoted = [f'"{t}"' for t in tokens[:16]]
    if len(quoted) == 1:
        return [quoted[0]]
    # Prefer AND (all content terms present) first, then fall back to OR
    return [" AND ".join(quoted), " OR ".join(quoted)]


def _passes_filters(
    row: Any,
    *,
    book: str | None,
    domain: str | None,
    content_type: str | None,
    include_spoilers: bool,
) -> bool:
    if not include_spoilers and row["spoiler_gm"]:
        return False
    if book and row["book_id"] != book:
        return False
    if content_type:
        if row["content_type"] != content_type:
            return False
    else:
        if row["content_type"] in _EXCLUDED_DEFAULT_TYPES:
            return False
    if domain:
        tags = json.loads(row["domain_tags"])
        if domain.lower() not in [t.lower() for t in tags]:
            return False
    return True


def search_sr5(
    query: str,
    *,
    mode: str = "hybrid",
    book: str | None = None,
    domain: str | None = None,
    content_type: str | None = None,
    include_spoilers: bool = False,
    top_k: int = 8,
    expand: int = 0,
    db_path: Path | None = None,
    manifest_path: Path | None = None,
    repo_root: Path | None = None,
) -> SR5RetrievalResult:
    root = repo_root or resolve_meridian_root()
    runtime = resolve_runtime_root(root)
    idx_dir = runtime / "sr5_index"
    target_db = db_path or (idx_dir / "sr5.sqlite")
    target_manifest = manifest_path or (idx_dir / "manifest.json")

    if not target_db.is_file():
        raise FileNotFoundError(f"SR5 index not found: {target_db}. Run 'sr5-search index' first.")

    manifest = (
        json.loads(target_manifest.read_text(encoding="utf-8"))
        if target_manifest.is_file()
        else {"index_version": "1.0", "embed_model": DEFAULT_EMBED_MODEL}
    )
    embed_model = manifest.get("embed_model", DEFAULT_EMBED_MODEL)

    conn = open_store(target_db)
    try:
        lex_ranks: dict[int, int] = {}
        sem_ranks: dict[int, int] = {}
        rows_by_id: dict[int, Any] = {}

        if mode in ("hybrid", "lexical"):
            sql = """
                SELECT c.*, bm25(chunks_fts) AS lex_score
                FROM chunks_fts f
                JOIN chunks c ON c.rowid_id = f.rowid
                WHERE chunks_fts MATCH ?
                ORDER BY lex_score ASC
                LIMIT 150
            """
            rank = 0
            for fts_q in _build_fts_queries(query):
                for row in conn.execute(sql, (fts_q,)).fetchall():
                    rid = row["rowid_id"]
                    if rid in lex_ranks:
                        continue
                    if not _passes_filters(
                        row,
                        book=book,
                        domain=domain,
                        content_type=content_type,
                        include_spoilers=include_spoilers,
                    ):
                        continue
                    rank += 1
                    lex_ranks[rid] = rank
                    rows_by_id[rid] = row
                    if rank >= 50:
                        break
                if rank >= 20:
                    break

        if mode in ("hybrid", "semantic"):
            q_vec = embed_texts([query], model_name=embed_model, cache_dir=runtime / "models")[0]
            q_blob = _serialize_f32(q_vec)
            sql_vec = """
                SELECT v.rowid AS rid, v.distance
                FROM chunks_vec v
                WHERE v.embedding MATCH ? AND k = 150
                ORDER BY v.distance ASC
            """
            vec_hits = conn.execute(sql_vec, (q_blob,)).fetchall()
            rids = [h["rid"] for h in vec_hits]
            if rids:
                placeholders = ",".join("?" for _ in rids)
                fetched = {
                    r["rowid_id"]: r
                    for r in conn.execute(
                        f"SELECT * FROM chunks WHERE rowid_id IN ({placeholders})", rids
                    ).fetchall()
                }
                rank = 0
                for h in vec_hits:
                    row = fetched.get(h["rid"])
                    if row is None:
                        continue
                    if not _passes_filters(
                        row,
                        book=book,
                        domain=domain,
                        content_type=content_type,
                        include_spoilers=include_spoilers,
                    ):
                        continue
                    rank += 1
                    sem_ranks[row["rowid_id"]] = rank
                    rows_by_id[row["rowid_id"]] = row
                    if rank >= 50:
                        break
    finally:
        conn.close()

    # RRF fusion (k = 10 prevents rank-40 dual-list noise from outranking #1 single-leg hits)
    rrf_k = 10.0
    scored: list[tuple[float, int]] = []
    for rid in rows_by_id:
        score = 0.0
        if rid in lex_ranks:
            score += 1.0 / (rrf_k + lex_ranks[rid])
        if rid in sem_ranks:
            score += 1.0 / (rrf_k + sem_ranks[rid])
        scored.append((score, rid))
    scored.sort(key=lambda x: (-x[0], x[1]))

    hits: list[SR5Hit] = []
    books_dir = root / "Shadowrun Books"
    for score, rid in scored[:top_k]:
        row = rows_by_id[rid]
        excerpt_text = row["text"]
        s_line = int(row["start_line"])
        e_line = int(row["end_line"])
        if expand > 0:
            src_p = books_dir / row["source_file"]
            if src_p.is_file():
                all_lines = [
                    ln.rstrip("\r")
                    for ln in src_p.read_text(encoding="utf-8", errors="replace").split("\n")
                ]
                ns = max(1, s_line - expand)
                ne = min(len(all_lines), e_line + expand)
                excerpt_text = "\n".join(all_lines[ns - 1 : ne])
                s_line, e_line = ns, ne

        excerpt = " ".join(excerpt_text.split())[:395]
        hits.append(
            SR5Hit(
                chunk_id=row["chunk_id"],
                source_file=row["source_file"],
                book_title=row["book_title"],
                chapter=row["chapter"],
                section_heading=row["section_heading"],
                pdf_page=int(row["pdf_page"]),
                printed_page_hint=row["printed_page_hint"],
                start_line=s_line,
                end_line=e_line,
                score_rrf=round(score, 6),
                content_type=row["content_type"],
                spoiler_gm=bool(row["spoiler_gm"]),
                conditional_canon=bool(row["conditional_canon"]),
                evidence_label="UNVERIFIED_LOCATOR",
                excerpt=excerpt,
            )
        )

    return SR5RetrievalResult(
        query=query,
        mode=mode,  # type: ignore[arg-type]
        filters_applied={
            "book": book,
            "domain": domain,
            "content_type": content_type,
            "include_spoilers": include_spoilers,
        },
        index_version=str(manifest.get("index_version", "1.0")),
        embed_model=embed_model,
        hits=hits,
    )
