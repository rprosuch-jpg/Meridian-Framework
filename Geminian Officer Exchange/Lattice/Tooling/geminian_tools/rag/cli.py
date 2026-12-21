"""sr5-search CLI entrypoint: index, query, bench."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .bench import run_benchmark
from .embed import DEFAULT_EMBED_MODEL
from .search import search_sr5
from .store import index_books


def _cmd_index(args: argparse.Namespace) -> int:
    book_ids = args.book if args.book else None
    db_p = Path(args.db).resolve() if args.db else None
    mf_p = Path(args.manifest).resolve() if args.manifest else None
    res = index_books(
        book_ids=book_ids,
        rebuild=args.rebuild,
        model_name=args.model,
        db_path=db_p,
        manifest_path=mf_p,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def _cmd_query(args: argparse.Namespace) -> int:
    db_p = Path(args.db).resolve() if args.db else None
    mf_p = Path(args.manifest).resolve() if args.manifest else None
    res = search_sr5(
        args.query,
        mode=args.mode,
        book=args.book,
        domain=args.domain,
        content_type=args.content_type,
        include_spoilers=args.include_spoilers,
        top_k=args.top_k,
        expand=args.expand,
        db_path=db_p,
        manifest_path=mf_p,
    )
    print(json.dumps(res.model_dump(by_alias=True), indent=2, ensure_ascii=False))
    return 0


def _cmd_bench(args: argparse.Namespace) -> int:
    db_p = Path(args.db).resolve() if args.db else None
    mf_p = Path(args.manifest).resolve() if args.manifest else None
    bf = set(args.source_file) if args.source_file else None
    res = run_benchmark(db_path=db_p, manifest_path=mf_p, books_filter=bf)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="sr5-search", description="SR5 Hybrid RAG local CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index", help="Build or incrementally update the SR5 index")
    p_idx.add_argument("--book", action="append", default=None)
    p_idx.add_argument("--rebuild", action="store_true")
    p_idx.add_argument("--model", default=DEFAULT_EMBED_MODEL)
    p_idx.add_argument("--db", default=None)
    p_idx.add_argument("--manifest", default=None)
    p_idx.set_defaults(func=_cmd_index)

    p_q = sub.add_parser("query", help="Run hybrid/lexical/semantic query against SR5 index")
    p_q.add_argument("query")
    p_q.add_argument("--book", default=None)
    p_q.add_argument("--domain", default=None)
    p_q.add_argument("--content-type", default=None)
    p_q.add_argument("--include-spoilers", action="store_true")
    p_q.add_argument("--mode", choices=["hybrid", "lexical", "semantic"], default="hybrid")
    p_q.add_argument("--top-k", type=int, default=8)
    p_q.add_argument("--expand", type=int, default=0)
    p_q.add_argument("--json", action="store_true", dest="as_json")
    p_q.add_argument("--db", default=None)
    p_q.add_argument("--manifest", default=None)
    p_q.set_defaults(func=_cmd_query)

    p_b = sub.add_parser("bench", help="Run Recall@5 / MRR@5 benchmark")
    p_b.add_argument("--db", default=None)
    p_b.add_argument("--manifest", default=None)
    p_b.add_argument("--source-file", action="append", default=None)
    p_b.set_defaults(func=_cmd_bench)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
