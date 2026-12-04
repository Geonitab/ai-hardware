# Round 4 review, Chapter 11 (IT architect): code, numbers, appendix, diagram, identifiers

Scratch: /tmp/claude-0/s/091632450505/scratchpad/ (blocks extracted, run with python3 -I). Nothing edited.

## Blocks run
- Chapter Python helper: runs. Prints 0.058 / 0.509 s (8 ranks), 0.090 / 0.790 s (1,024 ranks), algbw 275.1 and 177.3, factors 1.750 and 1.998, latency ring 20.5 ms, halving-doubling 0.2 ms. All match Table 11.4 and the text.
- Appendix A.11.1 Python: runs. 0.509 s, 0.790 s, 1 MB bandwidth term 0.0056 ms (5.6 microseconds as stated), ring 20.46 ms, HD 0.20 ms, hierarchical 0.69 s. MATCH.
- YAML: chapter fabric-acceptance, TKL-NR-1101 and TKL-HM-1101 fragments, and appendix A.11.2 all parse (PyYAML). 4 chapter blocks and 1 appendix YAML block, no errors.

## Derived numbers
MATCH: 405e9 x 2 = 810 GB, 10.1x of 80 GB; ratio 1.55 (0.790/0.509 = 1.552; algbw ratio 1.552); Table 11.1 ratios 6.7, 6.0 (36 x 400 Gb/s = 1.8 TB/s per direction, 3.6 bidirectional), 7.0, 18 (900/50), 9 with 800 Gb/s NIC; H100 450/50 = 9; H800 160/50 = 3.2; Gaudi 3 21 x 200 GbE = 525 GB/s; MI300X 7x128 = 896; MI355X 7x153 = 1.07 TB/s, 7x144 = 1.01 TB/s; NVLink Fusion 3.6/0.45 = 8; 17.5 GB shard and 2(127/128)17.5/50 = 0.69 s; 20/132 = 15.2%; MegaScale 5.6+6.2+1.7+1.1+3.0 = 17.6, 47.7+17.6 = 65.3, overlap 2.2+2.5+1.5 = 6.2; 42/419 = 10.0%, 49/419 = 11.7%, 148/419 = 35.3%, 466 = 47+419; 100-43 = 57 and 100-38 = 62; 16.12/4.14 = 3.89; 330/400 = 82.5%, 354.20/400 = 88.6%; 2x1023x10 us = 20.46 ms, 2x10x10 us = 0.2 ms; Quantum-X800 144 x 800 Gb/s = 115.2 Tb/s and 144 x 72 = 10,368; fat tree k=64 gives 65,536; 3 / 0.9 = 3.3x; 3,072 x 8 = 24K.
MISMATCH: none found.
Not recomputable from the text (sources unavailable here): 91.8% upper ceiling figure (implies about 367 GB/s, not stated in the chapter); Meta Table 5 counts (35, 7, 7).

## Appendix to chapter
Consistent: busbw values, 0.80/0.90 thresholds, 5 runs / 0.05, 2 jobs / 0.90, 300 s, anchor 88.6 to 91.8%, spares list. Differences are declared: appendix sweep starts at 8 bytes against 1M in the chapter (stated in `note_flags`), version 2, owner_role, waiver, failure-injection record fields, `topology: rail-optimised fat tree` against `null` in the chapter, and the all-to-all anchor note. Minor: the chapter fragment has no `version` key; fine for a short version. The appendix intro cites "20.46 ms ... 0.20 ms" while the chapter rounds to 20.5 ms and 0.2 ms; consistent.

## Diagram diagram_11_interconnect.mmd
Text labels agree with the chapter: 42 of 419; 6.2 of 17.6 points; tensor/expert inside scale-up, data/pipeline across scale-out, dashed "if small" for expert parallelism; open gap about the fabric share of the MFU gap. Observation: "ICI" in the scale-up node is Google's term, used in Table 11.2 only as "ICI links" without expansion in the chapter; the diagram implies no arrow for TPU. A PNG exists next to the .mmd; `bookengine` is not installed in this environment, so the PNG-to-source check could not be run.

## Identifiers and organisations
TKL-NR-1101 and TKL-HM-1101 follow TKL-XX-NNSS (NN = 11, SS = 01) and sit in the right organisation. Nordvik (no own data centre, regional shared-services platform and public cloud, W2/W3, national or EuroHPC allocation for heavy work) and Hansa (research cluster for W1 by actuarial research and Group Quantitative Research, German colocation inference estate, third-party risk manager) agree with docs/EXAMPLE_ORGANISATIONS.md. No headcounts or invented facts. Profile table lists Chapter 11 for Nordvik health/social care and the Hansa other functions; the chapter's use of these is consistent. No AIDR identifier is used.

## Findings
1. Bibliography: docs/29_references.md is a 25-line stub and contains no `source-1101` to `source-1198` anchors, so every one of the 76 external citation links in Chapter 11 (and the two series entries 3 and 15 not checked) is unresolved until the bibliography is populated. Cited IDs and the Sources list match each other exactly (no cited-not-listed, no listed-not-cited). Severity: blocking for merge, not a chapter defect.
2. Sources list in the chapter is numbered 1..78 locally while citations carry bibliography IDs; this is the pattern of the book, so no action.
3. Minor: ceiling formula in the YAML pass line reads `0.80 * nics_per_node * nic_gbit_per_s / 8` (GB/s per node), correct (400 GB/s); the chapter prose says "NIC rate x stated efficiency" in step 2, while the YAML omits the efficiency factor. Cosmetic.
4. Minor: the 91.8% figure has no counterpart GB/s value in the chapter; only 354.20 (88.6%) is derivable.
