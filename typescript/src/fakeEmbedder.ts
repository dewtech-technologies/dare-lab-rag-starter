// Embedder FAKE determinístico — de propósito.
//
// Este lab é sobre a MECÂNICA de um pipeline RAG (chunk -> embed -> store ->
// retrieve), NÃO sobre a qualidade dos embeddings. Por isso NÃO há rede, nem
// modelo, nem API key. Este embedder transforma texto em um vetor de tamanho
// fixo de forma 100% determinística: o mesmo texto sempre gera o mesmo vetor,
// e textos que compartilham palavras ficam mais próximos no espaço vetorial.
//
// Estratégia: "bag of hashed tokens". Cada palavra é reduzida a um índice
// dentro do vetor via hash simples e soma-se 1 nessa posição. O resultado é
// normalizado (norma L2 = 1) para o cosseno se comportar bem.

export const EMBED_DIM = 64;

function hashToken(token: string): number {
  // djb2 — hash determinístico e estável entre execuções.
  let h = 5381;
  for (let i = 0; i < token.length; i++) {
    h = ((h << 5) + h + token.charCodeAt(i)) >>> 0;
  }
  return h % EMBED_DIM;
}

function tokenize(text: string): string[] {
  return text
    .toLowerCase()
    .split(/[^a-z0-9]+/i)
    .filter((t) => t.length > 0);
}

/**
 * Converte um texto em um vetor determinístico de dimensão EMBED_DIM,
 * normalizado para norma L2 = 1 (vetor zero permanece zero).
 */
export function embed(text: string): number[] {
  const vec = new Array<number>(EMBED_DIM).fill(0);
  for (const token of tokenize(text)) {
    vec[hashToken(token)] += 1;
  }

  let norm = 0;
  for (const v of vec) norm += v * v;
  norm = Math.sqrt(norm);
  if (norm === 0) return vec;

  return vec.map((v) => v / norm);
}
