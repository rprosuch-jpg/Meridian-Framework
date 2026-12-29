"""Offline ONNX embedding wrapper via fastembed (local models only; zero API egress)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable

import numpy as np

from meridian_tools.paths import resolve_runtime_root

DEFAULT_EMBED_MODEL = "BAAI/bge-small-en-v1.5"
MODEL_DIMS: dict[str, int] = {
    "BAAI/bge-small-en-v1.5": 384,
    "BAAI/bge-base-en-v1.5": 768,
}

_MODEL_CACHE: dict[tuple[str, str], object] = {}


def get_embedder(model_name: str = DEFAULT_EMBED_MODEL, cache_dir: Path | None = None):
    os.environ["HF_HUB_OFFLINE"] = "1"
    cdir = str((cache_dir or (resolve_runtime_root() / "models")).resolve())
    key = (model_name, cdir)
    if key not in _MODEL_CACHE:
        from fastembed import TextEmbedding

        _MODEL_CACHE[key] = TextEmbedding(
            model_name=model_name,
            cache_dir=cdir,
            local_files_only=True,
        )
    return _MODEL_CACHE[key]


def embed_texts(
    texts: Iterable[str],
    *,
    model_name: str = DEFAULT_EMBED_MODEL,
    cache_dir: Path | None = None,
    batch_size: int = 64,
) -> np.ndarray:
    embedder = get_embedder(model_name=model_name, cache_dir=cache_dir)
    vecs = list(embedder.embed(list(texts), batch_size=batch_size))
    arr = np.asarray(vecs, dtype=np.float32)
    # Normalize L2 for cosine similarity
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms = np.where(norms == 0, 1.0, norms)
    return arr / norms
