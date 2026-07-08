# DARE Lab Starter — Build a RAG Pipeline

Starter project for the DARE Labs lab **[Build a RAG Pipeline](https://darelabs.tech/labs/build-a-rag-pipeline)**.

Pick your stack, then complete the lab by making the failing tests pass. The goal is the
same in every language: implement the mechanics of a retrieval pipeline — **chunk** a
document, **index** it (embed + store), and **search** (embed the query, cosine
similarity, premium filtering, top-k). The embedder is a **deterministic fake** on
purpose, so you focus on the pipeline, not on a model or network calls. The tests define
the target behavior — they start red; make them green.

| Stack | Folder | Run |
|-------|--------|-----|
| Ruby / Rails | [`rails/`](rails/) | `bundle install && bundle exec rspec` |
| Python / FastAPI | [`python/`](python/) | `pip install -r requirements.txt && pytest` |
| TypeScript / Node | [`typescript/`](typescript/) | `npm install && npm test` |

Each folder has its own README with details. You only need to complete **one** stack.

---
Part of [DARE Labs](https://darelabs.tech) — learn AI-assisted engineering with the DARE method.
