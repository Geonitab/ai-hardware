# Response to critic round 3 and fact-check round 3, Chapter 5

Date: 2026-12-04. Revised file: `docs/05_tpus_and_custom_asics.md`. Prose count 6,887 words by the scratchpad script `wc5.py` (tables, code, HTML comments, images, citations and everything from `## Sources` excluded; it reproduced the critic's 6,791 on the unedited file). Ceiling 6,900. The engine was not run (not installed). No em-dashes in the chapter.

## Substantive objections

1. **Proposition 7 (accepted).** Baseline set defined: p4d, g5 and, where priced, p5. Inf2 premiums 10%, 25%, 50% (Stockholm, Ireland, Frankfurt) exceed the set by 2 to 4 points, 13 (g5) to 17 (p4d) and 25 points; so the 10-point test is met in two of three regions. Proposition 7 and Table 5.9 row 7 are restated: Inf2 carries a larger premium than same-era GPU instances in two of three regions; Google's 10% and 30% lie within 5 points of the AWS GPU range of 6% to 25% (a comparison across providers, stated). The falsifier is now on this restated finding (Inf2 no longer more than 10 points above in two regions; a Google premium above 35% in two regions; the Trainium and purchase conditions kept). The 10 points is justified as more than twice the widest spread (4 points) among the GPU families in one region. Answer in brief, Europe section, Hansa paragraph and Summary aligned; "Frankfurt the exception" and "mostly like" removed. Script check in Appendix A.5.1 prints the excesses.
2. **Purchase-model factor (accepted).** Stated as 1.0 to 2.4 (H100 Capacity Block 1.15, B200 1.00, Ironwood commitment 2.2, Trainium3 Capacity Block 2.4); "arithmetic" paragraph, Proposition 3 and Summary restricted to the two parts with a large discount; the GPU parts move no more than the 15% between H100 and B200.
3. **Qualcomm and Anthropic labels (accepted; searched).** "No delivered predecessor in the sources opened" with the finding that Qualcomm's card-class Cloud AI 100 was offered on AWS dl2q.24xlarge from 15 November 2023 (Oregon, Frankfurt), new source 560 (relayed by the fetch tool). The rule now requires a predecessor "of the same class and scale"; AI200 is rack-scale with a target and no contract or milestone, so *speculation* stands, with the reason in the table. Anthropic's *expected* label now states its basis (TPU and Trainium capacity of the same kind already in service, Project Rainier among it). Other Cloud AI 100 deployments were not searched (open issue R4-1).

## Fact-check

R1 reworded (192 GB is the Blackwell column; Blackwell Ultra 288 GB). R2 Trainium3 144 GiB = 154.6 GB, 273 sequences in both rows, the YAML, the Appendix note and the unit conflict stated; Table 5.3 shows "144 GB as AWS prints it (Neuron: 144 GiB)". R3 FP8 4,614 on three sources, bf16 2,307 on the docs page only. R4 v5p FP8 459 equal to bf16, called emulated by the April blog. R5 Huawei: 144 GB and 4 TB/s for 950DT only, 950PR capacity not stated; 950PR *speculation*, 950DT *expected* on the 17 September 2026 SuperPoD statement (the author may prefer to keep *speculation*; the book's rule gives *expected*). R6 140 kW dropped. R7 313. R8 "two compute dies per chip ... against one logical core (MegaCore)". R9 provisional notes removed, entries 553 to 560 sorted, `open_issues_05.md` R3-1 and `source_aliases.md` updated, ledger rows 05c-18, 05c-19 and 05c-20 retired.

## Minor

1 "about six times (6.4), a ratio of two lines, not a share". 2 Answer: "Not shown, and not testable on the record". 3 "Comparisons are made only within a block". 4 Proposition 2 falsifier: sparse-equivalent would show the Ironwood step unsupported, dense would make it supported without condition. 5 The 20% is stated as the book's arbitrary choice, the smallest gain counted as justifying a separate design, set below NVIDIA's 30% Hopper operand-delivery figure; the propositions paragraph says 1, 6 and 8 cannot fail on the present record and that the falsifier column names the record that would test each. 6 T5: "shown in one respect ... risk not measured here" (What this means, Summary). 7 half reading's peak step equals the per-die step (2.51), the per-die bandwidth step is 1.33. 8 as 2. 9 as 3.

## Cuts to stay under the ceiling

Broadcom top-five concentration and "greater demands" sentences, the NVIDIA-margin sentence in the counter-position, the Meta PCIe defect, the NVIDIA tensor-core sentence in the independent-evidence paragraph, the Alphabet customer-data-centre sentence in the eighth-generation section (it stays in Table 5.6 and the Hansa paragraph), two closing sentences of "What this means" and a clause in the T0 remark.

## Open

R4-1 to R4-7 in `open_issues_05.md`. R4-7: running `integrate_refs.py --help` executed the integration and added 182 entries to `docs/29_references.md`; the revert was refused by the permission system and left for the caller.
