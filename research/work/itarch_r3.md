# IT architecture review R3: Chapters 22 and 23 artefacts, after two revision rounds

Scope: docs/22_law_regulation_and_reporting.md, docs/23_operating_securing_and_retiring.md, research/appendix_a_22.md, research/appendix_a_23.md. No chapter edited. Parser: `python3 -I` with PyYAML `safe_load` and `ast.parse`; the appendix Python was extracted and run with `python3 -I`. `bookengine` is not installed in this session, so `bookengine test -q` and `fetch_eu_law` were not run; claims against Delegated Regulation 2024/1364 are checked against research/claims_22.md rows 22B, not re-read from the Cellar text.

## 1. Parsing and line counts

| File | Line | Block | Body lines | Result |
|---|---|---|---|---|
| docs/22 | 217 | YAML DCDR excerpt | 49 | parses, under 60 |
| docs/23 | 82 | YAML metrics_definition | 58 | parses, under 60 (2 lines of margin) |
| docs/23 | 332 | YAML retirement_record | 52 | parses, under 60 |
| appendix_a_22 | 5 | YAML DCDR long | 81 | parses |
| appendix_a_22 | 91 | Python | 22 | parses, runs |
| appendix_a_23 | 9 | YAML metrics long | 127 | parses |
| appendix_a_23 | 141, 158 | YAML interruption log, tenant register | 12, 15 | parse |
| appendix_a_23 | 180 | YAML retirement long | 71 | parses |

No JSON blocks, no Python in either chapter, no attack tooling in any block. Identifiers: DCDR-NR-2201, RDR-HM-2301, TKL-HM-2301 used only in these chapters and their appendices and research notes (no collision); TKL-HM-2301 fits the reserved pattern (NN=23). INT-0001, EVD-0002/0004/0005, VND-0003, CHG-2027-0007, ACC/BMC/SSD asset ids are marked illustrative and unique.

## 2. R1 items: status

| R1 item | Status |
|---|---|
| 1 Ch22 key names differ from appendix | Fixed. Key sets: chapter-only keys none; value diffs none. |
| 2 Missing `traffic_provisioned_gb_s`, `power_utilisation`, `euro_per_million_tokens` | Fixed (all three in the chapter block). The chapter says it is an excerpt with the same keys. |
| 3 evidence_grade wording | Fixed ("for the weakest input" in both). |
| 4 Retirement record type conflict | Fixed. `volatility_statement` is an object and `contract:` plus `registers_updated:` match in both. All key paths identical; only the asset list differs (3 of 5, stated). |
| 5 `decided_by` missing | Fixed (present in chapter and appendix; `reviewed_by` in export_check too). |
| 6 Metric names, rules | Fixed. `tokens_counted_output` used; `rules:` present; all 10 chapter terms equal their appendix term by name and value (checked per term). |
| 8 Water term | Fixed in text (step 2: the 2026 act replaces potable by freshwater) and in the appendix comment. |
| 9 Ledger terms missing | Fixed, see section 4. |
| 10 Boundary vocabulary | Fixed, see section 3. |
| 11 Ch22 euro per million tokens | Fixed. |
| 12 Ch19 "ERE" heading | Not checkable: docs/19, 21, 25 (and 2, 15) are 13-line stubs. Open for the integrators. |
| 15 Nordvik 1,200 kW and 1.8 MW against Chapter 25 | Not checkable (Chapter 25 is a stub); Chapter 22 labels both as assumptions and defers to Chapter 25. Open. |
| 17 Profile lacks RDR and DCDR | Not fixed (docs/EXAMPLE_ORGANISATIONS.md unchanged), see section 8. |
| Appendix script lacked fine-tune and 10,000-GPU lines | Fixed. Script now has both plus FP8; output matches the chapter. |
| 268 not reproducible | Fixed. Chapter 23 now lists the six GPU rows: 148 + 72 + 19 + 17 + 6 + 6 = 268. |

## 3. Boundary vocabulary across both chapters

