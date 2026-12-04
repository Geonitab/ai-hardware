# IT-architecture validation, Chapter 3 (round 3)

Scope: `docs/03_from_cpu_to_accelerator.md` (445 lines, read in full), prior `research/_work/itarch_03_r2.md`, `research/claims_03.md`, `research/bibliography_02.md`, `research/bibliography_03.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `docs/DIAGRAM_STYLE_GUIDE.md`, `docs/images/diagram_03_from_cpu_to_accelerator.mmd`. The chapter was not edited. Blocks extracted to `/tmp/claude-0/s/258790160884/scratchpad/ch3r3/` and run with `python3 -I`. `bookengine` is not installed here, so `bookengine test`, `format_citations` and the Mermaid render were not run.

## Verdict

All round-2 findings R1 to R7, the Ho 8 / 8.4 wording, the ridge-point wording, the preprint grades, the YAML gaps and the diagram style defect are fixed. Arithmetic: no ERROR. One factual error remains in prose (line 108: the Compute and Networking amounts do sum to the printed total). Remaining items: one grade inconsistency (MI350 "unveiled" graded E4), one ordering exception (Intel Crescent Island), one off-by-one date in the YAML note, the ledger still carries the old E3 grades for 379 and 388, and a mixed-grade cell for source 332. No attack tooling, no em-dashes (0 found), no JSON block.

## 1. Code blocks

| # | Lang | Lines | Result |
|---|---|---|---|
| 1 | python (l. 183-223) | 39 (under 60) | Runs under `python3 -I`; every printed value equals the results table |
| 2 | yaml (l. 252-284) | 31 (under 60) | `yaml.safe_load` parses; dates load as dates; colon-bearing strings are quoted |

Script output: doubling 1.7, 3.3, 6.1, 23.4 years; 59 and 3.5 percent; Epoch 5.9 and 5.2 months; Ho 2.83, 5.28, 1.81; ridge 2706, 139, 201; 1353 (MAC as one); 2.50 and 1.73; 13652, 31.8, 1.7 and 20.0; Compute x2.6, Networking x1.5; revenue factors [3.2, 2.4, 1.7] and 12.9. All agree with the table at lines 225-232.

### YAML claim-dating record against the practical guide

| Step or done-criterion | Finding |
|---|---|
| 1 Name the object | MATCH. vendor, generation, product, scope, precision |
| 2 Primary document, type, date, grade; say no E1 exists | MATCH. `sources` is a list (375 vendor earnings release, 2026-11-17, E4; 373 10-K, 2026-02-25, E2); `e1_available: false` with the comment. Filing dates agree with the Sources list (25 February 2026; 17 November 2026) |
| 3 Three dates or "not found", for your kind and region | MATCH. `generally_available.value: "not found"`, vendor claim kept apart in `vendor_reported`, `region: "not stated"` |
| 4 Who states each date | MATCH. all three carry `stated_by` |
| 5 Fiscal date to period | MATCH. fiscal 2026 = 27 January 2025 to 25 January 2026 (Monday to Sunday, 52 weeks); Q3 FY2027 = 27 July to 25 October 2026 (91 days, 13 weeks, Monday to Sunday). Peak figure: not applicable, stated in `precision` |
| 6 Future statements labelled, with who | MATCH. `label: expected`, NVIDIA 10-K |
| 7 Re-check date | MATCH. 2026-12-04 plus 90 days = 2027-03-04. No purchase decision date exists; `decision_use` says the contract states one. Acceptable; optionally add `purchase_decision: not set` so the "earlier of" rule is visibly applied |
| Done: owner, verifier, as-of, source opened | MATCH. `owner`, `verified_by`, `as_of`, `source_opened: true`, `verified_on` |

Defects in the record:

| # | Location | Problem | Correction |
|---|---|---|---|
| Y1 | l. 277 `note` | The window is written "26 July 2026 to 31 January 2027". Q2 FY2027 ended Sunday 26 July 2026, so the second half starts Monday 27 July (the same record uses 27 July for the Q3 start). End 31 January 2027 is right (53-week year, 25 January 2026 + 371 days). The same off-by-one is in ledger C3-C12 | "27 July 2026 to 31 January 2027" |
| Y2 | l. 263 | The `announced` value comes from the 10-K sentence "unveiled the NVIDIA Rubin platform", while `subject` is the rack "Vera Rubin NVL72". The platform and the rack are different scopes (step 1) | Say "platform unveiled in fiscal 2026 (rack-level announcement not found)" or keep and add `scope_note` |
| Y3 | l. 258-259 | Source 373 is graded E2 for the filing, but the sentence used (an expectation of future shipping) is E3 in the ledger (C3-C12) | Optional: grade the claim, not the source type, or note "expectation, E3 as a statement" |

## 2. Recomputed numbers

MATCH = identical at printed precision; ROUNDING = last printed digit only; ERROR = wrong.

| Item (location) | Chapter | Recomputed | Status |
|---|---|---|---|
| FY2023 / FY2022 (l. 99, 103) | 1.4 | 15,005 / 10,613 = 1.414 | MATCH |
| FY2024/23; FY2025/24; FY2026/25 | 3.2; 2.4; 1.7 | 3.167; 2.424; 1.682 | MATCH |
| FY2026 / FY2023 (script) | 12.9 | 12.91 | MATCH |
| A100 to H100 ridge rise (l. 234) | about 47 percent | 295.4 (H100, Chapter 2: 989.5/3.35) / 200.6 = 1.472; from printed 295/201 = 1.468 | MATCH (47) |
| V100 to A100 ridge rise (l. 231, 234) | 44 percent | 200.64/138.89 = 1.4446 | MATCH. From the printed 201 and 139 a reader gets 44.6 (45); say "about 44 percent from unrounded values" or leave, ROUNDING at worst |
| Dense ridge series | 139, 201, 295; "247 to 315" | MI300X 246.7, B200 281.3, MI355X 314.6 | MATCH |
| Within-vendor: H100 to B200 | about -5 percent | 281.25/295.37 = 0.952 | MATCH |
| Within-vendor: MI300X to MI355X | about +28 percent | 314.58/246.68 = 1.2752 | MATCH (27.5 prints 28; borderline but correct) |
| Ho halving 8 months | 2.8 per year | 2.83 | MATCH |
| Ho halving 8.4 months | 2.7 per year | 2.692 | MATCH (2.69 prints 2.7) |
| Ho 5 and 14 months | 5.28, 1.81 | same | MATCH; "bounds differ by about three" = 2.92, ROUNDING |
| Alphabet capex 91.4 / 52.5 | 1.7 | 1.741 | MATCH |
| Amazon capex 128.3 / 77.7 | 1.7 | 1.6512 | MATCH (1.65 prints 1.7 to one decimal; the two ratios are 1.74 and 1.65, so "both 1.7" hides a 0.09 gap, acceptable) |
| Q3 FY2027 Data Center over FY2024 | 2.3 | 107.6 / 47.525 = 2.264 | ROUNDING (2.26 to 2.3) |
| 2.26 / TPU ridge 92e12/34e9 | "near 2,700"; 2,706; 1,353 | 2,705.9; 1,352.9 | MATCH |
| A100 sparse ridge | 401 | 401.3 | MATCH |
| Peak and bandwidth ratios | 2.50; 1.73; "73 percent more" | 2.496; 1.728; 72.8 | MATCH |
| Epoch 4.1 and 5 per year | 5.9 and 5.2 months | 5.89; 5.17 | MATCH |
| Hennessy and Patterson implied doubling; 59 and 3.5 percent | as printed | 1.66, 3.34, 6.12, 23.45; 58.7; 3.53 | MATCH |
| GPT-3 / Transformer | "about 14,000"; table 13,652 | 13,652 | ROUNDING (order of magnitude stated) |
| Transformer FLOP; 10^25 / GPT-3; tokens per parameter | 2.3e19; 32 (31.8); 1.7 and 20 | 2.298e19; 31.85; 1.71 and 20.0 | MATCH |
| Compute and Networking FY2025 | 2.6; 1.5 | 2.624; 1.515 | MATCH |
| Compute and Networking FY2026 | +59; +142 percent (filing rates) | 162,361/102,196 = +58.9; 31,376/12,990 = +141.5 | MATCH. Ledger C3-C16 now has Networking 31,376 |
| Compute plus Networking, FY2026 | l. 108: "the amounts in the ledger do not sum to the printed total" | 162,361 + 31,376 = 193,737 | **ERROR (prose stale)**: the amounts sum exactly. See E1 below |
| Q3 FY2027 length | 13 weeks | 26 July to 25 October 2026 = 91 days | MATCH |
| Four production steps | "at most four years and nine months"; "under five years" | 31 Jan 2022 to 25 Oct 2026 = 4 y 8 m 25 d | MATCH |
| H100 announcement to ChatGPT; Trn1 GA to ChatGPT | about eight months; seven weeks | 253 days = 8.3 months; 51 days = 7.3 weeks | MATCH |

Open input of round 2 closed: ledger C3-C18 now records the quote as stated under the Data Center highlights and states "USD 107.6 billion is Data Center; USD 115.8 billion is total revenue", and the "exceeds FY2025" limitation was replaced by "0.93 times fiscal 2025". Chapter line 108 is consistent with it. Still inferential, because the release's own sentence reads "Third-quarter revenue was $107.6 billion"; the Data Center attribution rests on the heading.

## 3. Argument table and status register

Argument table (l. 133-141): 7 rows, 6 cells each, no gaps.

- Chronological: 2012, 2015, 2017, 2017, 2020, 2020, 2024. PASS (A100 14 May before GPT-3 28 May).
- (s)/(b): (s) only where a source states the next layer (AlexNet memory beside training time; first TPU four of six bandwidth-limited). All other cells (b). PASS. Note: the GPT-3 L2 cell is (b) "the paper's design response" while the prose says a third source "records memory as a design reason". Not contradictory (a design reason is not a stated limit; l. 143 says only AlexNet and the TPU state a limit) but the cell would read clearer as "(b: the paper's stated reason for a design choice)".
- Announced vs shipped: "2017, announced" (V100, TPU v2), "2024, announced" (GB200); A100 2020 row is a specification with no status claim, shipping is in the register. PASS.
- One grade per source number: 329, 333, 337, 339, 370 identical in both tables. **332 is graded "E2 paper, E3 for 92 TOPS" in the argument table and E2 in the register** (and 339 "E2 ... FLOP count is E5"). The claims differ (measurement vs specification), so it is defensible, but it breaks the "one grade per source number" rule that the chapter states for status claims. Correction: grade the row E2 and say "92 TOPS is a specification (E3)" in the text only (l. 73 already does), or add a sentence that a cell may carry two grades for two claims.

Status register (l. 144-175): 29 rows, 4 cells each.

- Order under the stated convention (l. 177: by the date of the statement, for fiscal periods by period end): rows 1 to 28 pass. Checked chain: 10 Oct 2022 (Trn1) < 29 Jan 2023 (H100 filing) < 13 Nov 2023 < 6 Dec 2023 < 18 Mar 2024 < 10 Apr < 28 Aug < 3 Dec < 16 Dec 2024 < 26 Jan 2025 (Blackwell filing) < 12 Jun 2025 < 27 Jul 2025 (GB300) < 2 Dec 2025 < 26 Jan 2026 < 11 Mar < 31 Mar < 25 Oct (Vera Rubin period end) < 3 Nov (Helios). 
- **O1, Intel Crescent Island (l. 175):** the dated statement is 14 October 2025 (announcement with an expectation for the second half of 2026). By the stated convention it would sit between GB300 (27 July 2025) and Trainium3 (2 December 2025), and its year key would be 2025. It is placed last and keyed 2026, the expected sampling window. Correction: key it "2025, announced" with the expectation in the third column, and move it before Trainium3; or add to l. 177 "an expected event is placed by its statement date".
- Source numbers: all 85 numbers cited in the chapter resolve. 82 are in `bibliography_03.md` or `bibliography_02.md`; 2, 7, 14, 15 are the series entries in `29_references.md`.
- Grades per source number (chapter): 379 E4 in all five rows; 375 E4; 373, 372, 371 E2; 388 E4; 380 to 383, 385 to 387, 390 E4; 368, 369, 370, 330, 333, 392 E3; 338 E4; 334 E2. Uniform within the chapter except as follows.
- **G1, rule vs MI350 (l. 167):** l. 177 says "announcements and datasheet specifications E3, vendor status statements E4". The MI350 row is "Unveiled 12 June; first shipment not found", an unveiling, graded E4 (389). By the rule it is E3. The MI300X row ("announced the availability", 388) is a status statement and E4 is right.
- **G2, filings:** the rule at l. 177 does not mention filings, yet three rows (H100, Blackwell, GB300) are E2, correct under Chapter 2 (regulatory filing). Add "company filings E2" to the rule so the one-rule sentence is complete.
- **G3, ledger out of step with the chapter:** claims_03.md still grades 379 (C3-C23, C3-C24) and 388 (C3-C33) E3 while the chapter uses E4, and 389 (C3-C34) E4. Update C3-C23, C3-C24, C3-C33 to E4 and C3-C34 to E3 so the ledger matches the rule.
- (s)/(b), announced vs shipped in the register: "A row that says announced is not availability" holds. Ironwood now keyed 2026 with preview mentioned; TPU v3 date kind now stated ("Generally available"). H200 "*expected*" now italic. R1 to R7 closed.

## 4. Diagram `docs/images/diagram_03_from_cpu_to_accelerator.mmd`

Eight boxes (A, B, L1, L2, L3, L4, H, X; limit 12). Longest label "L3 Interconnect: one vendor post" is 32 characters (limit 45) and 5 words; longest by words are 5 (limit 7). PASS.

- Logic: PASS. The round-2 hand-over chain is replaced by invisible links (`~~~`), so L1 to L4 are stacked without arrows and coexist; the three dashed edges (B to L1, L4 to H, X to H) are the non-causal ones the caption names; the one solid edge (Dennard ends to specialised engines) is the causal claim the chapter makes. Caption (l. 11) agrees: "layers coexist and none hands over; dashed lines are not causal".
- Residual, minor: B points only at L1 and only L4 points to H, so the layout can read as "enters at L1, leaves at L4". The caption covers it. Optional: draw the dashed edge from B to a subgraph containing L1 to L4, or add dashed edges from B to each layer.
- Styles: PASS. L1 and L2 `geon-accent` (source-stated), L3 `geon-pattern` (one vendor post), L4 `geon-outline` (book's reading), three distinct classes for the three evidence levels the caption names. The other nodes use `geon-muted`, `geon-primary`, `geon-highlight`, which are not evidence classes.
- Class names are valid per `DIAGRAM_STYLE_GUIDE.md` (l. 26-31, 261). Source (20:44:47) is older than the PNG (20:47:54); a render comparison was not possible. Edge labels: none (limit one or two words). PASS.
- The label "L4, L5: the book's reading" merges two layers into one box, which the caption states (L4 and L5 together).

## 5. Nordvik Region and Hansa Mutual (l. 345-349)

Agrees with `docs/EXAMPLE_ORGANISATIONS.md`, "In this book" sections. Nordvik: no data centre of its own, regional shared-services platform, public cloud contract, heaviest work on a national or EuroHPC allocation; data residency and public procurement as the two constraints. Hansa: hybrid of commercial cloud inside the Union, fixed-size inference estate in German colocation, research cluster; compute used by entities outside the Union under export-control review. No new organisational fact, no identifier, no headcount. "Estate in colocation is bought into one generation" is the book's reading, labelled as such. Reference to Chapter 21 for refresh and Chapter 20 for export control is consistent with the profile's chapter map (Chapter 21 economics, Chapter 20 supply chain). The profile's "Where each fact appears" table lists chapters 17, 19, 21, 22, 24, 25 only; Chapter 3 repeats profile wording and adds nothing, so no profile edit is needed, but the profile's own rule says a new fact goes in the same change; none is added. PASS.

## 6. Errors and corrections, by priority

| # | Location | Problem | Correction |
|---|---|---|---|
| E1 | l. 108 | "the Compute and Networking amounts in the ledger do not sum to the printed total, so only the total and the rates are used" is stale. Ledger C3-C16 now has 162,361 + 31,376 = 193,737 | Delete the clause, or write "the amounts sum to the printed total; the chapter uses the total and the filing's rates" |
| E2 | l. 167, 389 | MI350 "Unveiled 12 June" graded E4 against the stated rule | Grade E3, or reword the row to a status statement ("launch under way", per C3-C34) if that is the claim |
| E3 | l. 175 | Intel Crescent Island out of order under the convention; year key 2026 is the expected year, not the statement year | Key 2025, place before Trainium3, or extend the convention to say expected events sit by statement date |
| E4 | l. 177 | The "one rule" omits filings (E2) | Add "company filings E2" |
| E5 | l. 277 (YAML) | Window "26 July 2026" should be 27 July 2026 | Correct; also ledger C3-C12 |
| E6 | l. 263 (YAML) | Announced date is for the Rubin platform, record subject is the NVL72 rack | State the scope or find the rack-level date |
| E7 | l. 135-141 vs 147-175 | 332 carries two grades in one cell | Single grade per row, or state the two-claim exception |
| E8 | `research/claims_03.md` C3-C23, C3-C24, C3-C33, C3-C34, C3-C12 | Ledger grades and window out of step with the chapter | E4, E4, E4, E3, and 27 July |
| E9 | l. 108 | "2.3 times" is 2.264 | Optional: "about 2.3 times" |
| E10 | citations | `format_citations`, `audit_references`, `renumber_sources` not run; links to 29_references.md for entries 203 to 399 not checked here | Run `bookengine run format_citations --fix`, `audit_references`, `bookengine test -q` where the engine is installed |

## 7. What passed

Both blocks parse and run, 39 and 31 lines. Every changed or new number reproduces: FY factors, the 47 percent A100 to H100 rise, within-vendor -5 and +28 percent, Ho 2.8 and 2.7, the capex ratios, 2.26 (ROUNDING), ridge points, compounded rates. Calendar arithmetic (fiscal weeks, 90 days, 13-week quarter, 4 y 8 m 25 d) correct. The YAML record meets each step and the definition of done, with the three small defects above. Argument table chronological, complete, (s)/(b) correct. Diagram within limits, three evidence styles, coexistence drawn without hand-over arrows. Nordvik and Hansa agree with the canonical profile. No em-dashes.
