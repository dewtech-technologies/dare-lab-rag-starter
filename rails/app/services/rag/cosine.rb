# frozen_string_literal: true

module Rag
  # Cosine similarity between two equal-length numeric vectors.
  #
  # This helper is COMPLETE so the lab can stay focused on the pipeline itself.
  # Result is in [-1.0, 1.0]; higher means "more similar direction".
  # Returns 0.0 if either vector has zero magnitude (nothing to compare).
  module Cosine
    module_function

    def similarity(a, b)
      raise ArgumentError, "vectors must have the same length" unless a.length == b.length

      dot = 0.0
      mag_a = 0.0
      mag_b = 0.0

      a.each_index do |i|
        dot += a[i] * b[i]
        mag_a += a[i] * a[i]
        mag_b += b[i] * b[i]
      end

      return 0.0 if mag_a.zero? || mag_b.zero?

      dot / (Math.sqrt(mag_a) * Math.sqrt(mag_b))
    end
  end
end
