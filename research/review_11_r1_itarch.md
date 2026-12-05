# Review of Chapter 11 (Interconnect), round 1: IT architecture

Scope: `docs/11_interconnect.md`, `research/appendix_a_11.md`, `research/tools_11.md`, `docs/images/diagram_11_interconnect.mmd`. The chapter was not edited. Scratch scripts are under `/tmp/claude-0/s/091632450505/scratchpad/`.

## A. Artefacts

All five blocks in the chapter were extracted and run with `python3 -I`. The Python helper runs and prints 0.509 s, 0.790 s and ring and halving-doubling latency terms of 20.5 ms and 0.2 ms. The three YAML blocks (`fabric-acceptance`, TKL-NR-1101, TKL-HM-1101) parse with a duplicate-key-detecting loader and have no duplicate keys. The appendix Python and both appendix YAML blocks also run and parse. The helper is 26 lines, as `tools_11.md` says. Identifiers TKL-NR-1101 and TKL-HM-1101 follow TKL-{NR,HM}-NNSS with NN = 11, SS = 01. They are unique in the book: Chapter 10 uses TKL-xx-1001, and there are no AIDR, HWD or SRD identifiers in Chapter 11. The artefact `fabric-acceptance` has no identifier, which `research/open_issues_11_writer.md` records as intended. No block contains attack tooling.

