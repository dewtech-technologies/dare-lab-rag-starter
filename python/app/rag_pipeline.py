"""The RAG pipeline you are going to implement.

A minimal in-memory Retrieval-Augmented Generation retriever::

    docs  --chunk--> chunks --embed--> vectors --store--> in-memory index
    query --embed--> vector  --cosine--> rank   --filter--> top-k

The embedder is INJECTED. In the tests it's a ``FakeEmbedder``
(deterministic, offline). Anything answering ``embed(text) -> list[float]``
would work.

Each stored entry is a dict of the shape::

    {"vector": list[float], "text": str, "payload": {"id": str, "premium": bool}}

Implement the three TODO methods until ``pytest`` is green.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.cosine import similarity
from app.fake_embedder import FakeEmbedder


@dataclass
class Result:
    """A single search hit returned by ``search``."""

    id: str
    text: str
    score: float
    premium: bool


class RagPipeline:
    def __init__(self, embedder: object | None = None) -> None:
        self.embedder = embedder if embedder is not None else FakeEmbedder()
        # each element: {"vector": ..., "text": ..., "payload": {"id":, "premium":}}
        self.store: list[dict] = []

    # (1) CHUNKING WITH OVERLAP
    #
    # Split `text` into pieces of at most `size` characters, where each piece
    # starts `size - overlap` characters after the previous one. The overlap
    # keeps context from spilling across chunk boundaries.
    #
    # Example: chunk("abcdefg", size=3, overlap=1)
    #   => ["abc", "cde", "efg", "g"]   (step = size - overlap = 2)
    #
    # Guard against bad input: `size` must be positive and `overlap` must be
    # smaller than `size` (otherwise the window never advances).
    #
    # :return: list[str]
    def chunk(self, text: str, size: int, overlap: int) -> list[str]:
        # TODO: implement sliding-window chunking with overlap.
        raise NotImplementedError("TODO: implement chunk(text, size, overlap)")

    # (2) INDEXING
    #
    # For each doc, chunk its "text", embed every chunk, and append an entry to
    # self.store carrying the vector, the chunk text, and the payload
    # {"id", "premium"}.
    #
    # `docs` is a list of dicts like:
    #   {"id": "doc-1", "text": "...", "premium": False}
    #
    # Use `chunk_size` / `chunk_overlap` for the chunking step.
    # Treat a missing "premium" as False.
    #
    # :return: self
    def index(
        self,
        docs: list[dict],
        chunk_size: int = 200,
        chunk_overlap: int = 40,
    ) -> "RagPipeline":
        # TODO: chunk -> embed -> store, with payload {"id", "premium"}.
        raise NotImplementedError("TODO: implement index(docs)")

    # (3) SEMANTIC SEARCH (top-k) WITH ACCESS FILTER
    #
    # Embed `query`, score every stored entry with cosine.similarity, and
    # return the best `k` as Result objects sorted by descending score.
    #
    # ACCESS CONTROL (security): when `viewer_premium` is False, entries whose
    # payload has premium=True MUST NOT appear in the results -- not even as a
    # relevant hit. Apply this filter BEFORE taking the top-k, so a non-premium
    # viewer still gets up to `k` results they are allowed to see.
    #
    # :return: list[Result]
    def search(
        self,
        query: str,
        k: int = 3,
        viewer_premium: bool = False,
    ) -> list[Result]:
        # TODO: embed query -> cosine score -> filter premium -> top-k.
        raise NotImplementedError("TODO: implement search(query, k, viewer_premium)")
