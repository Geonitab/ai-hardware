# Fact-check, Chapter 11, round 4 (2026-12-04)

Method: every sentence changed in round 3 (git diff HEAD~2 of docs/11_interconnect.md, claims_11.md, proposition_map_11.md, open_issues_11_writer.md) was checked against live sources re-opened this session (arXiv PDFs via pdftotext; HTML pages via curl and tag stripping). No edits made.

## Round-3 findings: status
- fcA M1 / fcB 1 (MegaScale 90 per cent): CORRECTED in text (line 169), ledger D10 and C25. Verified in arXiv 2402.15627 v1: the sentence "maintaining over 90% effective training time rate, which is calculated as iterations x iteration time / total time" is in Section 6.3, after "analysis of the fault records for the aforementioned production training job". Section 6.2 holds "over 90% of software and hardware faults are automatically identified and fixed" and "over 100 times". Chapter wording matches.
- fcA M2 (C11-A29): CORRECTED, marked SUPERSEDED by E07; datasheet 1113 says "in a ring".
- fcA M3 (ToR-related): CORRECTED; 1128 "we have not encountered any ToR-related single-node failure", "over eight months".
- fcA M4 (1102 on Vera Rubin Table 11.2 row): CORRECTED; 1102 "3 TB/s bidirectional", "Preliminary specifications"; 1105 NVLink row carries no direction.
- fcB 2 (1168 on Table 11.5 row): CORRECTED; 1168 holds "16.12 to 4.14 minutes — a 3.9x speedup", 1169 holds 4.14 min and "above 97%". 16.12/4.14 = 3.89.
- fcB 3 (Alice Recoque): CORRECTED; 1187 "The installation of the system will start in 2026"; EUR 354 800 000, 50 per cent, BXI v3 400/800 Gb/s match.
- fcB 4 (1178 40 MW): CORRECTED; article text "In a 400,000-GPU factory, that would translate to 40 megawatts" in its own voice, calculator unstated.
- fcB 5 (D10/C25 reconciled): CORRECTED.
- fcA M5 (1141 .md URL, 1120 reseller mirror): NOT corrected (rejected in round 3); see mismatch 2.

## Other round-3 changed sentences re-opened and confirmed
1128 (0.057, 0.051, 1-2 crashes, 14.9, 59.3, 448 GPUs); 1127 Meta paper (MMR over 1.2 for 1,000 flows on 16 links; E-ECMP with QP scaling up to 40 per cent; TE 5-10 per cent at 128 nodes); 1111 (copper in rack, optics across, "next steps", ODCC testing, 144/288; 29 October 2026); 1156 (31 August 2026, Cadence controller IP); 1157 (2 September 2026, UALink 3.0 scoping, "400G Data-Rate with Optics Support", "Optical Interconnects", no date); 1181 (15 August 2026, 117 approve/18 disapprove, 86 per cent, 75 required, 185 comments); 1109 (1-2 years, copper a few metres, complementary to UEC); 1119 (576 / 72 sockets); 1192 (BXIv2 100 Gb/s, 2021 Top500, third-party switch chip, taped-out, FPGA NIC, US actors incl. Broadcom with Ethernet); 1188 (BXI, second half of 2027); 1170, 1172 (3.5x, 63x, 10x; 5x per 1.6 Tb/s port); 1175 (10,000 Blackwell Ultra, microbenchmark, repair not detailed); 1176 and 1177 (million flap-free hours, characterisation environment, lab trying to cause failures); 1185; 1197 (90 per cent, three Quantum-X800 sites); 1198 (19 and 13); 1123 (466/47/419, Table 5 counts 35, 7, 7, 148 at 30.1 per cent printed, over 90 per cent effective training time); 1165 (47.7 to 65.3, Table 3 steps sum 17.6, 59.1 to 55.2 at fixed batch, "Communication is the major bottleneck"); 1133 (160/50 GB/s, 4 nodes, 20 of 132 SMs, near-zero); 1150 (481.42; 354.2; 330 expectation); 1118/1158 (144 chips); 1112 (UALoE). Sample beyond the changed sentences: 15 or more, all matched.
- Sources list (78 entries) equals the cited set (78 distinct IDs in body); every citation label (ID, author, year) agrees with its Sources entry; no ID/anchor mismatch.
- Recomputed and correct: 3.3x (3/0.9); 15.2 per cent (20/132); 42/419 = 10.0, 49/419 = 11.7, 148/419 = 35.3; 57-62 per cent unrealised; 0.69 s (2 x 127/128 x 17.5/50 = 0.6945); 88.55-91.85 per cent shown as 88.6 to 91.8; 330/400 = 82.5; 16.12/4.14 = 3.89; 6.2 = 2.2+2.5+1.5; 17.6 = 5.6+6.2+1.7+1.1+3.0.

## Mismatches
1. Ledger bookkeeping: research/proposition_map_11.md ("Ledger IDs cited in the chapter", revision 3, and the Supports lines of P1, P3, P4, P5, P6) still lists SUPERSEDED rows as cited: C11-A29, A41, A53, B08, B15, B22, B24, B52. The chapter text follows the superseding rows (E07, D08, D09, D07, D05, D04, D06, E06), but the cited-set record contradicts "no cited ledger row is SUPERSEDED". Replace with the superseding IDs.
2. Bibliography (open since round 2, fcA 9): 1141 still links to the `.md` rendition and 1120 to a reseller mirror (Rev. 2; Intel's copy is Rev. 3). Disclosed in the Sources entry for 1120 and in open_issues, but the link targets are not the canonical pages.
3. Overstatement (minor), line 167: "The 3.0 batch points may also be a communication-ratio effect ... so 6.2 of 17.6 may understate the communication share". Labelled as the author's reading, but the MegaScale paper (Section 6.1) attributes the 3.0 points to a larger batch that "extends the steady phase in interleaved pipeline parallelism" (pipeline bubble), and the chapter does not state the paper's mechanism. Add the source's stated reason or drop "may understate".

## Unverified
- 1136: "four transport profiles" and the 12 October 2026 date not confirmed in the 2.2-million-character specification; 1137 confirms only Unified Local and the version.
- 1139: page gives no date; "2026" rests on the title.
- 1165 "NSDI 24, pp. 745-760" and 1162 "JMLR 24(240):1-113": publisher pages gave no confirmable text.
- IEEE P802.3dj final approval after 17 August 2026: no later notice found (chapter hedges as expected).
- Quantum-X800 "up to 10,368 NICs" attaches to the Q3200-RA sentence in the datasheet; the chapter places it on the Q3400 row. Also docs/29_references.md holds no entries 1101-1198 yet (integration pending), so anchors could be checked only against the chapter's own Sources list.

MISMATCHES: 3; UNVERIFIED: 5
