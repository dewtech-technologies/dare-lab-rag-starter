"""Optional FastAPI surface over the pipeline.

This is a thin, OPTIONAL wrapper -- the core of the lab lives in
``app/rag_pipeline.py``. It exists so you can also poke the retriever over
HTTP once the pipeline methods are implemented.

    uvicorn app.main:app --reload
    GET /search?q=cats&k=3&premium=false

Until you implement the pipeline, /search will surface a 501 (the core still
raises NotImplementedError). That is expected on the starter.
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException

from app.rag_pipeline import RagPipeline

app = FastAPI(title="RAG Pipeline Lab")

# A tiny in-memory corpus so the endpoint has something to search over.
_SEED_DOCS = [
    {"id": "cats", "text": "cats purr and chase mice around the house", "premium": False},
    {"id": "finance", "text": "stocks bonds and interest rates in the market", "premium": False},
    {"id": "premium-report", "text": "exclusive premium market deep dive", "premium": True},
]

pipeline = RagPipeline()


@app.on_event("startup")
def _seed() -> None:
    try:
        pipeline.index(_SEED_DOCS)
    except NotImplementedError:
        # Pipeline not implemented yet -- that's fine on the starter.
        pass


@app.get("/search")
def search(q: str, k: int = 3, premium: bool = False) -> dict:
    try:
        results = pipeline.search(q, k=k, viewer_premium=premium)
    except NotImplementedError as exc:
        raise HTTPException(status_code=501, detail=str(exc)) from exc

    return {
        "query": q,
        "results": [
            {"id": r.id, "text": r.text, "score": r.score, "premium": r.premium}
            for r in results
        ],
    }