Chapter 22 (block, step 6, appendix): `it_at_ups`, `wall`, `meter` only; mapping stated (`it_at_ups` = E_IT, `wall` = E_DC at the input, `meter` = named facility meter with the share stated). Chapter 23 (block, prose l.80, appendix A.1): `boundaries: [gpu, system, it_at_ups, wall, meter]`, with the sentence that `gpu` and `system` sit inside `it_at_ups`, map to no Chapter 22 value and are not comparable with a Chapter 22 figure. `gpu` and `system` appear in no Chapter 22 file; no stray `facility_at_wall` or `facility_at_meter` remains anywhere in docs or the two appendices. Wall definitions agree ("supply input before the transfer switchgear"; Chapter 23 adds "whole building or a stated share", which Chapter 22 gets from its allocation block). Result: consistent. The older vocabulary survives only in research/open_issues_22/23.md and research/glossary_22.md, which should be re-read by the integrators.

Residual: the book-wide definition lives in two chapters, neither of which is Chapter 2 or 15 (stubs). When those are written they must adopt the five names; I recommend Chapter 2 carry the list and Chapter 22 and 23 refer to it.

## 4. Token-ledger coverage in Chapter 23 (WRITING_PLAN section 0.1, thesis T2)

| Ledger term | Metric term in block | Boundary | Definition source |
|---|---|---|---|
| tokens per second per user | tokens_per_second_per_user | percentile and latency target stated | derived, no source |
| per accelerator | tokens_per_second_per_accelerator | accelerator count, idle devices | derived, no source |
| per rack | tokens_per_second_per_rack | rack definition | derived, no source |
| joules per token, at the wall | joules_per_token_wall | wall | none; E_DC of 2024/1364 [2226]; "no source gives a published fleet method" |
| joules per token, at the meter | joules_per_token_meter | meter, with PUE category and share | named meter; ISO/IEC 30134-2 [2324] |
| euro per million tokens | euro_per_million_tokens | cost basis stated in Chapter 21 | Chapter 21 |
| model, precision, context length, latency target | `stated_with: [model, precision, context_tokens, latency_target_ms]` | block level | the book |
| tokens counted (denominator) | tokens_counted_output | API client or gateway | OpenTelemetry [2315] |
| device and facility joules | joules_per_token_gpu, joules_per_token_it_at_ups | gpu, it_at_ups | DCGM [2312]; 2024/1364 [2226] |

Every term of 0.1 is mapped, with boundary and source. One gap: **the evidence grade (E1 to E5) of the ledger line is in Chapter 22's block (`evidence_grade`) but not in Chapter 23's metrics definition.** The chapter block has 2 lines of headroom; add `evidence_grade: "weakest input"` at block level or state that the grade sits in the record of Chapter 15. A second, smaller point: the chapter block omits `joules_per_token_system` (appendix only) although `system` is listed in `boundaries`; add a one-line note that the term is in Appendix A, or drop `system` from the chapter list.

## 5. Chapter 22 data points against Delegated Regulation 2024/1364 (claims_22 rows 22B)

| Chapter 22 statement | Row | Result |
|---|---|---|
| Reporting by 15 Sept 2024, then 15 May yearly | 22B-09 | matches |
| E_IT at every UPS connected to IT equipment, summed (EN 50600-4-2 cat. 1); E_DC at input before supply transfer switchgear; E_REUSE only outside the boundary | 22B-12 | matches |
| PUE = E_DC/E_IT, WUE = W_IN/E_IT (MWh), ERF = E_REUSE/E_DC, REF = E_RES-TOT/E_DC | 22B-11 | matches (YAML strings identical) |
| SERT sum "or equivalent", raw PB, traffic in/out EB and provisioned GB/s | 22B-13 | matches; SERT treatment of GPU servers stated as not established, as the claim requires |
| 770 sites, about 36 %, six Member States none, 70.1 % reliable | 22B-15, 16 | matches |
| PUE 1.36, WUE 0.58 m3/MWh, REF 0.86, operation year 2023 | 22B-17 | matches |
| 67 of 770 sites reuse, about 1.8 % of heat | 22B-17, 41 | matches |
| Traffic indicators "not directly relevant"; removed by the 2026 act | 22B-18, 24 | matches |
| 21 Sept 2026 act, classes A (PUE at most 1.15) to G (above 1.9), WUE A (0.1) to G (1.0), labels from 15 Aug 2027 expected, review 31 Dec 2028, consultation closes 14 Dec 2026, proposal Q2 2027 | 22B-21 to 25 | matches, labelled expected or speculation |
| Potable now, freshwater under the 2026 act | 22B-24 | matches |
| Report about 16 months late | 22B-05 | matches (15 May 2025 to 21 Sept 2026) |

