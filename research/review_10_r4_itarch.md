# Round 4 review, Chapter 10 (IT architect lens)

Method: all 4 chapter blocks (1 Python, 3 YAML) and 3 appendix blocks (2 Python, 1 YAML) extracted to scratch and run with `python3 -I`. `bookengine` is not installed here, so engine checks (mermaid, fetch_eu_law) were not run. `docs/29_references.md` is a 34-line stub, so bibliography entries could not be checked.

## Code and YAML
- Listing 10.1 runs: 114.3, 203.2, 97.2. MATCH.
- Appendix A.10.1 runs and its asserts pass (47.9, 203.2, [131072, 42.9, 42.5, 21.5, 52.5], 0.54). A.10.3 asserts pass.
- All 4 chapter YAML blocks and the appendix YAML parse. The slice items are 250 x5, 400 x5 and 800 x5 plus one placeholder string. The workload sets are 1000, 1000 and 2000.

## Recomputed numbers (all MATCH unless noted)
- Table 10.3: all 15 cells match, including weights 140.0, 70.0, 36.1, 37.2 and 39.4 GB and the spare figures.
- Ratio 203.2/114.3 = 1.78 (8/4.5 = 1.78).
- KV 327,680 B/token.
- H200 FP8 at 131,072 tokens: 42.5, and 52.5 with an FP8 cache.
- B200 NVFP4 at 131,072 tokens with a BF16 cache: 97.2 (KV 42.9 GB > 39.4 GB weights).
- 8B FP8 ceiling 367 tok/s, fraction 0.54.
- 198/136 = 1.46 and 8556/6424 = 1.33.
- 15.0/8.5 = 1.76 and 1.456/1.765 = 0.83.
- 8556/198 = 43.2 for 64x streams.
- Table 10.2 ratios:
  - 3958/1979 = 2.0.
  - 1299/667 = 1.95.
  - 2517/671 = 3.75.
  - 315/79 = 3.99 (stated 4).
  - 79 x 8 = 632.
  - 4614/2307 = 2.0.
  - 108/36 = 3.0.
  - 72/36 = 2.0.
  - MI355X 2.0 and 2.0.
  - 1248/624 = 2.0.
  - 1979/312 = 6.3, and 989.5/312 = 3.2.
  - 50/35 = 1.43, 400/270 = 1.48, 270/8 = 33.75.
- Bits: 4+8/32 = 4.25, 4+8/16 = 4.5, +6.25% and +12.5%, 16/4.5 = 3.56 (stated 3.6), INT4 4.125.
- Energy: 3.7/0.2 = 18.5; 0.210/0.070 = 3.0; 62.5 to 112.5 pJ over 0.32 pJ = 195 to 352.
- Decision rule:
  - Bounds: 1.2, 3.3, 3.7 (and 1.6 for one SE at 200 items), 2.6 (Nordvik 400 items), 1.4 (Hansa 800 items).
  - Hansa headline: 1.645 sqrt(.03/2000) = 0.64 pt, against 1.
  - Minimum slice sizes: 108.6/217.2 (109/217) and 407.2/814.4 (407/814).
  - z of 2.33 for 5 slices and 2.39 for 6 (Bonferroni, 0.05/5 and 0.05/6).
- The Kurtic, Liu and Meta figures are external and not recomputable. Internal differences check: 74.8 - 71.9 = 2.9, and "more than 10 points on two of four sizes" matches 10.9 and 11.8.

## Findings (none blocking)
1. Minor, wording: Table 10.3 sizes INT4 on H100/H200 (no native 4-bit) but marks MXFP4/NVFP4 there "not sized (no native rate)". The reason for the different treatment is unstated; the appendix comment says "storage only". Suggest one sentence: INT4 is sized as a software-dequantised format, MX/NVFP4 kernels are not assumed.
2. Minor, naming: `research/tools_10.md` names the artefact `decode_ceiling` for A.10.1, but the appendix function is `ceiling` (the chapter listing has `decode_ceiling`). The appendix output string "not native" differs from the table's "not sized (no native rate)".
3. Minor, consistency: A.10.2 says `owner`, `validator`, `agreed_by` and `signed_by` appear "in every record of the chapter". The Nordvik and Hansa fragments omit `owner` and `validator`. The chapter says fragments omit fields that equal Listing 10.2, which covers it, but the appendix claim is stronger. The appendix `kept_higher` adds `normalisation`, which the chapter listing lacks (the long version is a superset, so this is acceptable).
4. Nit: sources 1022 and 1063 are both AWQ (arXiv v6 and MLSys). Check this is deliberate duplication under "each source appears once".
5. Nit: 3.99 for the Trainium3 per-NeuronCore ratio is printed as 4 ("AWS states"), consistent with the attribution.
6. Hansa fragment: the sixth "slice" is a placeholder string, so the YAML parses but a validator reading `items` would fail on it; the text flags this and the z change at six slices.

## Appendix to chapter
A.10.1, A.10.3 and A.10.4 figures agree with the chapter (Rubin 33.75, Trainium3 2517/671, B300 108/36). Table 10.3 matches the long script.

## Diagram
`diagram_10_numerical_formats.mmd` has 8 nodes with edges A to B to C to D to E to F, F to G or H, and G back to B. This matches the caption (a failed format returns to the candidate step; the order is by evidence type) and the labels (E3 datasheet, derived bytes, measure, own slices). Only G's "or reference format" is not in the caption (nit). The PNG is newer than the .mmd (mtime 20:49 vs 20:46); the engine's mermaid check could not be run.

## Identifiers and organisations
- TKL-NR-1001 and TKL-HM-1001 match the TKL-xx-NNSS pattern with NN=10 and SS=01. The template placeholder is TKL-<NR|HM>-10SS. No AIDR is used.
- Nordvik: the deployer role with Article 26 duties, no own data centre, the shared-services platform plus public cloud, and document, case-handling and citizen assistants all match the profile. The Swedish data and platform-operator scenario facts are flagged as this chapter's.
- Hansa: the cloud plus German colocation, validation function, DORA, cost per claim and Annex III 5(c) all match the profile. The supplier FP8-to-NVFP4 move is flagged as a scenario fact.
- Hansa's seven countries justify the placeholder language slice.
