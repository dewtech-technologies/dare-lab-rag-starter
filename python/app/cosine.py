"""Cosine similarity between two equal-length numeric vectors.

This helper is COMPLETE so the lab can stay focused on the pipeline itself.
Result is in [-1.0, 1.0]; higher means "more similar direction".
Returns 0.0 if either vector has zero magnitude (nothing to compare).
"""

from __future__ import annotations

import math
from collections.abc import Sequence


def similarity(a: Sequence[float], b: Sequence[float]) -> float:
    if len(a) != len(b):
        raise ValueError("vectors must have the same length")

    dot = 0.0
    mag_a = 0.0
    mag_b = 0.0

    for x, y in zip(a, b):
        dot += x * y
        mag_a += x * x
        mag_b += y * y

    if mag_a == 0.0 or mag_b == 0.0:
        return 0.0

    return dot / (math.sqrt(mag_a) * math.sqrt(mag_b))
