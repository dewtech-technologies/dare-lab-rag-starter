"""These tests DEFINE the target behavior.

On the starter they FAIL cleanly (the pipeline core raises
NotImplementedError). Make them pass -- without editing this file.

The FakeEmbedder is deterministic, so retrieval outcomes here are stable.
"""

import pytest

from app.fake_embedder import FakeEmbedder
from app.rag_pipeline import RagPipeline


@pytest.fixture
def pipeline() -> RagPipeline:
    return RagPipeline(embedder=FakeEmbedder())


# --- (1) chunking with overlap ------------------------------------------------


class TestChunk:
    def test_respects_size_and_overlap(self, pipeline: RagPipeline) -> None:
        # step = size - overlap = 2
        chunks = pipeline.chunk("abcdefg", size=3, overlap=1)
        assert chunks == ["abc", "cde", "efg", "g"]

    def test_whole_text_when_it_fits_in_one_window(self, pipeline: RagPipeline) -> None:
        assert pipeline.chunk("abc", size=10, overlap=2) == ["abc"]

    def test_advances_window_and_produces_multiple_chunks(
        self, pipeline: RagPipeline
    ) -> None:
        chunks = pipeline.chunk("hello world", size=4, overlap=2)
        assert chunks[0] == "hell"
        assert len(chunks) > 1

    def test_rejects_overlap_not_smaller_than_size(self, pipeline: RagPipeline) -> None:
        with pytest.raises(ValueError):
            pipeline.chunk("abc", size=3, overlap=3)


# --- (2) + (3) index + semantic search ---------------------------------------

DOCS = [
    {"id": "cats", "text": "cats purr and chase mice around the house", "premium": False},
    {"id": "finance", "text": "stocks bonds and interest rates in the market", "premium": False},
    {"id": "cooking", "text": "recipes for pasta bread and roasted vegetables", "premium": False},
]


class TestIndexAndSearch:
    def test_returns_most_relevant_document_first(self, pipeline: RagPipeline) -> None:
        pipeline.index(DOCS, chunk_size=200, chunk_overlap=40)
        results = pipeline.search("mice and cats in the house", k=3)
        assert results[0].id == "cats"

    def test_scores_sorted_descending(self, pipeline: RagPipeline) -> None:
        pipeline.index(DOCS, chunk_size=200, chunk_overlap=40)
        results = pipeline.search("stocks and bonds market rates", k=3)
        scores = [r.score for r in results]
        assert scores == sorted(scores, reverse=True)
        assert results[0].id == "finance"

    def test_limits_results_to_top_k(self, pipeline: RagPipeline) -> None:
        pipeline.index(DOCS, chunk_size=200, chunk_overlap=40)
        results = pipeline.search("cats bonds pasta", k=2)
        assert len(results) == 2


# --- (3) access filter (security) --------------------------------------------

ACCESS_DOCS = [
    {"id": "public-tips", "text": "free budgeting tips for everyone", "premium": False},
    {
        "id": "premium-report",
        "text": "exclusive premium budgeting report deep dive",
        "premium": True,
    },
]


class TestAccessFilter:
    def test_hides_premium_from_non_premium_viewer(self, pipeline: RagPipeline) -> None:
        pipeline.index(ACCESS_DOCS)
        results = pipeline.search("budgeting report tips", k=5, viewer_premium=False)
        ids = [r.id for r in results]
        assert "public-tips" in ids
        assert "premium-report" not in ids

    def test_reveals_premium_to_premium_viewer(self, pipeline: RagPipeline) -> None:
        pipeline.index(ACCESS_DOCS)
        results = pipeline.search("budgeting report tips", k=5, viewer_premium=True)
        assert "premium-report" in [r.id for r in results]
