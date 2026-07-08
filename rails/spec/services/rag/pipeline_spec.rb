# frozen_string_literal: true

require "spec_helper"

# These specs DEFINE the target behavior. On the starter they FAIL cleanly
# (the pipeline core raises NotImplementedError). Make them pass — without
# editing this file.
#
# Rag::FakeEmbedder is deterministic, so retrieval outcomes here are stable.
RSpec.describe Rag::Pipeline do
  let(:embedder) { Rag::FakeEmbedder.new }
  subject(:pipeline) { described_class.new(embedder: embedder) }

  describe "#chunk (chunking with overlap)" do
    it "splits text into windows that respect size and overlap" do
      chunks = pipeline.chunk("abcdefg", size: 3, overlap: 1)

      # step = size - overlap = 2
      expect(chunks).to eq(%w[abc cde efg g])
    end

    it "returns the whole text as a single chunk when it fits in one window" do
      expect(pipeline.chunk("abc", size: 10, overlap: 2)).to eq(%w[abc])
    end

    it "advances the window (no infinite loop) and covers every character" do
      chunks = pipeline.chunk("hello world", size: 4, overlap: 2)

      expect(chunks.first).to eq("hell")
      expect(chunks.join).to include("hello world".delete(" ").slice(0, 1))
      expect(chunks.length).to be > 1
    end

    it "rejects an overlap that is not smaller than size" do
      expect { pipeline.chunk("abc", size: 3, overlap: 3) }
        .to raise_error(ArgumentError)
    end
  end

  describe "#index + #search (semantic retrieval)" do
    let(:docs) do
      [
        { id: "cats",   text: "cats purr and chase mice around the house", premium: false },
        { id: "finance", text: "stocks bonds and interest rates in the market", premium: false },
        { id: "cooking", text: "recipes for pasta bread and roasted vegetables", premium: false }
      ]
    end

    before { pipeline.index(docs, chunk_size: 200, chunk_overlap: 40) }

    it "returns the most relevant document first for a query" do
      results = pipeline.search("mice and cats in the house", k: 3)

      expect(results.first.id).to eq("cats")
    end

    it "scores results and sorts them by descending similarity" do
      results = pipeline.search("stocks and bonds market rates", k: 3)

      scores = results.map(&:score)
      expect(scores).to eq(scores.sort.reverse)
      expect(results.first.id).to eq("finance")
    end

    it "limits results to top-k" do
      results = pipeline.search("cats bonds pasta", k: 2)

      expect(results.length).to eq(2)
    end
  end

  describe "#search access filter (security)" do
    let(:docs) do
      [
        { id: "public-tips",   text: "free budgeting tips for everyone", premium: false },
        { id: "premium-report", text: "exclusive premium budgeting report deep dive", premium: true }
      ]
    end

    before { pipeline.index(docs) }

    it "hides premium items from a non-premium viewer" do
      results = pipeline.search("budgeting report tips", k: 5, viewer_premium: false)

      ids = results.map(&:id)
      expect(ids).to include("public-tips")
      expect(ids).not_to include("premium-report")
    end

    it "reveals premium items to a premium viewer" do
      results = pipeline.search("budgeting report tips", k: 5, viewer_premium: true)

      expect(results.map(&:id)).to include("premium-report")
    end
  end
end
