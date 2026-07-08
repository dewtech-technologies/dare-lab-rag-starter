import { describe, it, expect } from "vitest";
import { RagPipeline, type RagDoc } from "../src/ragPipeline.js";

describe("RagPipeline.chunk", () => {
  it("respeita size e overlap", () => {
    const rag = new RagPipeline();
    const chunks = rag.chunk("abcdefg", 3, 1);

    // Cada chunk <= size.
    for (const c of chunks) {
      expect(c.length).toBeLessThanOrEqual(3);
    }
    // Avança size - overlap = 2 caracteres por passo.
    expect(chunks).toEqual(["abc", "cde", "efg", "g"]);
  });

  it("retorna [] para texto vazio", () => {
    const rag = new RagPipeline();
    expect(rag.chunk("", 4, 1)).toEqual([]);
  });
});

describe("RagPipeline.search", () => {
  const docs: RagDoc[] = [
    { id: "cats", text: "gatos dormem muito durante o dia" },
    { id: "dogs", text: "cachorros gostam de correr no parque" },
    { id: "space", text: "foguetes viajam pelo espaço sideral" },
  ];

  it("retorna o documento mais relevante no topo", () => {
    const rag = new RagPipeline();
    rag.index(docs);

    const results = rag.search("cachorros no parque", 3, false);
    expect(results.length).toBeGreaterThan(0);
    expect(results[0].id).toBe("dogs");
  });

  it("limita o número de resultados a k", () => {
    const rag = new RagPipeline();
    rag.index(docs);

    const results = rag.search("gatos", 2, false);
    expect(results.length).toBe(2);
  });

  it("esconde item premium de viewer não-premium", () => {
    const rag = new RagPipeline();
    rag.index([
      { id: "free", text: "guia gratuito de jardinagem" },
      { id: "paid", text: "guia premium de jardinagem avançada", premium: true },
    ]);

    const asFree = rag.search("guia de jardinagem", 10, false);
    expect(asFree.map((r) => r.id)).not.toContain("paid");

    const asPremium = rag.search("guia de jardinagem", 10, true);
    expect(asPremium.map((r) => r.id)).toContain("paid");
  });
});
