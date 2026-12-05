# Fact-check, Chapter 11, sources 1101-1153 (round 2, reviewer A)

Method: every sentence of `docs/11_interconnect.md` citing a source from 1101 to 1153 was compared with the ledger (`research/claims_11.md`, including D01 to D21) and the live source, re-opened on 2026-12-04. PDFs and pages were downloaded and text-matched. The three Broadcom pages (1121, 1125, 1147) render client-side, so they were read through a page-extraction tool. The Meta SIGCOMM paper (1127) was read from Meta's own copy of the paper, because the ACM URL returned 403.

All 63 round-1 items were checked against the text. The round-1 mismatches for 1101 to 1153 are corrected in the chapter: Tomahawk 6 attribution, NVLS removal, "preliminary" tied to 1102, 1102 added to the Vera Rubin row, HPN estimate wording (see item 4 below), queue-pair scaling, TPU v4 E4, "ignores contention" marked as my reading, "with Scale-Up Ethernet", "you need alternatives", and the 1141/1143 pruning.

Recomputed with Python and correct:
- Worked example: factors 1.750 and 1.998; algbw 275.1 and 177.3 GB/s; t = 0.058 and 0.090 s at 16 GB, 0.509 and 0.790 s at 140 GB; ratio 1.552.
- Phase check: 2 x 127/128 x 17.5 / 50 = 0.695 s, with 140/8 = 17.5.
- Latency terms: ring 20.46 ms, halving-doubling 0.2 ms, 5.64 microseconds for 1 MB.
- Azure shares of the 400 GB/s ceiling: 88.55, 90.3 and 91.8 per cent; 330 is 82.5 per cent and 360 is 90 per cent.
- Llama 3: 42/419 = 10.0 per cent, 49/419 = 11.7 per cent, 148/419 = 35.3 per cent; the 1 per cent network share of wall-clock time is correct arithmetic.
- 20/132 = 15.2 per cent; 6.7, 6.0, 7.0, 18, 8 and 9 for the bandwidth ratios; 3.2 for DeepSeek; 525 GB/s; 7 x 153 = 1,071 and 7 x 144 = 1,008; 7 x 128 = 896; 144 x 72 = 10,368; k = 64 gives 65,536.
- Table 5 sums: the printed GPU percentages sum to 58.7 per cent, and the GPU counts sum to 268 (64.0 per cent).

Also confirmed against the live source: Table 5 categories (switch/cable is Network, NIC is Host, watchdog is Unknown); Azure Tables 1 and 2 (481.42 and the six multi-node values); NCCL-tests formulas, flags and the Makefile binary names (including `alltoall_perf`); DeepSeek 160/50 GB/s, 4 nodes, 20 of 132 SMs and "near-zero"; Meta E-ECMP 40 per cent, MMR 1.2 and TE 5 to 10 per cent; HPN 14.9, 59.3, 0.057 and 0.051 per cent; UALink FAQ (copper, a few metres, 1 to 2 years, load/store); 1157-related claims in 1109; AMD 36 x 400 Gbit/s per direction, 3.6 TB/s bidirectional and 600 GB/s over three NICs; Gaudi 3 21 + 3 x 200 GbE; Ironwood 6 x 200 GB/s bidirectional; AWS 2 TB/s; Quantum-X800 144 x 800G; ESUN dated 9 February 2026; UEC 1.1 with four profiles including Unified Local; EANTC trimming from 1000 to 206 bytes; SuperPOD eight NDR400 links; Spectrum-X 1.6x; NVLink Fusion 3.6 TB/s and 1,152; Register 72 and 576; Broadcom exec quote; UALink 115 members.

## Findings

1. **Table 11.2, AMD MI355X row, direction "not stated"; ledger C11-A (1114).** The MI355X brochure (1114) states "144 GB/s bidirectional bandwidth between each GPU", and its table gives 7 x 144 GB/s. The 1.01 TB/s figure therefore has a stated direction (bidirectional per pair). The white paper (1112) gives 153 GB/s links and 1.07 TB/s without a direction. Correction: say "144 GB/s per pair, bidirectional, in the brochure; direction not stated for 153 GB/s".

2. **Table 11.2, AMD MI300X row, "8, full mesh, no switch"; source 1113.** The datasheet says seven Infinity Fabric links "for full connectivity between eight GPUs in a ring" and a platform with eight accelerators on a UBB. It does not say "no switch". Seven links to seven peers imply a mesh, but that is an inference, not the source's wording. Correction: attribute or soften.

