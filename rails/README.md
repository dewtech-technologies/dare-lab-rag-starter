# Build a RAG Pipeline — Starter (Rails)

Starter para o lab DARE Labs: **Build a RAG Pipeline**
https://darelabs.tech/labs/build-a-rag-pipeline

Esta é a **variante Rails**. O mesmo lab também tem `python/` e `typescript/`.

Starter **incompleto** — você o termina fazendo os specs passarem.

## Objetivo

Implementar, do zero, as peças mecânicas de um pipeline de RAG
(Retrieval-Augmented Generation):

1. **Chunking com overlap** — quebrar um texto em pedaços de tamanho fixo
   que se sobrepõem, para não perder contexto nas bordas.
2. **Embeddings** — transformar texto em vetores. O embedder é **injetável**;
   no starter usamos um fake determinístico (veja a nota abaixo).
3. **Vector store em memória** — guardar `{ vector, payload }` para cada chunk.
4. **Busca semântica top-k** — embedar a query, rankear por **similaridade de
   cosseno** e devolver os `k` melhores.
5. **Filtro de acesso** — esconder itens `premium: true` de um viewer que não
   é premium (controle de acesso na camada de retrieval).

## Como rodar

App Rails mínimo (só railties + ActiveSupport — **sem banco de dados**).

```bash
bundle install
bundle exec rspec
```

No estado inicial os specs **falham de propósito** (os núcleos estão marcados
com `TODO` e levantam `NotImplementedError`). Seu trabalho é implementá-los até
tudo ficar **verde**.

## O que está incompleto (TODOs)

Tudo em `app/services/rag/pipeline.rb` (`Rag::Pipeline`):

- `chunk(text, size:, overlap:)` — janela deslizante com overlap.
- `index(docs)` — para cada doc, chunkar → embedar → armazenar com o payload
  `{ id:, premium: }`.
- `search(query, k:, viewer_premium:)` — embedar a query, calcular cosseno
  contra tudo no store, aplicar o filtro premium e retornar os top-k.

Já vem **pronto** (não mexa, a não ser que queira):

- `app/services/rag/fake_embedder.rb` — `Rag::FakeEmbedder`, embedder fake
  determinístico.
- `app/services/rag/cosine.rb` — `Rag::Cosine`, similaridade de cosseno.

As classes vivem no namespace `Rag::` e são carregadas por **Zeitwerk**
(autoload do Rails) — não precisa de `require`.

## Critério de conclusão

`bundle exec rspec` passa 100% verde, sem alterar os specs.

## Por que o embedder é fake?

**De propósito — o foco do lab é a MECÂNICA do RAG** (chunking, storage,
ranking, filtro de acesso), não a qualidade de um modelo de embeddings real.

`Rag::FakeEmbedder` é **determinístico** e não faz nenhuma chamada de rede/LLM:
mapeia texto → vetor por hashing de palavras num vetor de dimensão fixa.
Mesma entrada, mesmo vetor, sempre. Isso deixa os testes estáveis e o lab
100% offline. Num sistema real você trocaria `Rag::FakeEmbedder` por um cliente
de embeddings (OpenAI, Cohere, um modelo local, etc.) — a interface é a mesma:
`#embed(text) -> Array<Float>`.

## Nota de segurança

O filtro premium em `search` é um controle de acesso de verdade: dados
`premium: true` **não podem vazar** para um viewer não-premium, nem mesmo como
resultado "relevante". Filtre **antes** de cortar o top-k — cortar primeiro e
filtrar depois pode devolver menos itens do que o viewer tinha direito de ver
(ou, pior, depender do filtro só no cliente). O spec correspondente trava isso.