1. **The figure PNG is missing.** `docs/images/` holds `diagram_11_interconnect.mmd` but no `diagram_11_interconnect.png`, which line 9 references. Fix: run `bookengine run check_mermaid_diagrams --write-missing` and commit the PNG (after the diagram fixes in C).
2. **Prose pass thresholds and the YAML differ in one place.** The YAML has `alltoall.pass: busbw >= 0.80 * supplier demonstrated figure`, but the prose "Defaults to adapt" gives no 0.80 and says all-to-all has no public anchor. The prose also lacks the 5-minute recovery wording that the YAML carries, but those two agree in value (300 s). Fix: add "0.80 of the supplier's demonstrated figure (the book's proposal)" to the prose defaults.
3. **The `fabric-acceptance` artefact is not yet something a buyer can run as written.**
   - `tool: nccl-tests, all-to-all test` is not an executable name. The nccl-tests binary is `alltoall_perf` (the others are `all_reduce_perf`, `all_gather_perf` and so on). Fix: `tool: nccl-tests alltoall_perf`.
   - Sizes such as `1MiB` and `16GiB` are not nccl-tests syntax, which takes `-b 1M -e 16G -f 2`. The multi-node scales also need a launcher, `mpirun` or `srun`, with `-g` GPUs per process. Fix: add a `command_template` per test, for example `mpirun ... all_reduce_perf -b 1M -e 16G -f 2 -g 1 -n 20 -w 5 -c 1`. Add one line stating that `-c 1` (correctness check) and a warm-up are required.
   - `spread <= 0.05` is undefined. Fix: write `(max-min)/median of busbw over 5 runs <= 0.05`.
   - The short YAML omits `oversubscription` and `topology`, which the appendix version has. Oversubscription is the number a buyer most needs to contract (Table 11.7 shows Meta's 1:7). Fix: add `oversubscription: null  # state per tier` to the chapter version, with a step in the guide to check it against the order.
   - `nic_gbps: 400` is per NIC in Gb/s, while the pass formula yields GB/s and `scale_up_gbs_per_gpu` is GB/s per GPU. The formula is correct, 0.85 × 8 × 400 / 8 = 340 GB/s. Fix: add the units to the comment, `# Gb/s per NIC`.
   - The 85 per cent threshold is derived from a measurement made with a specific NCCL version and algorithm. Fix: record `nccl_version` and `NCCL_ALGO` (or "default") in the artefact, so results are comparable.
4. **Nordvik statement conflicts with `docs/EXAMPLE_ORGANISATIONS.md` and with Chapter 10.** The chapter says "the scale-up domain that matters is that of the node it buys". The profile says Nordvik has no data centre and runs on a regional shared-services platform and a public cloud contract, and Chapter 10 says the platform operator and not Nordvik chooses the accelerator. Fix: "the node the platform operator provides, taken here as one 8-accelerator node, and Nordvik's lever is to ask the operator to state the domain and to contract for it". Keep TKL-NR-1101 as the record of that request. Hansa statements (research cluster for W1 by actuarial research and Group Quantitative Research, German colocation estate, DORA and third-party risk) agree with the profile.

## B. Arithmetic: recomputed from the chapter's inputs

| # | Item | Result | Status |
|---|---|---|---|
| 1 | Table 11.1 Rubin 3 / 0.45 | 6.67, printed 6.7 | MATCH |
| 2 | MI455X 3.6 / 0.6 | 6.0 | MATCH |
| 3 | Gaudi 3 4.2 / 0.6 Tb/s (21 × 200 and 3 × 200 GbE) | 7.0 | MATCH |
| 4 | GB200 900 / 50 GB/s (1.8 TB/s / 0.1 TB/s) | 18.0 on both conventions | MATCH, but see 5 |
| 5 | Rubin 3.6 TB/s alternative | 8.0 | MATCH |
| 6 | DeepSeek 160 / 50 | 3.2 | MATCH |
| 7 | Llama 3 weights 405e9 × 2 B / 80 GB; FP8 | 810 GB, 10.1 GPUs (so 11); 405 GB, 5.06 (so 6) | MATCH |
| 8 | MI300X 7 × 128; MI355X 7 × 144 and 7 × 153 | 896; 1,008 (1.01 TB/s); 1,071 (1.07 TB/s) | MATCH |
| 9 | DeepSeek 20 / 132 SMs | 15.15 per cent, printed 15.2 | MATCH |
| 10 | All-reduce factor n = 8 and n = 1,024 | 1.750; 1.998 | MATCH |
| 11 | algbw 481.42 / 1.75; 354.20 / 1.998 | 275.1; 177.27 (printed 177.3) | MATCH |
| 12 | t = 140 / algbw | 0.509 s; 0.790 s (0.7897) | MATCH |
| 13 | Ratio 0.790 / 0.509 | 1.55 | MATCH |
| 14 | Ring latency 2 × 1,023 × 10 µs; halving-doubling 2 lg 1,024 × 10 µs | 20.46 ms; 0.20 ms | MATCH |
| 15 | Bandwidth term of 1 MB at 354.2 GB/s × 1.998 | 5.64 µs | MATCH |
| 16 | Hierarchical 2 × (127/128) × 17.5 / 50 | 0.695 s, printed 0.69; 12.3 per cent below 0.79 | MATCH |
| 17 | Multi-node share of the 400 GB/s ceiling, "89 to 92 per cent" | 354.20 / 400 = 88.6 per cent; 92 per cent would need 368 GB/s, which is not in the chapter | MISMATCH, see 6 |
| 18 | Llama 3: 466 = 47 + 419; 42 = 35 + 7; 42 / 419 | 466; 42; 10.02 per cent | MATCH |
| 19 | 148 / 419; GPU rows 268 / 419 | 35.3 per cent; 63.96 per cent (64.0). The 268 total needs six GPU rows, only two of which are listed in the chapter | MATCH (inputs partly uncited, see 8) |
| 20 | 419 / 54; 24 h / 7.76 | 7.76 per day; 3.09 h | MATCH |
| 21 | 10 per cent × 54 d × 1,440 min / 419 | 18.56 min, printed "about 19" | MATCH |
| 22 | 42 × 1,024 / 16,384 | 2.625, printed 2.6 | MATCH |
| 23 | Fat tree k³/4 at k = 64 | 65,536 | MATCH |
| 24 | Quantum-X800 two tiers 144 × 72 | 10,368 (above 10,000) | MATCH |
| 25 | SN5600 64 × 800 Gb/s; Q3400 144 × 800 Gb/s | 51.2 Tb/s; 115.2 Tb/s | MATCH |
| 26 | Meta Clos 3,072 × 8 pods | 24,576 ("24K") | MATCH |
| 27 | Megatron 163 / 312 | 52.2 per cent | MATCH |
| 28 | UEC 1.0 (June 2025) to 1.1 (October 2026) | 16 months; four revisions after 1.0 (1.0.1, 1.0.2, 1.0.3, 1.1) | MATCH |
| 29 | Spectrum-X Photonics 128 × 800 and 512 × 800 | 102.4 and 409.6 Tb/s ("100" and "400") | MATCH |
| 30 | ConnectX-7 400G "saturates a x16 slot (derived)" | PCIe Gen5 x16 is about 63 GB/s per direction; 400G needs 50 GB/s, about 79 per cent | MISMATCH (wording), see 7 |

Findings from the arithmetic and conventions:

5. **Table 11.1 caption and the GB200 row.** The caption says "same direction convention", but the GB200 row sets a bidirectional 1.8 TB/s against a per-direction 50 GB/s. Read naively, the columns give 36, not 18. The prose resolves it by halving the scale-up figure. Fix: in the Direction cell write "scale-up bidirectional (read), NIC per direction; ratio taken per direction (900 / 50)", and change the caption to "same vendor; direction convention stated per row".
6. **"89 to 92 per cent" (Ceiling bullet and the YAML `anchor`).** The only multi-node figure in the chapter is 354.20 GB/s, which is 88.6 per cent, so "89" is a rounding up and "92" has no input. The 92 may come from another row in source 1150 that the chapter does not give. Fix: either state the second figure (for example "a second multi-node row at about 368 GB/s") or write "about 89 per cent (354.20 of 400 GB/s)". Do the same in the YAML anchor and in "Defaults to adapt".
7. **ConnectX-7 limitation.** "One 400G port saturates a x16 slot" is imprecise. Fix: "uses about four fifths of the roughly 63 GB/s per direction of a Gen5 x16 slot (derived, before protocol overhead)".
8. **Inputs neither cited nor marked as assumptions.**
   - The 0.45 TB/s Rubin scale-out figure is shown as sourced to 1105. One ConnectX-9 at 1.6 Tb/s is 0.4 TB/s bidirectional, so 0.45 needs its source statement in the ledger (or an explanation).
   - The Llama 3 table rows other than the five named (the six GPU rows that sum to 268) are only partly listed, so a reader cannot reproduce 268 and 64.0 per cent. Fix: list the six GPU rows (148, 72, 19, 17, 6, 6, as read from Table 5 of source 1123; confirm against the paper), or cite the sum as "the book's sum".
   - "More than 90 per cent effective time" and "about 78 per cent" are cited; the 10 per cent loss budget is the book's derivation and is labelled as such.
   - The Llama 3 snapshot supports the 2.6 spares only as an interruption count. A switch or cable fault may not need a spare, and the count does not scale linearly with GPUs for switch ports. The text says "derived; other hardware and fabrics differ", which is sufficient, but "spares" in the YAML (`spares_basis`) should say "interruptions as a proxy for part failures".
9. **The worked example's "upper bound on exposed time" is conditional and the chapter does not say so.** The text (Overlap bullet and the Summary) calls 0.51 s and 0.79 s an upper bound on exposed time. That holds only if (a) bus bandwidth at 140 GB is not lower than the 16 GB value, (b) no better algorithm is used, and (c) the full gradient is all-reduced on every rank. The chapter itself says (a) is an extrapolation and (c) is not how a 70B model is trained. Also, a 140 GB message cannot be allocated on the 80 GB H100 that the measurement ran on (nccl-tests needs send and receive buffers), so the S = 140 GB case could not be run on that hardware. Fix: write "an estimate of unoverlapped time at the measured bus bandwidth, and an upper bound on exposed time only if bus bandwidth does not fall at larger messages", and either note that 140 GB exceeds the 80 GB of the GPU or use a size that fits, with the 16 GB measured size as a second row (t = 16 / algbw, 0.058 s and 0.090 s).
10. **Algbw and busbw conventions.** Applied correctly: busbw is what is measured, algbw = busbw / factor, t = S / algbw, and the same factor applies for n = 8 and n = 1,024. Two things to say. First, the ratio of 1.55 compares an 8-rank to a 1,024-rank all-reduce and is not a like-for-like cost of "leaving the domain"; it reflects both the extra ranks and the lower busbw. Second, the in-node figure of 481 GB/s exceeds the per-GPU NVLink4 one-direction rate times a ring factor, which the chapter handles by naming NVLS. Fix: add "the ratio mixes rank count and fabric" to the sentence after Table 11.4.
11. **Proposition 2 is contradicted by the chapter's own DeepSeek example.** "Tensor and expert parallelism stay inside it (the domain)" (proposition 2, Figure 11.1, Summary) is not what DeepSeek-V3 did: its expert all-to-all crosses nodes over InfiniBand, with each token limited to 4 nodes. Fix: "tensor parallelism stays inside it; expert parallelism stays inside it where the domain is large enough, and otherwise crosses the network at a cost (DeepSeek-V3)", and apply the same to the diagram (C2).

## C. Diagram `docs/images/diagram_11_interconnect.mmd`

Count: 9 boxes (TP, EP, SU, CU, DP, PP, SO, CG, OP) and 2 subgraphs, so within 10 and the hard limit of 12. Labels are at most 7 words and 45 characters (the longest, "Optics: pluggable, linear, co-packaged", is 38 characters). All four classes used (`geon-primary`, `geon-accent`, `geon-muted`, `geon-highlight`) exist. One level of subgraph.

1. **Direction and layout.** It is `flowchart LR`; the guide requires `flowchart TB` (readability check, "no long left-to-right chain, at most three boxes side by side"). Four boxes per subgraph stacked within two side-by-side subgraphs and a ninth box is a risk for the 1.8 : 1 width limit. Fix: change to `TB` and run `validate_diagram_readability` after rendering.
2. **Edge label.** `6 to 18 times the bandwidth` is five words; edge labels must be one or two words, and the guide asks for no edge labels unless essential. Fix: label `6 to 18 ×` or move it to the caption, and add to the caption "peak datasheet bandwidth per accelerator, same vendor".
3. **States what the prose does not (or states it flatter).**
   - `Expert parallelism: all-to-all` inside the scale-up domain contradicts the DeepSeek-V3 example (B11).
   - `Copper reach bounds the domain` is stated as fact, but the chapter says no vendor states a copper reach in metres and the claim rests on analyst and vendor statements. Fix: "Copper reach (vendor claim)" or drop the box.
   - The edges `OP -.-> CG` (optics to hashing and congestion) are not argued in the chapter, where congestion is a routing, flow-count and topology matter and optics enter only through link flaps. Fix: remove `OP -.-> CG`, or connect OP to `SO` only.
   - `NVLink, ICI, UALoE, NeuronLink` is accurate (Table 11.2 and the owners paragraph), but Infinity Fabric is the AMD scale-up fabric and UALoE its Ethernet carriage. Fix: "NVLink, ICI, Infinity Fabric, NeuronLink".
4. The caption says scale-up carries "tensor and expert parallelism"; align with B11.

## D. Other consistency notes

12. The Summary says the 140 GB all-reduce "takes 0.51 s on one NVLink node and 0.79 s across 1,024 GPUs, an upper bound on exposed time and not a step time". Apply fix B9 there too.
13. The chapter states that Alice Recoque and LUMI-AI facts are *expected* on operators' schedules; labels are present. The spot-check of future statements found each labelled (*observable*, *expected*, *speculation*), except "the evidence does not confirm" for Alice Recoque installation in 2026 (a neutral statement, acceptable).
14. The Sources list (85 entries, numbered 1 to 85) cites each source once, but numbering of source IDs 1101 to 1198 skips values (for example 1103, 1104, 1107, 1116, 1126, 1146, 1152, 1154, 1159 to 1161, 1163, 1164, 1166, 1183). This is expected if those are used by other chapters; run `bookengine run renumber_sources --check` before merge to confirm it does not apply to this book's rule.
15. Links to source 1131 (nccl-tests performance) are the anchor for all busbw factors. The factor table matches that document for all-reduce (2(n-1)/n) and for reduce-scatter, all-gather and all-to-all ((n-1)/n).

## Summary

No parse errors and no duplicated keys. Of 30 recomputed numbers, 28 match; the two mismatches are the "89 to 92 per cent" ceiling range (item 6) and the "saturates a x16 slot" wording (item 7). The substantive issues are the unqualified "upper bound" claim with a 140 GB message that exceeds the 80 GB GPU (item 9), the contradiction between proposition 2 and the DeepSeek example (item 11), the Nordvik "node it buys" statement (item 4), the missing PNG (item 1), and the diagram's direction, edge label and unsupported claims (section C).