3. **Line 70, "so Helios is not a UALink system"; sources 1112, 1109.** The chapter's own premise is only that the sources do not show interoperability with UALink 1.0 silicon. AMD's white paper lists "UALink / UALoE" under supported technologies and attaches scale-out NICs over "UALink x8 @ 128 Gb/s". The conclusion is stronger than the evidence and omits AMD's own UALink wording. Correction: "Helios's scale-up fabric is UALoE; the sources do not show UALink 1.0 scale-up silicon in it".

4. **Line 210 (HPN failure estimate); ledger D04.** The sentence now reads "the paper estimates that a single training job would meet one to two crashes a month on a single-switch access design". The paper's sentence (section 2.3) says the estimate comes from the fleet failure rates and does not name a single-switch design. D04 records this, but the chapter still adds the design. The design is a plausible reading, because HPN replaces single-ToR with dual-ToR, but it is not the sentence's content. Correction: "at those rates" or mark it as my reading.

5. **Ledger rows left stale in place (round-1 corrections added as D rows, originals not corrected).**
   - C11-B22 still says "a single LLM training job meets 1-2 crashes", "the crash rate is Alibaba's statement for its previous single-ToR design" and grade E2. The chapter uses E4 and an estimate wording.
   - C11-B15 is graded E2 and omits the best-case and baseline qualifiers; the chapter uses E4.
   - C11-B24 limitation still says "ignores contention".
   - C11-A41 lacks the Scale-Up Ethernet condition.
   - C11-A53 still reads "alternatives to copper".
   - C11-B08 lacks the table inconsistency (only C07 and D07 carry it).
   Round-1 asked for correction in the text and the ledger, and the D rows contradict the rows they supersede. Correction: edit the rows in place or mark them superseded, and align B15 and B22 to E4.

6. **Ledger D19.** It says the `alltoall_perf` name was "inferred ... not read in the Makefile". The Makefile line `BIN_FILES := $(BIN_FILES_LIST:%=${DST_DIR}/%_perf...)` confirms it. This is conservative, not wrong. Likewise D02 says the "NVLS exceeds link rate" inference is the book's, whereas 1150 itself says NVLS gives higher bus bandwidth "due to NVLink SHARP". The chapter makes no such claim, so no chapter change is needed.

7. **Table 11.6, Quantum-X800 row, "144 x 72 = 10,368 hosts (derived)".** The datasheet (1140) states "up to 10,368 network interface cards" for a two-level fat tree. The figure is stated by the source, not only derived, and the unit is NICs, not hosts. Correction: "10,368 NICs, stated by the datasheet".

8. **Line 150 "Meta attributes the drop ... to the smaller batch per data-parallel group, not to the network".** The paper gives only the batch-size reason ("due to the lower batch size per DP group"). "Not to the network" is the book's contrast. Correction: end the sentence at "data-parallel group", or mark the contrast as mine.

9. **Bibliography entries, scope 1101 to 1153.**
   - 1120 (Intel paper) links to a reseller mirror (presidio.com), not to Intel.
   - 1141 and 1144 still end in `.md`. This was round-1 item 13d, rejected pending a canonical URL; the markdown renditions resolve but are not the canonical product pages.
   - Source numbers are non-contiguous (1103, 1104, 1107, 1116, 1126, 1142, 1143, 1146, 1148, 1149, 1152 are absent). This is left to `renumber_sources`.
   - Titles, authors, dates and venues of 1123, 1127 to 1135, 1136 to 1139, 1150 and 1151 are correct; the 1136 version date (10/12/2026) is read as 12 October.

## Not verifiable

- 1127: the ACM copy returned 403. Figures were verified in Meta's own copy of the paper, assumed identical.
- 1121, 1125 and 1147: the live HTML carries no body text, so they were read through the page-extraction tool. That tool's summaries (not raw HTML) confirmed the quoted sentences.
- 1136: a 2,200,000-character specification. Only the profile statement (four UET profiles: Unified Local, AI Base, AI Full, HPC) and the Unified Local text were checked, not the whole.
- 1139: the page gives no date; "2026" rests on the title and footer.
- 1167 (outside this reviewer's range): D14 notes that whether 1167 names GB200 NVL72 is unestablished. The chapter no longer depends on it.

MISMATCHES: 9; UNVERIFIED: 5
