# frozen_string_literal: true

module Rag
  # A deterministic, offline stand-in for a real embeddings model.
  #
  # It is COMPLETE on purpose — the lab is about the RAG *mechanics*
  # (chunking, storage, ranking, access control), not about embedding quality.
  #
  # Contract (the same one a real embedder would expose):
  #
  #   embedder.embed(text) -> Array<Float>   # length == dimensions
  #
  # Properties that make it good for tests:
  #   * Deterministic: same text always yields the same vector.
  #   * Bag-of-words: texts sharing more words point in more similar directions,
  #     so cosine similarity is meaningful and predictable.
  #   * No network, no LLM, no randomness.
  #
  # In a real system you would swap this for an API/model client with the same
  # #embed interface — nothing else in the pipeline needs to change.
  class FakeEmbedder
    DEFAULT_DIMENSIONS = 64

    attr_reader :dimensions

    def initialize(dimensions: DEFAULT_DIMENSIONS)
      raise ArgumentError, "dimensions must be positive" unless dimensions.positive?

      @dimensions = dimensions
    end

    # Map text -> fixed-length vector by hashing each word into a bucket.
    # Each occurrence of a word bumps its bucket, so the vector is a stable
    # "bag of words" signature of the text.
    def embed(text)
      vector = Array.new(@dimensions, 0.0)

      tokenize(text).each do |word|
        bucket = bucket_for(word)
        vector[bucket] += 1.0
      end

      vector
    end

    private

    def tokenize(text)
      text.to_s.downcase.scan(/[a-z0-9]+/)
    end

    # Stable, process-independent hash -> bucket index in [0, dimensions).
    # (Ruby's String#hash is randomized per-process, so we roll our own.)
    def bucket_for(word)
      digest = word.each_byte.reduce(7) { |acc, byte| (acc * 31 + byte) & 0xffffffff }
      digest % @dimensions
    end
  end
end
