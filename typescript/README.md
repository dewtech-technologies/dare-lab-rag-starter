# Build a RAG Pipeline — Starter (TypeScript / Node)

Starter **incompleto** do lab [Build a RAG Pipeline](https://darelabs.tech/labs/build-a-rag-pipeline).
Seu trabalho é completar os `TODO`s até a suíte de testes ficar verde.

Este é o starter da **variante TypeScript**; há também `rails/` e `python/`.

## Setup

```bash
npm install
npm test
```

No estado inicial os testes **falham de propósito** — os núcleos do
`RagPipeline` (`chunk`, `index`, `search`) lançam `Error("TODO: ...")`.

## O que implementar

Tudo em `src/ragPipeline.ts`:

1. **`chunk(text, size, overlap)`** — quebra o texto em janelas de no máximo
   `size` caracteres, com `overlap` caracteres repetidos entre janelas.
2. **`index(docs)`** — embeda o texto de cada doc e guarda no vector store em
   memória com o payload `{ id, text, premium, vector }`.
3. **`search(query, k, viewerPremium)`** — embeda a query, pontua por cosseno,
   filtra itens `premium` para viewers não-premium e retorna o top-k.

Já vêm prontos: `src/fakeEmbedder.ts` e `src/cosine.ts`.

## Sobre o embedder

O embedder é **fake e determinístico de propósito**: o lab é sobre a
**mecânica** do pipeline (chunk → embed → store → retrieve → filtrar), não sobre
a qualidade dos embeddings. Por isso **não há rede, nem modelo, nem LLM, nem API
key**. O mesmo texto sempre gera o mesmo vetor, e textos que compartilham
palavras ficam mais próximos no espaço vetorial.

## Critério de conclusão

`npm test` verde — todos os testes de `test/rag.test.ts` passando:

- `chunk` respeita `size` e `overlap`;
- `index` + `search` retorna o documento mais relevante no topo;
- o `k` limita a quantidade de resultados;
- um item `premium` fica escondido de um viewer não-premium.
