# Build a RAG Pipeline — Starter (Python/FastAPI)

Starter for the DARE Labs lab: **Build a RAG Pipeline**
https://darelabs.tech/labs/build-a-rag-pipeline

Esta é a **variante Python/FastAPI**. O mesmo lab existe também em `rails/` e
`typescript/` — a mecânica é idêntica, muda só a linguagem.

Este é um starter **incompleto**. Você o termina fazendo os testes passarem.

## Objetivo

Implementar, do zero, as peças mecânicas de um pipeline de RAG
(Retrieval-Augmented Generation):

1. **Chunking com overlap** — quebrar um texto em pedaços de tamanho fixo
   que se sobrepõem, para não perder contexto nas bordas.
2. **Embeddings** — transformar texto em vetores. O embedder é **injetável**;
   no starter usamos um fake determinístico (veja a nota abaixo).
3. **Vector store em memória** — guardar `{vector, text, payload}` para cada chunk.
4. **Busca semântica top-k** — embedar a query, rankear por **similaridade de
   cosseno** e devolver os `k` melhores.
5. **Filtro de acesso** — esconder itens `premium: True` de um viewer que não
   é premium (controle de acesso na camada de retrieval).

## Como rodar

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
pytest
```

No estado inicial os testes **falham de propósito** (os núcleos estão marcados
com `TODO` e levantam `NotImplementedError`). Seu trabalho é implementá-los até
tudo ficar **verde**.

## O que está incompleto (TODOs)

Tudo em `app/rag_pipeline.py`:

- `chunk(text, size, overlap)` — janela deslizante com overlap.
- `index(docs)` — para cada doc, chunkar → embedar → armazenar com o payload
  `{"id", "premium"}`.
- `search(query, k, viewer_premium)` — embedar a query, calcular cosseno
  contra tudo no store, aplicar o filtro premium e retornar os top-k.

Já vem **pronto** (não mexa, a não ser que queira):

- `app/fake_embedder.py` — embedder fake determinístico.
- `app/cosine.py` — similaridade de cosseno.

## FastAPI (opcional)

Há uma superfície HTTP opcional em `app/main.py`. Ela **não** é necessária para
o lab — o núcleo é o módulo. Depois de implementar o pipeline:

```bash
uvicorn app.main:app --reload
# GET http://localhost:8000/search?q=cats&k=3&premium=false
```

## Critério de conclusão

`pytest` passa 100% verde, sem alterar os testes em `tests/test_rag.py`.

## Por que o embedder é fake?

De propósito. O foco do lab é a **mecânica** do RAG (chunking, storage,
ranking, filtro de acesso), não a qualidade de um modelo de embeddings real.

`FakeEmbedder` é **determinístico** e não faz nenhuma chamada de rede/LLM:
mapeia texto → vetor por hashing de palavras num vetor de dimensão fixa.
Mesma entrada, mesmo vetor, sempre. Isso deixa os testes estáveis e o lab
100% offline. Num sistema real você trocaria `FakeEmbedder` por um cliente de
embeddings (OpenAI, Cohere, um modelo local, etc.) — a interface é a mesma:
`embed(text) -> list[float]`.

## Nota de segurança

O filtro premium em `search` é um controle de acesso de verdade: dados
`premium: True` **não podem vazar** para um viewer não-premium, nem mesmo como
resultado "relevante". Filtre **antes** de cortar o top-k — cortar primeiro e
filtrar depois pode devolver menos itens do que o viewer tinha direito de ver
(ou, pior, depender do filtro só no cliente). O teste correspondente trava isso.
