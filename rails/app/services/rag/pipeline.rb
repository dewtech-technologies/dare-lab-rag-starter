# frozen_string_literal: true

module Rag
  # The RAG pipeline you are going to implement.
  #
  # A minimal in-memory Retrieval-Augmented Generation retriever:
  #   docs --chunk--> chunks --embed--> vectors --store--> in-memory index
  #   query --embed--> vector --cosine--> rank --filter--> top-k
  #
  # The embedder is INJECTED. In the specs it's a Rag::FakeEmbedder
  # (deterministic, offline). Anything answering #embed(text) -> Array<Float>
  # would work. Rag::FakeEmbedder and Rag::Cosine are autoloaded by Zeitwerk —
  # no require needed.
  #
  # Each stored entry is a Hash of the shape:
  #   { vector: Array<Float>, text: String, payload: { id:, premium: } }
  #
  # Implement the three TODO methods until `bundle exec rspec` is green.
  class Pipeline
    # A single search hit returned by #search.
    Result = Struct.new(:id, :text, :score, :premium, keyword_init: true)

    attr_reader :store

    def initialize(embedder: Rag::FakeEmbedder.new)
      @embedder = embedder
      @store = [] # each element: { vector:, text:, payload: { id:, premium: } }
    end

    # (1) CHUNKING WITH OVERLAP
    #
    # Split `text` into pieces of at most `size` characters, where each piece
    # starts `size - overlap` characters after the previous one. The overlap
    # keeps context from spilling across chunk boundaries.
    #
    # Example: chunk("abcdefg", size: 3, overlap: 1)
    #   => ["abc", "cde", "efg", "g"]   (step = size - overlap = 2)
    #
    # Guard against bad input: `size` must be positive and `overlap` must be
    # smaller than `size` (otherwise the window never advances).
    #
    # @return [Array<String>]
    def chunk(text, size:, overlap:)
      # TODO: implement sliding-window chunking with overlap.
      raise NotImplementedError, "TODO: implement chunk(text, size:, overlap:)"
    end

    # (2) INDEXING
    #
    # For each doc, chunk its :text, embed every chunk, and append an entry to
    # @store carrying the vector, the chunk text, and the payload {id, premium}.
    #
    # `docs` is an Array of Hashes like:
    #   { id: "doc-1", text: "...", premium: false }
    #
    # Use `chunk_size:` / `chunk_overlap:` for the chunking step.
    # Treat a missing :premium as false.
    #
    # @return [self]
    def index(docs, chunk_size: 200, chunk_overlap: 40)
      # TODO: chunk -> embed -> store, with payload { id:, premium: }.
      raise NotImplementedError, "TODO: implement index(docs)"
    end

    # (3) SEMANTIC SEARCH (top-k) WITH ACCESS FILTER
    #
    # Embed `query`, score every stored entry with Rag::Cosine.similarity, and
    # return the best `k` as Result structs sorted by descending score.
    #
    # ACCESS CONTROL (security): when `viewer_premium` is false, entries whose
    # payload has premium: true MUST NOT appear in the results — not even as a
    # relevant hit. Apply this filter BEFORE taking the top-k, so a non-premium
    # viewer still gets up to `k` results they are allowed to see.
    #
    # @return [Array<Result>]
    def search(query, k: 3, viewer_premium: false)
      # TODO: embed query -> cosine score -> filter premium -> top-k.
      raise NotImplementedError, "TODO: implement search(query, k:, viewer_premium:)"
    end
  end
end
