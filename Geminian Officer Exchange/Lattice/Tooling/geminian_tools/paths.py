"""Workspace and runtime path resolution for Geminian tooling."""

from __future__ import annotations

import os
from pathlib import Path


def resolve_geminian_root(start: Path | None = None) -> Path:
    """Resolve GEMINIAN_ROOT from env or by walking up to GEMINI.md."""
    env_root = os.environ.get("GEMINIAN_ROOT")
    if env_root:
        p = Path(env_root).resolve()
        if (p / "GEMINI.md").is_file():
            return p
        raise FileNotFoundError(f"GEMINIAN_ROOT does not contain GEMINI.md: {p}")

    cur = (start or Path(__file__)).resolve()
    if cur.is_file():
        cur = cur.parent
    for candidate in (cur, *cur.parents):
        if (candidate / "GEMINI.md").is_file():
            return candidate
    raise FileNotFoundError(
        "Could not locate GEMINIAN_ROOT (no parent directory contains GEMINI.md)."
    )


def resolve_runtime_root(repo_root: Path | None = None) -> Path:
    """Resolve GEMINIAN_RUNTIME from env or default to <GEMINIAN_ROOT>/.geminian_runtime."""
    env_runtime = os.environ.get("GEMINIAN_RUNTIME")
    if env_runtime:
        return Path(env_runtime).resolve()
    root = repo_root or resolve_geminian_root()
    return (root / ".geminian_runtime").resolve()


def resolve_tooling_root(repo_root: Path | None = None) -> Path:
    """Return the Lattice/Tooling source directory."""
    root = repo_root or resolve_geminian_root()
    return root / "Geminian Officer Exchange" / "Lattice" / "Tooling"


def to_rel_path(path: Path, repo_root: Path) -> str:
    """Convert an absolute path inside repo_root to a forward-slash RelPath."""
    rel = path.resolve().relative_to(repo_root.resolve())
    return rel.as_posix()
