# Fact-check, Chapter 23, round 3 (2026-12-04)

Scope: `docs/23_operating_securing_and_retiring.md` at HEAD f565c60 (after "Revise Chapter 23, round 2" and the editor pass). All sources below re-opened this session (arXiv abs and PDF, Project Zero page, AMD bulletin, Intel blog via WebFetch, `fetch_eu_law` for CRA, DORA, NIS 2 and the consolidated Regulation 2021/821 of 21 September 2026).

## 1. Round-2 defects

| Round-2 defect | Status |
|---|---|
| E_IT / E_DC wording of Regulation 2024/1364 (chapter and YAML) | fixed ("at every UPS connected to IT equipment (category 1 of EN 50600-4-2)"; YAML `it_at_ups` and metric text agree) |
| Vendor remote services: "customer-installed" | fixed ("opt-in, paid managed fleet-health and inventory service that NVIDIA had not yet announced"; quote exact) |
| TDX 2023 figures cited to Intel | fixed (Project Zero, entry 2337; 2025 figure kept with Intel 2362; both re-read, see section 3) |
| Export: 4A003.b only; 3A090/4A090 | fixed (3A501.a.16, 4A507, 4A003.b as older entry; 3A090/4A090 called United States numbers) |
| Intel/AMD scoping disclaimer | fixed (AMD-SB-3024 cited, "opened no Intel or AMD document" removed, no Intel TDX document stated) |
| Microsoft 10-K address | fixed (Sources entry 97 and 29_references.md line 179 carry the SEC address and accession) |
| Source labels malformed | PARTLY FIXED: all repaired except `[2375, Chandramouli & Hibbard, 2025]` (body and Sources item 81), still with an ampersand. Fix: change the author string in `research/bibliography_23.md` line 75 and `docs/29_references.md` line 172 to "Chandramouli, R. and Hibbard, E. A." and rerun `format_citations --fix`. `format_citations --check` passes, so it does not catch this |
| Uncited bibliography entries 2337, 2397 | fixed (numbers reused for Project Zero and AMD-SB-3024; both cited) |
| Chapter 6 pointer | unchanged, verified in round 2 |

## 2. The editor's flag (throughput)

Source: Martinez Ibarra et al., arXiv:2505.16501 (submitted 22 May 2025; Comments: "Accepted in conference IEEE ICDCS 2025"). Abstract: "in No-CC mode, relaxed batch inference with model swapping latency is 20-30% lower than in confidential mode ... Throughput in No-CC scenarios surpasses that of confidential mode by 45-70%". Body (results): "inference latency in No-CC mode is consistently 20-30% lower than in CC mode" and "throughput in No-CC mode is 45-70% higher than in CC mode". Setup: one VM, one H100, relaxed batch inference with model swapping.

Verdict: the case-against text ("latency about 20 to 30 per cent lower and throughput 45 to 70 per cent higher without protection") is RIGHT. The conclusion ("a 45 to 70 per cent loss of throughput") is WRONG: a 45 to 70 per cent higher figure without protection is a 31 to 41 per cent loss with it (1/1.45 = 0.69; 1/1.70 = 0.59).

Exact replacement in "Conclusions: one test", sentence "the published range runs from near zero to a 45 to 70 per cent loss of throughput on a model-swapping workload": "the published range runs from near zero to throughput 45 to 70 per cent higher without protection on a model-swapping workload". The "(E2, abstract only)" in the case against can become "(E2)": the results section was read too. Ledger row 23C-18 updated.

## 3. Changed or added sentences

