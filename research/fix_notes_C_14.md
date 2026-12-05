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

## Round 2 (2026-12-05, critic items 1-10, editor rows for file 14)

Applied (docs/14_inference_hardware.md):
- C1 T1: abstract, Proposition 5 and Summary now say "premise established (E2), fit across architectures untested, ranking open"; "supported" dropped; Usami's mixed result stated in Proposition 5.
- C2 Prop 1: "two analyses (E2) and one preprint (E5)", scoped to A100 and TPU v4, roofline crossover near batch 200 named as the E5 bridge; Pope's model E2, its measured figures on Google's system E4 (stated at first mention).
- C3 Qualcomm 140 kW removed from the scope paragraph (page needs JavaScript; refetch 2026-12-05 returned only a shell, so unverifiable). Table row keeps "AI200 page not re-verified".
- C4 Ironwood: Cloud TPU release notes (source 545, fetched 2026-12-05): 24 Nov 2025 Preview; 31 Mar 2026 "TPU7x is generally available (GA)". Chapter 14 table row corrected and cites 545. Chapter 15 line 49 is right and needs no change.
- C5 Prop 7 and counter-position: headline is the full range 0.32 to 0.85 (15 to 68 per cent lost); three cells are the subset; "more than the vendor" restricted to the same-precision FP4 pair (2.1 to 3.7 per cent).
- C6 "no instrument opened"; sectors named as not searched (DORA, health/safety procurement, tender SLAs); Prop 7 no longer says "not a property".
- C7 log clause removed from Proposition 8; replaced by a sentence that log retention changes storage, not the rate.
- C8 Law re-run with fetch_eu_law (ai_act consolidated 2026-07-27): Art 113(c)(i) 2 Dec 2027 Annex III confirmed; Art 111(2) text read: applies only to systems placed on the market before the date and only if significantly changed; 2 Aug 2030 for public-authority systems. Qualifier added; amending act cited as source 391 (existing entry). GDPR Art 48 re-read, matches. T-553/23 appeal status: already stated as not verified; still not verifiable here.
- C9 Profile aligned to TKL-NR-2501 (TPOT 80 ms, output p95 400; derived KV values recomputed: 2.10 GB per session, 83.9 GB at peak, 153.9 GB); comment states 70B kept for the worked example vs 120B class in Chapter 25 and that a Mode 1 service is sized by the provider. Hansa: TKL-HM-1401 replaced by TKL-HM-1501 (Chapter 15), Mode 4 stated.
- C10 Prop 4 grades each source (DistServe E2 author-run baselines, Mooncake E4, Splitwise a simulation) and carries the publication-selection caveat.
- Editor: captions of Tables 14.1-14.4, 14.6 and Figure 14.1 now carry Source; Table 14.5 caption and source merged; Rubin CPX statement restated as a past vendor statement, labelled expected, no shipment found by 2026-12-04.
- Length: prose2 6,990 (ceiling 7,000) after about 250 words of repetition removed.

Rejected or partly rejected:
- Critic 8, T-553/23 "no check": the text already says the appeal status was not verified; kept as is.
- Critic 1 asks to drop "supported" from Proposition 5: done; the proposition now also keeps the mechanism claim as the book's reading.
- Critic 9, "Chapter 14 says Hansa uses Mode 4 only by implication": fixed by stating it.

Cross-fixes: Chapter 15 line 49 (Ironwood GA 31 March 2026) is correct; no edit. Lead: run update_reference_backlinks (new uses of sources 391 and 545 in Chapter 14). New sources: none.
