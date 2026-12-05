# Fix notes, Chapter 14 (2026-12-05)

Changes (docs/14_inference_hardware.md):
- YAML profile: header comment "illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25"; usage_mode Mode 1 Conversational assistants (was Mode 4). Nordvik paragraph states the single ledger target TKL-NR-2501. Table 14.6 Mode 4 row stays (it concerns built applications generally).
- F6: clause added in the tier paragraph and in the counter-position: 0.32 to 0.71 (eight-accelerator systems) and 0.32 to 0.85 (all available cells) describe different sets.
- D1: Vera Rubin NVL72 row: "NVIDIA states that Vera Rubin NVL72 has shipped; no delivery count is public". 17 November 2026 statement not verified, not added.
- T1 verdict in Summary: "mechanism supported, ranking open".
- Length: about 220 words of repetition removed (intro, scope, Props 3, readings, commodity section, Europe, Summary). prose2 7,207 -> 6,983.
- No T3 restatement in this chapter; no em-dashes.

Verified: MLPerf rules (inference_rules.adoc, master, fetched 2026-12-05): Table 14.5 limits and the 99 per cent tail row match; 15 ms = 67 tokens/s. NVIDIA MLPerf v5.1 blog: disaggregation "contributed significantly" to nearly 1.5x vs DGX B200 in-flight batching: matches. Ratios 0.57/0.63/0.70 and 0.32 to 0.71/0.85 follow factcheck_14_r3 and Chapter 15 Table 15.3 (not re-derived from the repositories).
Not verified: NVIDIA LPX blog / Tom's Hardware figures (3,431, 870, 10,996), v5.0/v6.1 summary files, Artificial Analysis primary page.
Law: Not re-run this round (no change to legal text); GDPR/AI Act statements unchanged from round 3.
Cross-fixes: Chapter 21 line ~267 TKL/Mode 4 record should be marked superseded by TKL-NR-2501 (owner of 21).
Final prose2: 6,983. New sources: none.
