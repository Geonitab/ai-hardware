# Open issues from the writer: Chapter 11, Interconnect (revision 1)

## Figures the lead should check first
1. **Llama 3 Table 5 rows.** The chapter no longer states the 268 total or the 58.7 per cent; it says the printed table is internally inconsistent (148 faulty-GPU interruptions are 35.3 per cent of 419, 30.1 per cent printed) and uses counts. The four unnamed GPU rows (19, 17, 6, 6) are recorded only in `open_issues_11.md` (slice B) and in the fact-check; a re-read of arXiv 2407.21783 v3 would settle which of 148 and 30.1 is the misprint (ledger C11-D07).
2. **MegaScale ablation.** The critic recalls that MegaScale's paper attributes MFU gains to specific optimisations including network tuning; the ledger holds only the headline 55.2 per cent. The chapter says only that no source transcribed splits the remainder by cause. A re-read of the MegaScale ablation could add a decomposition; if so, proposition 4 should be revisited.
3. **0.45 TB/s Rubin scale-out.** The NVL72 page prints 0.45 TB/s per GPU, bidirectional (32.4 TB/s per rack); one ConnectX-9 at 1.6 Tb/s is 0.4 TB/s bidirectional. The chapter says the figure is the page's and is not reconciled.
4. **GB200 NIC.** The ratio of 18 uses the 400 Gb/s NIC of the DGX page; with an 800 Gb/s adapter it would be 9 (derived). Which a shipped rack uses is not verified.
5. **Equal-cost assumption for the 1 per cent network share of wall-clock** (C11-D20) is the writer's derivation with a stated assumption; the lead may prefer to cut it.
6. **Chips Act and Chapter 20 territory.** The Chips Act paragraph and source 1193 were cut; Chapter 20 should carry the Annex I and pilot-line finding (integrated photonics in the virtual design platform; silicon photonics among pilot-line functionalities, confirmed by fact-check B in the Publications Office text) if it wants it.
7. **1167 and GB200.** Whether the audited MLPerf results table names GB200 NVL72 was not read; Table 11.2 grades the row E3 for the specification and E4 for the submitter statements.

## Left out or cut in revision 1
- Hardware rows Tomahawk 5, Jericho4, ConnectX-7, SN5600 (sources 1148, 1149, 1142, 1143): the argument did not use them.
- The 7.8 interruptions a day, 3.1 hours and 19-minute budget, and the 2.6 spares: Chapter 13 and 23 territory; the acceptance defaults no longer depend on them.
- LPO MSA sentence (source 1182) and the P802.3dj objectives detail beyond the ballot.
- NVIDIA's NVLS claim: removed; the chapter records only the NCCL-tests assumption and labels the NVLS reading as the book's inference.
- Megatron-LM bisection figures (892 GB/s, 12.9 TB/s): cut for length.
- Revision count of the UEC specification: the inference was removed because the content of the revisions was not read.

## Language and form
- Grades: builder-reported figures in peer-reviewed papers are E4 in the chapter, as the utilisation section explains; the ledger grades several E2, except TPU v4, now E4 in both.
- Identifiers: TKL-NR-1101 and TKL-HM-1101 are kept as the ledger targets of the fabric requirements (the pattern of Chapter 10); the acceptance artefact `fabric-acceptance` has no identifier of its own because the reserved formats include no acceptance record.
- Uncited bibliography entries removed from `bibliography_11.md`: 1103, 1104, 1107, 1116, 1142, 1143, 1146, 1148, 1149, 1154, 1159, 1182, 1183, 1193.
- Length: see the lead's count; the writer's count of prose with citations stripped is about 6,500 words, including the figure caption and the italic box lines.
