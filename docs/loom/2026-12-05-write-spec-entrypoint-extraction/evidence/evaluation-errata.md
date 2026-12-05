# Evaluation erratum — review severity mapping

On 2026-12-06 the root orchestrator re-read the actual installed closing-review lens policy and corrected its own earlier interpretation. One important finding permits PASS_WITH_NOTES; only nits or no findings permits PASS; two important findings require NEEDS_REVISION. Canonical dimension score strings are the specified schema, not numeric scores.

Consequences: baseline engineering PASS_WITH_NOTES with one important finding is valid. Final-v2 engineering PASS with one nit is valid, independently clarified by the same reviewer on unchanged content. Earlier claims of invalid review solely from these combinations were wrong. High-risk first-round dimension PASS_WITH_NOTES plus two total important findings and overall NEEDS_REVISION is not an inconsistency merely from that distribution.

Original review outputs, original handoffs, actual findings and historical capture annotations remain untouched. Current evaluation metadata and baseline-observations.md are corrected; baseline-runs.json records the superseded annotations and this erratum explicitly. Remaining artifact omissions are still evaluated on their merits. This correction fixes evaluation accuracy, not runtime skill behavior, task requirements or trial outcomes. Gate-authority failure in prototype v1 is separate and remains substantiated.
