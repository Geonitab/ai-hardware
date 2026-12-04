# Round 3 review, Chapter 11 (IT architect)

Blocks (python3 -I, scratch in scratchpad): chapter python, 3 YAML; appendix python, 1 YAML. All parse and run; no duplicate keys (strict loader). Outputs match Table 11.4 and the appendix.

Recomputed (all MATCH): factors 1.750/1.998; algbw 275.1/177.3; t 0.058, 0.509, 0.090, 0.790 s; ratio 1.55; hierarchical 0.69 s; latency 20.46/0.20 ms; 1 MB term 5.6 us; 9x (450/50); 6.7, 6.0, 7.0, 18, 9; 3.3x (3 TB/s / 0.9); 3.9x (16.12/4.14); 17.6 = 65.3-47.7 = 5.6+6.2+1.7+1.1+3.0; 6.2 = 2.2+2.5+1.5; 42/419 = 10.0%, 49/419 = 11.7%; 330/400 = 82.5%; 88.6% = 354.20/400. Not recomputable from chapter inputs: 91.8% (source 1150 only).

Findings
- R3-1 (low, MISMATCH with log): revision log R2-2c says LU to GAP made dotted. The .mmd has no LU-GAP edge and the PNG matches the .mmd. Harmless (the unsupported arrow is gone); correct the log, or add the dotted edge and re-render.
- R3-2 (nit): chapter YAML failure cases `switch`; appendix `switch_port`. Align.
- R3-3 (nit): appendix uses `-b 8`, chapter `-b 1M`; documented in note_flags, acceptable.
- R3-4 (nit): EXAMPLE_ORGANISATIONS.md lists only chapters 21, 22, 24, 25 as users; Chapter 11 profiles agree in content (Nordvik platform/cloud/EuroHPC, Hansa W1 cluster plus German colocation). TKL-NR-1101 and TKL-HM-1101 follow the TKL-NR-NNSS pattern (NN=11); no AIDR used.

Diagram: classes only geon-primary/accent/highlight/muted (guide-conformant); no emojis, British text; labels agree with prose (42 of 419, 6.2 of 17.6, "if small"). PNG current with .mmd.

Appendix versions agree with in-chapter artefacts and numbers. Sources 1129 and 1131 are cited in the appendix and the chapter.

Verdict: no blocking issues.