One tension to settle: the appendix comment for `power_utilisation` says "Annex VII indicator, as defined in the Regulation", while 22B-10 records that the Regulation gives "no definition of utilisation or of useful work". Annex VII of the Directive lists the indicator; whether 2024/1364 defines it is not shown by the claims ledger. Reword to "Annex VII indicator; its definition was not established" unless a fact-checker confirms the text with `fetch_eu_law`.

## 6. Arithmetic recomputed

Appendix script output: 5.62e6; 9.36e6; 6.59e23; 1.97e24; 2.81e6; 1.87e4; 1.78e21; 23.4 days. All agree with the chapter.

| Item | Recomputed | Chapter | Verdict |
|---|---|---|---|
| FLOP per H100-hour (3,600 x 989e12 x 0.5) | 1.7802e18 | 1.78e18 | correct |
| H100-hours for 1e25 | 5.617e6 | 5.6e6 | correct |
| Same at U 0.3 | 9.362e6; +66.7 % | 9.4e6; 67 % | correct |
| FP8 halving: 3,958 / 2 = 1,979 TFLOPS; 1e25 hours | 2.807e6 (exactly half of 5.617e6) | 2.8e6, "about half" | correct; the 1,979 is labelled an assumption (page prints only the sparse figure). Note 1,979 is also the BF16-with-sparsity figure; the text says both clearly |
| 10,000 H100 wall-clock | 561.7 h = 23.4 days | 560 h, about 23 days | correct (rounded from the rounded 5.6e6) |
| Accelerators for 90 days (2,160 h) | 2,600.6 | about 2,600 | correct |
| 370,000 H100-hours | 6.587e23 | 6.6e23; "15 times below, 10^1.18" | correct (15.2; log 1.18) |
| Modification criterion (1e23/3) | 1.872e4 H100-hours | about 1.9e4 | correct |
| Fine-tune 1,000 H100-hours | 1.78e21 FLOP; 3.33e22/1.78e21 = 18.7 | 1.8e21; "about one nineteenth of 3.3e22" | correct |
| 512 accelerators x 90 days (110,592 h) | 1.969e24; 1e25 / that = 5.08; / 1e23 = 19.7 | 2.0e24; five times below, twenty times above | correct |
| One MWh in joules | 3.6e9 | 3.6e9 | correct |
| 1,200 kW x 1.5 | 1,800 kW = 1.8 MW | 1.8 MW | correct |
| 466 = 47 + 419; 419 / 54 days | 7.76 a day; 24 / 7.76 = 3.09 h | 7.8; 3.1 h | correct |
| GPU rows 148+72+19+17+6+6 | 268; 268/419 = 63.96 % | 268; 64.0 % | correct |
| 148 / 419 | 35.3 % | 35.3 % (printed 30.1) | correct |
| MTTF 47.7 days / 7.9 h | 1,145 h / 7.9 = 145 | "about two orders of magnitude" | acceptable (2.2) |
| 5.0 kWh over 9.0e6 output tokens | 18 MJ; 2.0 J per token | 2.0 J | correct |

No euro, SEK or other cost arithmetic exists in either chapter; the ledger's euro term points to Chapter 21 (a stub, unverifiable). Percentage claims taken from sources (78 %, 58.7 %) are not recomputed here except that 58.7 equals the sum of the printed GPU percentages as claims 23A-05 states.

## 7. Remaining findings (location, fix)

