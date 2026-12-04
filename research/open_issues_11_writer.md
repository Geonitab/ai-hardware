# Open issues from the writer: Chapter 11, Interconnect (revision 1)

## Figures the lead should check first
1. **Llama 3 Table 5 rows.** The chapter no longer states the 268 total or the 58.7 per cent; it says the printed table is internally inconsistent (148 faulty-GPU interruptions are 35.3 per cent of 419, 30.1 per cent printed) and uses counts. The four unnamed GPU rows (19, 17, 6, 6) are recorded only in `open_issues_11.md` (slice B) and in the fact-check; a re-read of arXiv 2407.21783 v3 would settle which of 148 and 30.1 is the misprint (ledger C11-D07).
2. **MegaScale ablation.** RESOLVED in revision 2: read in arXiv 2402.15627 v1 (Section 6.1, Table 3), ledger rows C11-E01 and E02, carried into Table 11.5, the utilisation section and proposition 4.
3. **0.45 TB/s Rubin scale-out.** The NVL72 page prints 0.45 TB/s per GPU, bidirectional (32.4 TB/s per rack); one ConnectX-9 at 1.6 Tb/s is 0.4 TB/s bidirectional. The chapter says the figure is the page's and is not reconciled.
4. **GB200 NIC.** The ratio of 18 uses the 400 Gb/s NIC of the DGX page; with an 800 Gb/s adapter it would be 9 (derived). Which a shipped rack uses is not verified.
5. **Equal-cost assumption for the 1 per cent network share of wall-clock** (C11-D20): CUT in revision 2.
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

# Revision 2 additions
- **Bibliography URLs not replaced (could not verify a canonical page through the proxy in this session).** 1141 (NVIDIA ConnectX) keeps its `.md` rendition: the canonical page returns HTTP 200 but its static HTML carries no 800 Gb/s or 1.6 Tb/s text, so the quoted figures could not be confirmed there. 1120 (Intel Gaudi 3 paper) keeps the Presidio mirror: Intel's own copy (cdrdv2-public.intel.com/817486) is V1 Rev. 3 of July 2025, not the cited V1 Rev. 2 of March 2025; the lead may re-cite Rev. 3 after re-reading the networking section. 1144 was changed to the canonical page (the 1.6x sentence verified).
- **Source 1173 removed** (NVIDIA Silicon Photonics product page): the sentence on CPO availability slips was cut for length; the bibliography fragment, the Sources list and ledger row C11-C39 are marked accordingly.
- **P802.3dj (1180, 1181) kept** because the 1.0 m twinaxial objective is the only copper reach in metres in the evidence; it is a standards objective, not a vendor reach.
- **Chapter order and anchors.** `docs/29_references.md` still holds none of the entries 1154 to 1199 in this branch; link targets are checked only by label.
- **MegaScale section number.** The critic cites Section 6.2 for the ablation; in the arXiv v1 text it is Section 6.1 (Table 3); the restarts and 90 per cent faults are in Section 6.2. The chapter does not cite the section number for the ablation.
- **Generational test of T0.** The chapter records the NVIDIA scale-up growth (0.9, 1.8, 3 TB/s: 3.3 times) and points to Chapters 4 to 6 for the arithmetic comparison; the lead should confirm that those chapters give the per-chip arithmetic growth in a form that Chapter 26 can set beside it.
- **Word count.** Prose is 6,499 words by the count in the lead's usual method (citations, tables and code stripped; caption and box included).

# Revision 3 additions
- **1141 and 1120 URLs** kept as in revision 2 (known): 1141 points to the `.md` rendition because the canonical page's static HTML lacks the quoted text; 1120 is the Presidio mirror of V1 Rev. 2, and the Sources entry now says so. Intel's own copy is Rev. 3; the lead may re-cite after re-reading its networking section.
- **Other very large Ethernet training clusters (critic N3).** None was searched for or verified in the sources read; the critic recalls NVIDIA's October 2024 statement on xAI Colossus (Spectrum-X) and Oracle and Meta statements. These are not in the bibliography. The chapter now says "one operator in the sources read". A verification pass (vendor statements, E4 at best) would let proposition 6 cite them.
- **MegaScale section.** The 90 per cent effective training time sentence is in Section 6.3 (checked in the arXiv v1 PDF; the round-3 fact-checks disagreed, 6.2 against 6.3).
- **Alice Recoque.** The release states installation will start in 2026; no later status was found.
- **Quantum-X800 row.** The datasheet attaches 'up to 10,368 NICs' to the Q3200-RA sentence; the row for the Q3400 states it as the datasheet's figure for the family (ambiguous wording, fact-check A not verifiable list).
- **Unverified bibliographic details** (fact-check B): NSDI 24 pages for 1165, JMLR volume for 1162; 1136 'four transport profiles' not read in the specification; 1139 date. 29_references.md integration is pending.
