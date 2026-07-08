import { embed } from "./fakeEmbedder.js";
import { cosine } from "./cosine.js";

/** Documento de entrada para indexação. */
export interface RagDoc {
  id: string;
  text: string;
  /** Se true, só aparece em buscas de um viewer premium. */
  premium?: boolean;
}

/** Item armazenado no vector store em memória. */
export interface StoredItem {
  id: string;
  text: string;
  premium: boolean;
  vector: number[];
}

/** Resultado de uma busca. */
export interface SearchResult {
  id: string;
  text: string;
  score: number;
}

/**
 * RagPipeline — a mecânica de um pipeline RAG mínimo.
 *
 * Fluxo: chunk(text) -> index(docs) [embeda + guarda] -> search(query) [embeda
 * query, cosseno contra o store, filtra premium, retorna top-k].
 *
 * O embedder e o cosseno já estão prontos (fakeEmbedder.ts, cosine.ts).
 * O SEU trabalho é preencher os TODOs abaixo.
 */
export class RagPipeline {
  private store: StoredItem[] = [];

  /**
   * Quebra `text` em pedaços de no máximo `size` caracteres, com `overlap`
   * caracteres repetidos entre pedaços consecutivos.
   *
   * Regras:
   *  - cada chunk tem no máximo `size` caracteres;
   *  - o próximo chunk começa `size - overlap` caracteres à frente;
   *  - `overlap` deve ser menor que `size`;
   *  - texto vazio retorna [].
   *
   * Ex.: chunk("abcdefg", 3, 1) -> ["abc", "cde", "efg", "g"]
   */
  chunk(text: string, size: number, overlap: number): string[] {
    // TODO: implementar o janelamento com sobreposição.
    throw new Error("TODO: implementar chunk(text, size, overlap)");
  }

  /**
   * Indexa documentos: para cada doc, gera o embedding do texto e guarda no
   * store em memória com o payload { id, text, premium, vector }.
   *
   * Dica: use embed(doc.text). `premium` default é false.
   */
  index(docs: RagDoc[]): void {
    // TODO: embeda cada doc e faz push no this.store.
    throw new Error("TODO: implementar index(docs)");
  }

  /**
   * Busca os `k` itens mais relevantes para `query`.
   *
   * Passos:
   *  1. gera o embedding da query (embed);
   *  2. calcula o cosseno contra cada item do store;
   *  3. descarta itens premium se `viewerPremium` for false;
   *  4. ordena por score desc e retorna os `k` primeiros como SearchResult.
   */
  search(query: string, k: number, viewerPremium: boolean): SearchResult[] {
    // TODO: embeda a query, pontua com cosine, filtra premium, top-k.
    throw new Error("TODO: implementar search(query, k, viewerPremium)");
  }
}
