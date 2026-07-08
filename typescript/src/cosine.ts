/**
 * Similaridade de cosseno entre dois vetores de mesma dimensão.
 * Retorna um número em [-1, 1]. Se algum vetor for zero, retorna 0.
 *
 * (Completo — faz parte do "andaime". O trabalho do lab está em ragPipeline.ts.)
 */
export function cosine(a: number[], b: number[]): number {
  if (a.length !== b.length) {
    throw new Error(`cosine: dimensões incompatíveis (${a.length} vs ${b.length})`);
  }

  let dot = 0;
  let normA = 0;
  let normB = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }

  const denom = Math.sqrt(normA) * Math.sqrt(normB);
  if (denom === 0) return 0;
  return dot / denom;
}
