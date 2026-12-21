"""Benchmark runner for SR5 Hybrid RAG (lexical vs semantic vs hybrid; Recall@5, MRR@5, latency)."""

from __future__ import annotations

import json
import random
import time
from pathlib import Path
from typing import Any

from geminian_tools.paths import resolve_geminian_root, resolve_tooling_root

from .search import search_sr5


def _overlaps(s1: int, e1: int, s2: int, e2: int) -> bool:
    return not (e1 < s2 or e2 < s1)


def run_benchmark(
    *,
    bench_path: Path | None = None,
    db_path: Path | None = None,
    manifest_path: Path | None = None,
    books_filter: set[str] | None = None,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    root = repo_root or resolve_geminian_root()
    bpath = bench_path or (resolve_tooling_root(root) / "evals" / "bench" / "sr5_queries.json")
    data = json.loads(bpath.read_text(encoding="utf-8"))
    queries = data["queries"]
    if books_filter:
        queries = [
            q
            for q in queries
            if all(g["source_file"] in books_filter for g in q["gold"])
        ]

    modes = ("lexical", "semantic", "hybrid")
    report: dict[str, Any] = {"query_count": len(queries), "modes": {}, "per_query": {}}
    all_hybrid_hits: list[dict[str, Any]] = []

    for mode in modes:
        exact_recalls: list[int] = []
        conc_recalls: list[int] = []
        mrrs: list[float] = []
        latencies_ms: list[float] = []

        for q in queries:
            t0 = time.perf_counter()
            res = search_sr5(
                q["query"],
                mode=mode,
                include_spoilers=bool(q.get("include_spoilers", False)),
                top_k=5,
                db_path=db_path,
                manifest_path=manifest_path,
                repo_root=root,
            )
            latencies_ms.append((time.perf_counter() - t0) * 1000.0)

            hit_rank: int | None = None
            for rank, h in enumerate(res.hits, start=1):
                if mode == "hybrid":
                    all_hybrid_hits.append(h.model_dump())
                for g in q["gold"]:
                    if h.source_file == g["source_file"] and _overlaps(
                        h.start_line, h.end_line, g["start_line"], g["end_line"]
                    ):
                        hit_rank = rank
                        break
                if hit_rank is not None:
                    break

            report["per_query"].setdefault(q["id"], {})[mode] = hit_rank
            got = 1 if hit_rank is not None else 0
            mrrs.append(1.0 / hit_rank if hit_rank is not None else 0.0)
            if q["kind"] == "exact":
                exact_recalls.append(got)
            else:
                conc_recalls.append(got)

        report["modes"][mode] = {
            "exact_count": len(exact_recalls),
            "exact_recall_at_5": round(100.0 * sum(exact_recalls) / max(1, len(exact_recalls)), 1),
            "conceptual_count": len(conc_recalls),
            "conceptual_recall_at_5": round(100.0 * sum(conc_recalls) / max(1, len(conc_recalls)), 1),
            "overall_recall_at_5": round(
                100.0 * (sum(exact_recalls) + sum(conc_recalls)) / max(1, len(queries)), 1
            ),
            "mrr_at_5": round(sum(mrrs) / max(1, len(mrrs)), 4),
            "avg_latency_ms": round(sum(latencies_ms) / max(1, len(latencies_ms)), 1),
        }

    # Spot-check 20 random hybrid hits for exact line-anchor accuracy
    books_dir = root / "Shadowrun Books"
    rng = random.Random(42)
    sample = rng.sample(all_hybrid_hits, min(20, len(all_hybrid_hits)))
    file_cache: dict[str, list[str]] = {}
    anchor_ok = 0
    for h in sample:
        sf = h["source_file"]
        if sf not in file_cache:
            file_cache[sf] = [
                ln.rstrip("\r")
                for ln in (books_dir / sf).read_text(encoding="utf-8", errors="replace").split("\n")
            ]
        lines = file_cache[sf]
        # Strip form-feed markers when comparing excerpt text against raw source lines
        slice_txt = " ".join(" ".join(lines[h["start_line"] - 1 : h["end_line"]]).replace("\f", " ").split())
        probe = h["excerpt"][:50]
        if probe and probe in slice_txt:
            anchor_ok += 1

    report["anchor_spot_check"] = {
        "checked": len(sample),
        "accurate": anchor_ok,
        "accuracy_pct": round(100.0 * anchor_ok / max(1, len(sample)), 1),
    }
    return report