| Location | Sentence (short) | Ledger | Verdict | Exact correction |
|---|---|---|---|---|
| Case for adoption | 2023 review of TDX 1.0, Project Zero: "10 confirmed vulnerabilities, fixed before the final release" | 23C-41 | MATCH (page, 2023-Apr-24: "version 1.0 ... 10 confirmed security vulnerabilities which were fixed before the final release"; 5 defence-in-depth areas) | none |
| same | 2025 review of TDX Module 1.5, five vulnerabilities, all patched [2362] | 23C-25 | MATCH (Intel blog, posted 10 Feb 2026: "five vulnerabilities in Intel TDX Module 1.5 code and flagged another 35 weaknesses"; "all five ... patched"; "extension of previous research performed in 2023") | none |
| Threat model | AMD-SB-3024: physical memory-aliasing attack outside the published SEV-SNP threat model, no mitigation planned | 23C-42 | MATCH (bulletin, initial publication 2025-09-30, reporters De Meulemeester et al.) | none |
| Conclusions item 1 | "AMD states ... that DRAM interposers are outside the threat models of the CPU environments" | 23C-42 | IMPRECISE. SB-3024 concerns one physical memory-aliasing exploit; AMD-SB-3040 (verified round 2, not cited) covers DDR5 bus interposition | "AMD states that physical memory-aliasing and bus attacks on SEV-SNP are outside its threat model (AMD-SB-3024)" or cite AMD-SB-3040 with a new entry |
| Export | Art 2(2) export includes re-export; Art 3(1) authorisation for Annex I items; Art 17(1)(a) | 23D-60 | MATCH (Art 2(2)(b) re-export; Art 3(1); Art 17(1)(a) read) | none |
| same | Annex I (21 Sept 2026) has no 3A090 or 4A090 | 23D-28 | MATCH (0 hits in 766,126 characters) | none |
| same | 3A501.a.16 "TPP of 6 000 or more"; 4A507; 4A003.b over 70 WT | 23D-28 | MATCH (all three in the consolidated text; 4A507 "includes digital computers") | none |
| same | Annex I replaced by Delegated Regulations 2025/2003 and 2026/1405 | 23D-29 | MATCH (consolidated list: M7 2025/2003 of 8 Sept 2025; M8 2026/1405 of 26 June 2026) | none |
| CRA | Art 71(2): applies from 11 Dec 2027; Art 14 from 11 Sept 2026 | 23D-59 | MATCH | none |
| same | Art 69(2): earlier placements outside unless substantial modification; Art 69(3): Art 14 applies to all placed before 11 Dec 2027 | 23D-59 | MATCH (text read) | none |
| same | Art 13(8) "support period of at least five years"; 13(9) updates "at least ten years or the remaining support period" | 22D | IMPRECISE (minor). 13(8): five years minimum but shorter where expected use is under five years; 13(9): "whichever is longer" | "a support period of at least five years, or the expected use time where that is shorter (Article 13(8)), and security updates for 10 years or the remainder of the support period, whichever is longer (Article 13(9))" |
| DORA | Art 8(4),(6); 9(4)(e),(f); 28(3),(8); 30(2) (locations, return of data), 30(3)(f); YAML 30(2)(d); 2(1)(n), 2(3) | 22D, 23D-58 | MATCH (30(2)(b),(d); 9(4)(e),(f) text read; 30(3)(f) exit strategies) | none |
| NIS 2 | Art 21(2)(d),(e),(f),(h),(i) | 23B-40 | MATCH (letters read) | none |
| SDC | 40 incidents mitigated by replay; 18 incidents, 13 faulty GPUs, 3.5 x 10^7 GPU-hours, 0.86 % | 23A-28, 29 | MATCH to ledger quotes; 13/35 = 0.371 per million (arithmetic correct) | none |
| Table 5 | 148+72+19+17+6+6 = 268; 268/419 = 63.97 % | 23A-05 | MATCH | none |
| Microsoft | "two to six years", Sources 97 SEC address | 23D-18 | MATCH (round 2 re-read of the filing; address in both bibliography files) | none |
| Remaining changes (serial commas, cuts, YAML keys) | | | no new factual claim found | none |

Not re-opened this round (unchanged since round 2): Zhu, Wang, Gu, NERC, ENTSO-E, ByteDance abstract wording, Titan, water figures, Level 3 alert date, CSAF date.

## 4. Citation integrity

- Every body citation has a Sources entry and every Sources entry (110) is cited; no entry of `research/bibliography_23.md` is uncited; ids 15, 2201, 2204, 2226, 2259, 2262, 2275, 2276, 2278, 2280, 2281 are in Chapter 22's fragment or the series.
- `format_citations --check`: 0 problems; `audit_references`: 0 malformed, 0 missing anchors.
- Remaining label defect: 2375 (see section 1). The long label for 2390 reads correctly but is unwieldy.

## 5. Files changed

`research/claims_23.md` (row 23C-18 limitation updated). The chapter and bibliography were not edited.
