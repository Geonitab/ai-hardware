# Fact-check round 2, Chapter 11, sources 1154 to 1199 (reviewer B, 2026-12-04)

Scope: every sentence of `docs/11_interconnect.md` citing sources 1154-1199, ledger rows C11-D10 to D17 (and rows for 1156, 1157), and the five round-1 corrections. All live pages and PDFs re-opened this session (curl, pdftotext). Only discrepancies are listed.

## Round-1 corrections confirmed in text and ledger

- MegaScale: chapter line 169 and C11-C25/D10 now separate the 100+ restarts (Section 6.2, Fig. 11) and the 90% fault-handling figure from the Section 4 "over 90% effective training time rate". Corrected, subject to finding 5.
- Table 11.2 GB200 row: E3 (1101, 1185) plus E4 (1168); no E1 on 1168. Line 206 grades the RoCE statements E4. Corrected. E1 only on line 163 (1167, 10,240 accelerators, 24 organisations, 153 systems, 250 results confirmed).
- BXI v3 (line 250) and "is to use" (line 247): match NET4EXA (taped-out, third-party part, Bull-specified configuration, FPGA NIC, future tense) and the EuroHPC release. Corrected; D15 added.
- Nokia date (line 252): the release body carries "28 February 2025 Espoo, Finland"; bibliography parenthesis removed. Corrected; D16.
- Broadcom units (line 237): both "400G equivalent port device hours" and "link hours" are in the release; "explicitly trying to cause failures" is in The Next Platform. Corrected; D17.
- Ledger rows for 1156 (D11), 1157 (D12), Lambda caveats (D13) now exist. Sources list equals the cited set (checked programmatically, no anchor mismatches).

## Findings

1. **Line 233 and ledger C11-D12 (UALink 3.0 post, 1157). Introduced by the round-1 fix.** The chapter says the post "lists optical interconnects among its focus areas; it does not link the two and says the industry 'will need years' before those capabilities reach the market", and labels the 'years' as expected on the consortium's authority. The live post (2 Sept 2026) says: "work is already underway to scope the UALink 3.0 Specification. Our main focus areas include: 400G Data-Rate with Optics Support ... Optical Interconnects ...". So optics is a stated focus area of the 3.0 scoping, twice, and the first area is titled "with Optics Support"; "does not link the two" is not supported. The "years" sentence is the introduction's general remark: "It's anticipating what system designers, silicon providers, cloud operators ... will need years before those capabilities reach the market." It is about anticipating needs years ahead of the market, not a statement that UALink optics will take years, and it carries no timeline for 3.0. Correction: state that the post names 400G with optics support and optical interconnects among the main focus areas of the 3.0 scoping, gives no date and no timeline, and delete the "years" quotation and its *expected* label. Ledger D12 repeats "does not place optics inside 3.0" and "says the industry will need years": correct both.

2. **Bibliography 1178 (`research/bibliography_11.md`, line 56). Title.** Entry reads *Co-packaged optics* (IEEE Spectrum, 25 March 2025). The article at spectrum.ieee.org/co-packaged-optics is headlined "A Crucial Optical Technology Has Finally Arrived" (page title "Nvidia Unveils Game-Changing Optical Network Switch"), by Samuel K. Moore, 25 Mar 2025. The Buck quote (10 percent, 40 MW) is in it. Correct the title in the entry and in the Sources list (line 446 area).

3. **Ledger C11-C25.** Cross-reference "see C11-D12" is stale: the MegaScale correction is C11-D10 (D12 is the UALink post).

4. **Line 70 (UALink 31 Aug post, 1156).** "announced demonstrations of controller IP at an event, not products" fits Cadence only. Synopsys is to show "UALink 2.0 technology featuring 200G-per-lane electrical signaling over long-reach electrical links", not controller IP. Reword to "demonstrations of controller IP and electrical signalling technology". Dates (31 Aug, AI Infra Summit 15-17 Sept 2026) match.

5. **Line 169 (MegaScale, 1165).** "its effective-time figure above 90 per cent is a design outcome, not a measurement of that run" asserts more than the paper shows. Section 4 says the system "can catch up ... within 15 minutes from the latest checkpoints, maintaining over 90% effective training time rate", defined as iterations times iteration time over total training time. The paper does not say whether this was measured or on which run. Correction: "stated in Section 4 for its recovery procedure and not tied by the paper to that run".

6. **Ledger orphans (note).** Rows C11-A47 (1154), C11-A54 (1159), C11-C50 (1182), C11-C51 (1183) and C11-C63 (1193) belong to sources dropped from the chapter. Harmless, but mark them dropped.

## Unverified

- IEEE P802.3dj final approval: the chapter hedges correctly; the 17 Aug 2026 reflector message confirms closure on 15 Aug 2026, 86% approval against 75% required (117 approve, 18 disapprove, 3 abstain), 185 comments pending. No later status found.
- Whether 1167 (MLCommons results release) names GB200 NVL72: not found in the page text read. The chapter does not claim it (writer's open issue 7).
- The anchors `29_references.md#source-1155` and so on do not yet exist: `docs/29_references.md` holds none of the entries 1154-1199 (they are in `research/bibliography_11.md`). Integration is pending, so link targets could not be checked.

Everything else in scope matched the live sources: PaLM 6,144 chips, 46.2% and 57.8%; MegaScale 55.2% against 41.2% on 12,288 GPUs, 1.34x; the MLPerf, NVIDIA 1.38 min, 97% and Azure lines; CPO figures (3.5x, 63x, 10x, 64x, 5x, availability wording) and dates; StorageReview 15 Aug 2026 with the five vendors; Lambda (17 Nov 2026, microbenchmark, modelled 10,368/658 kW, serviceability); SemiAnalysis 20 kW quote; NVIDIA cable cartridge; IEEE 802.3df (16 Feb 2024) and 802.3dj objectives; JUPITER, LEONARDO, LUMI, LUMI-AI (second half of 2027), Alice Recoque (400/800 Gb/s, installation to start in 2026); EuroHPC 19 and 13; NVIDIA "over 90%" and the three named sites; Bull "fully European"; ST PIC100; Nokia/NVIDIA USD 1 billion and "explore"; AMD 260 TB/s, 31 TB, single hop, 18 stations. Derived: 35+7 = 42; 42/419 = 10.0%; 49/419 = 11.7%; 148/419 = 35.3%; 10% x 10.0% = 1.0%; 260/72 = 3.61 TB/s.

MISMATCHES: 6; UNVERIFIED: 3
