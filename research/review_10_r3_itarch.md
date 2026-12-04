# Round 3 validation, Chapter 10 (IT architect pass)

Scratch: /tmp/claude-0/s/091632450505/scratchpad/r3/. All code run with python3 -I; no files other than this one were written in the repository.

## Blocks
- Chapter: 1 python (decode_ceiling), 3 yaml (Listing 10.2, Nordvik, Hansa). All parse with a duplicate-key-detecting loader; no duplicate keys. Python prints 114.3, 203.2, 97.2 as stated.
- Appendix A.10.1 to A.10.3: all three python blocks run, every assert passes (47.9, 203.2, [131072, 42.9, 42.5, 21.5, 52.5], 0.54; bound and min_items asserts). A.10.2 YAML parses, no duplicate keys.

## Derived numbers (MATCH unless stated)
- Table 10.3, all 15 cells, weights GB and spare GB: MATCH (H100 BF16 does not fit; H200 BF16 spare 1.0).
- 1.78 = 8/4.5; 3.6 = 16/4.5; 6.25 and 12.5 per cent: MATCH.
- KV 327,680 B/token; 131,072 tokens: 42.9 GB; H200 FP8 68.6 to 42.5 (BF16 cache) and 52.5 (FP8 cache); B200 NVFP4 203.2 to 97.2: MATCH.
- 8B: 367 tok/s, 54 per cent; 15.0/8.5 = 1.76; 198/136 = 1.46; 8,556/6,424 = 1.33; 8,556/198 = 43; 83 per cent: MATCH.
- Bounds 1.2, 3.3, 2.6, 1.4 points; min items 407 and 814 (Hansa), 109 and 217 (Nordvik/template): MATCH.
- 989 vs 312 = 3.2; 1,979/312 = 6.3; 50/35 = 1.43; 400/270 = 1.48; 270/8 = 33.75: MATCH.
- Trainium3 2,517/671 = 3.75, per NeuronCore 315/79 = 3.99; Trainium2 1,299/667 = 1.95; MI355X 2.0; B300 108/36 = 3.0: MATCH.
- Energy: 62.5 to 112.5 pJ; 195 to 350 times: MATCH.
- **MISMATCH (minor), P4:** "plain MXFP4 lost 11.8 points ... (74.8 for BF16 against 62.9)": 74.8 - 62.9 = 11.9. Ledger C10-C28 gives 74.8 and the paper's 11.8 label but no 62.9 for this cell; 62.9 is the 8B R1-Distill BF16 average (C10-C23), so it may be a conflated or back-computed figure. Fix: verify the 32B MXFP4 score in Liu et al. Table 1, or drop the 62.9.
- Not recomputable from stated inputs: INT8 3.0 times cheaper than BF16 (needs Jouppi values), 18.5 times (Horowitz); not in chapter inputs.

## Diagram
diagram_10_numerical_formats.mmd/.png: flowchart TB, 8 nodes, no diamonds, no edge labels, geon-* classes only, 1676 x 1178 px (ratio 1.42, within 1,800 and 1.8:1). Labels 38 to 43 characters, at most 7 words: within limits. PNG read: all labels legible, loop No back to Candidate matches caption and prose (format failing test returns to candidate). Caption agrees with node order. PASS. The .png is newer than the .mmd.

## Organisations and identifiers
TKL-NR-1001 and TKL-HM-1001 follow TKL-NR/HM-NNSS (NN = 10). Nordvik (no own data centre, platform and cloud contract, deployer with Article 26 duties, W2/W3) and Hansa (cloud inside the Union, German colocation, DORA, Annex III 5(c) for life and health, cost per claim) agree with docs/EXAMPLE_ORGANISATIONS.md; scenario facts are labelled as the chapter's. No AIDR or other ranges misused.

## Appendix against chapter
A.10.1 reproduces Table 10.3 and the context cases; the table labels non-native 4-bit cells "not native" where the chapter says "not sized (no native rate)": wording only. A.10.2 is a superset of Listing 10.2 (extra: declared_in_instructions_for_use, scale_upper_bound, sampling, kv slice detail, source_hash); every shared value equal; results_ref text differs only in wording. Sign-off keys (owner, validator, agreed_by, signed_by) agree. A.10.3 figures equal the chapter. No drift.

## Round-2 dispositions
No regression seen in checked items; the one open item is the 62.9 above.
