"""A deterministic, offline stand-in for a real embeddings model.

It is COMPLETE on purpose -- the lab is about the RAG *mechanics*
(chunking, storage, ranking, access control), not about embedding quality.

Contract (the same one a real embedder would expose):

    embedder.embed(text) -> list[float]   # length == dimensions

Properties that make it good for tests:
  * Deterministic: same text always yields the same vector.
  * Bag-of-words: texts sharing more words point in more similar directions,
    so cosine similarity is meaningful and predictable.
  * No network, no LLM, no randomness.

In a real system you would swap this for an API/model client with the same
``embed`` interface -- nothing else in the pipeline needs to change.
"""

from __future__ import annotations

import re

DEFAULT_DIMENSIONS = 64

_TOKEN_RE = re.compile(r"[a-z0-9]+")


class FakeEmbedder:
    def __init__(self, dimensions: int = DEFAULT_DIMENSIONS) -> None:
        if dimensions <= 0:
            raise ValueError("dimensions must be positive")
        self.dimensions = dimensions

    def embed(self, text: str) -> list[float]:
        """Map text -> fixed-length vector by hashing each word into a bucket.

        Each occurrence of a word bumps its bucket, so the vector is a stable
        "bag of words" signature of the text.
        """
        vector = [0.0] * self.dimensions
        for word in self._tokenize(text):
            vector[self._bucket_for(word)] += 1.0
        return vector

    def _tokenize(self, text: str) -> list[str]:
        return _TOKEN_RE.findall(str(text).lower())

    def _bucket_for(self, word: str) -> int:
        """Stable, process-independent hash -> bucket index in [0, dimensions).

        (Python's built-in ``hash`` is randomized per-process, so we roll our
        own to keep vectors reproducible across runs.)
        """
        digest = 7
        for byte in word.encode("utf-8"):
            digest = (digest * 31 + byte) & 0xFFFFFFFF
        return digest % self.dimensions