1. **Chapter 23 l.82 block is 58 lines.** Passes, but the evidence-grade and `system` fixes in section 4 cost 1 to 2 lines. Shorten one `rules` entry or merge two `maturity` strings rather than exceed 59.
2. **Appendix A.4 asset HOST-FW-0001** has `volatility_statement.received: false` but `verified_by: asset manager` and `evidence: EVD-0005`, and method "vendor secure erase". A record that names a method and evidence without the vendor statement contradicts the chapter's own rule that a row without the statement stays open. Set `verified_by` and `evidence` to empty, or set `received: true` with a VND reference.
3. **Section 5, `power_utilisation` comment** (appendix_a_22 l.40): see above.
4. **Chapter 22 YAML comment** for `rated_energy_input_mw` says "assumed design ratio of 1.5", the appendix "PUE 1.5". Both give 1.8 MW; use one wording ("design ratio of 1.5, the assumed ratio of total to IT power").
5. **Chapter 23 Nordvik scenario** puts "case-handling assistants and retrieval over records (W4)" in one phrase; the profile puts document and case-handling assistants in W2/W3 and only retrieval in W4. Reword to "case-handling assistants (W2 and W3) and retrieval over records (W4)".
6. **Decision records.** The retirement record names `decided_by` but not who delegated to the head of security and third-party risk manager, or under which profile; for a human decision this is acceptable. If a system ever proposes the disposition, add `proposed_by` and the delegation. No autonomy level or stop path is claimed in these blocks, so none is required.
7. **Stubs.** Chapter 22 and 23 refer to Chapters 2, 15, 19, 21 and 25 for the ledger definition, the cost model, the PUE/ERF terminology and the site values. None can be checked until they exist; re-run this review when they do.

## 8. Nordvik and Hansa against docs/EXAMPLE_ORGANISATIONS.md

Consistent: Nordvik about 6,000 employees, 450,000 residents, Sweden, no data centre of its own, shared-services platform and public cloud, candidate site near a district-heating network (distance and temperature deferred to Chapter 25), essential operator under the Cybersäkerhetslag, not a DORA entity; W1 to W4 demand mix. Hansa about 9,500 employees, seven countries, Hamburg, cloud inside the Union, German colocation estate, research cluster (Actuarial research and Group Quantitative Research), entities outside the Union under export-control review, DORA Article 2(1)(n) unless 2(3), German statutes not opened. Roles in the profile and used: Head of the technical department, Legal counsel, Security officer, Head of regional planning, Head of security, Third-party risk manager, Chief actuary, Head of Group Quantitative Research, procurement, compliance.

**Facts the integrators must add to docs/EXAMPLE_ORGANISATIONS.md** (profile rule: a new fact goes in the same change):

1. Identifiers: DCDR-NR-2201 (data-centre disclosure record, Nordvik, Chapter 22), RDR-HM-2301 (retirement record, Hansa, Chapter 23), TKL-HM-2301 (token ledger target, capacity removed), and the illustrative INT, EVD, VND, CHG formats if the profile lists record types. Add SRD-NR-2201 only if a chapter uses it (it appears only in research/work/BRIEF_22.md).
2. Nordvik design case (assumption, Chapter 22): installed IT power 1,200 kW, rated energy input 1.8 MW at a design ratio of 1.5, first full reporting year 2027; Chapter 25 sets the real site values and must reuse or replace these.
3. Nordvik fine-tuning scale: 1,000 H100-hours as the illustrative volume of small fine-tuning (about one nineteenth of the modification criterion).
4. Hansa research cluster: hypothetical 512 accelerators for 90 days (about 2.0e24 FLOP) as the estimate case.
5. Nordvik GPU service (Chapter 23): offered to the region's units through the shared-services platform; citizen-facing assistant on a dedicated node, unit fine-tuning under MPS, restricted health and social-care records on a separate partition, separate BMC network.
6. Hansa retirement (Chapter 23): one tranche of the German-colocation inference estate retired in 2027 on a planned refresh; disposition resale inside the Union; decided by the head of security with the third-party risk manager; legal counsel reviews the export check.
7. Roles not in the profile and used in these chapters: platform operations lead (metrics owner), asset manager, head of security delegate, finance (Hansa CSRD row), facility operator, facility manager, platform owner, information security (generic roles of the DCDR guide). Either add them or replace with profile roles.
8. "Where each fact appears" table: add Chapter 23 to the Nordvik regional-platform row and the Hansa hybrid row, Chapter 22 to the Nordvik demand row if kept.

## Verdict

Artefacts parse; chapter blocks are 49, 58 and 52 lines; chapter and appendix keys agree; boundary vocabulary is unified; arithmetic is correct and the appendix script reproduces every figure. All R1 must-fix items are closed. Open: evidence-grade and `system` term in the Chapter 23 block (section 4), the HOST-FW-0001 row, the `power_utilisation` wording, the W4 phrase, and the profile additions above.
