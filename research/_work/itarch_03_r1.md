# IT-architecture validation, Chapter 3 (round 1)

Scope: `docs/03_from_cpu_to_accelerator.md` (448 lines read in full), `research/claims_03.md`, `research/bibliography_03.md`, `research/bibliography_02.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `docs/images/diagram_03_from_cpu_to_accelerator.mmd`. The chapter was not edited. Scripts were extracted to `/tmp/claude-0/s/258790160884/scratchpad/ch3/` and run with `python3 -I`. `bookengine` is not installed in this environment, so `bookengine test -q` and `check_mermaid_diagrams` could not be run; everything below is by hand and script.

## Verdict

One structural defect (duplicated results table with a stray "The", lines 222 to 232), one input inconsistency in the NVIDIA FY2026 split (Compute plus Networking does not sum to Data Center), one unresolved ambiguity in the Q3 FY2027 row (is USD 107.6 billion Data Center or total revenue), one misleading sentence on "rounded" Hennessy and Patterson labels, grade-count mismatches in three timeline rows, and several small gaps in the YAML record against the practical guide. All other derived numbers reproduce.

## 1. Code blocks

| # | Lang | Lines | Parses/runs | Result |
|---|---|---|---|---|
| 0 | python (l. 173-209) | 35 | Runs under `python3 -I`, no error | Output matches the results table (see 2.1 to 2.5) |
| 1 | yaml (l. 253-275) | 21 | `yaml.safe_load` parses (the two bare dates load as dates) | See below |

No JSON blocks. Both blocks are under 60 lines. No attack tooling.

The Python block reproduces only the table "Running it gives the following results". Several other figures labelled "the book's arithmetic" (1.4 FY2023 factor, 2.3 times, 1.7 and 1.8 capex factors, 1.9 to 2.0, 32 times, about 14,000, 1.7 to 20 tokens per parameter, Networking against Compute factors, four years and nine months) are not in the script. The sentence "can be reproduced with the script" (l. 171) is true only for the table. Suggestion: add six lines to the script for the capex, Networking/Compute, 32 times and 14,000 figures, or reword l. 171.

### YAML claim-dating record against the practical guide

| Check | Finding |
|---|---|
| `as_of` 2026-12-04, `recheck_by` 2027-03-04 | MATCH: step 8 default is 90 days; 2026-12-04 plus 90 days is 2027-03-04 |
| `source.id` 375, `published` 2026-11-17, `grade` E4 | MATCH with bibliography entry 71 (press release 17 November 2026), table row "2026, quarter ended 25 October" (E4) and ledger C3-C13 |
| `first_shipped` "quarter ended 2026-10-25, per the vendor" | MATCH with the table row and C3-C13 |
| `future_statements` "second half of fiscal 2027", `stated_by` 10-K (373) | MATCH with C3-C12; labelled `expected` (step 7). The note "Superseded by the shipping statement" is acceptable; strictly the expectation was met early inside the stated window |
| `dates.generally_available` | INCONSISTENT with step 3 and the Definition of done, which allow only a date or "not found". The record writes "not verified; partners' own pages not opened". It also omits that ledger C3-C13 records NVIDIA reporting general availability on Oracle Cloud Infrastructure and Google Cloud A5X instances. Suggested value: `"not found in a primary partner source; vendor reports GA at OCI and Google Cloud (source 375)"` |
| Step 1 (product, generation, scope, precision) | `subject` has vendor, product, scope; generation and precision are absent. Add `generation: "Vera Rubin"` and `precision: "not applicable (rack-level claim)"` |
| Step 4 (who states each date) | Only `announced` and `first_shipped` carry an attributor, in prose; `generally_available` has none. Add `stated_by` per date or a short convention |
| Step 5 (convert fiscal date to period) | `announced` says "unveiled in fiscal 2026" without the period. Fiscal 2026 ended 25 January 2026 (the guide's own step 5 example). Add "(27 January 2025 to 25 January 2026)" |
| Roles and Definition of done (second person opens the source and signs) | The record has no owner or verifier field. Add `owner` and `verified_by` (role titles) and `verified_on` |

## 2. Recomputed numbers

Legend: MATCH = identical at the chapter's precision; ROUNDING = differs only in the last printed digit, acceptable; ERROR = wrong or unsupported.

### 2.1 Growth rates and doubling times

| Item (location) | Chapter | Recomputed | Status |
|---|---|---|---|
| 2X per 20 years as annual rate (l. 215, 227) | 3.5 percent | 2^(1/20) - 1 = 3.53 percent | MATCH |
| 3 percent a year doubles in (l. 215) | about 23 years | ln2/ln1.03 = 23.45 years | MATCH |
| H&P implied doubling at 52, 23, 12, 3 percent | 1.7, 3.3, 6.1, 23.4 y | 1.66, 3.35, 6.12, 23.45 | ROUNDING (3.35 to 3.3 is round-half-even of the script's formatting; 3.4 by hand; harmless) |
| "The printed labels are rounded" (l. 215, 227) | all four labels | RISC: 2X per 1.5 y is 58.7 percent, not 52 (a 7-point gap). Multicore: 2X per 3.5 y is 21.9 percent, not 23. Amdahl 12.2 percent (fine). End of the line 3.5 versus 3 (fine) | ERROR in wording: only the last two are rounding. Suggest: "the printed labels are approximate; the widest gap is RISC, where 2X per 1.5 years would be 59 percent, so use the printed percentage with its scope" |
| Epoch 4.1 times a year to doubling | 5.9 months | 12/log2(4.1) = 5.89 | MATCH |
| Epoch 5 times a year | 5.2 months | 5.17; dashboard says 5.2 | MATCH |
| Ho 8, 5, 14 months to factor per year | 2.83, 5.28, 1.81 | 2.83, 5.28, 1.81 | MATCH |
| "bounds differ by a factor of three" (l. 229) | 3 | 5.28/1.81 = 2.92 | ROUNDING |
| Ho central estimate in body: 8.4 months | not converted | 2.69 times a year (8 months gives 2.83) | Note: l. 136 uses 2.8 "from 8 months", consistent with the abstract; state "2.7 from 8.4" or leave |
| Tokens per parameter GPT-3 to Chinchilla (l. 97) | about 1.7 to 20 | 300 B/175 B = 1.71; 1.4 T/70 B = 20.0 | MATCH (inputs from ledger C3-B36 and C3-A36) |

### 2.2 Ridge points and V100 to A100

| Item | Chapter | Recomputed | Status |
|---|---|---|---|
| TPU v1: 92e12/34e9 | 2,706; "near 2,700" (l. 81) | 2,705.9 | MATCH |
| V100: 125e12/900e9 | 139 | 138.9 | MATCH |
| A100 dense: 312e12/1555e9 | 201 | 200.6 | MATCH |
| A100 with sparsity (624) | 401 | 401.3 | MATCH |
| Peak ratio 312/125 | 2.50 | 2.496 | MATCH |
| Bandwidth ratio 1555/900 | 1.73 | 1.728 | MATCH |
| Ridge rise V100 to A100 | 44 percent | 1.4446 | MATCH |
| "73 percent more bandwidth than the V100" (l. 89) | 73 | 72.8 percent; matches NVIDIA's own "73%" in C3-B34 | MATCH |
| Chapter 2 ridge points 247 to 315, H100 295 (l. 234) | 247 to 315; 295 | Chapter 2 table: MI300X 247, H100 295 (989.5/3.35 = 295.4), MI355X 315 | MATCH. "Rose over three generations and then held" (139, 201, 295, then 247 to 315) is loose: 247 is below 295. "held in a band" is safer |

### 2.3 NVIDIA revenue

| Item | Chapter | Recomputed | Status |
|---|---|---|---|
| FY2023/FY2022: 15,005/10,613 | 1.4 | 1.414 | MATCH |
| FY2024/FY2023 | 3.2 | 3.167 | MATCH |
| FY2025/FY2024 | 2.4 | 2.424 | MATCH |
| FY2026/FY2025 | 1.7 | 1.682 | MATCH |
| FY2026/FY2023 | 12.9 | 12.91 | MATCH |
| One quarter of FY2027 against the whole of FY2024 | 2.3 | 107,600/47,525 = 2.264 | ROUNDING (2.26 rounds to 2.3) |
| Q3: 1.21 on prior quarter, 2.10 on a year earlier | 1.21, 2.10 | 21 percent and 110 percent in the source are consistent with 1.21 and 2.10; implies prior quarter about 88.9 billion and year-earlier about 51.2 billion | MATCH as arithmetic; see 2.3a |
| FY2025 Networking 12,990/8,575; Compute 102,196/38,950 | 1.5; 2.6 | 1.515; 2.624 | MATCH |
| FY2026 Networking 31,334/12,990; Compute 162,361/102,196 | 2.4; 1.6 | 2.412; 1.589 | MATCH |
| FY2025 split sums to Data Center | 102,196 + 12,990 | 115,186 | MATCH |
| FY2024 split sums | 38,950 + 8,575 | 47,525 | MATCH |
| **FY2026 split sums** | 162,361 + 31,334 (l. 110) | **193,695, not 193,737 (difference 42)** | **ERROR in an input**: one of the three printed numbers is wrong, or the 10-K has a further line. Re-open source 373 and correct l. 110 and ledger C3-C16. The factors at displayed precision are unaffected |
| "Networking share fell before it rose" (l. 318) | fell, then rose | 18.0 percent (FY24), 11.3 (FY25), 16.2 (FY26) | MATCH |
| Four production steps within "at most four years and nine months" (l. 322); "under five years" (l. 344) | 4 y 9 m | FY2023 began 31 January 2022; Q3 FY2027 ended 25 October 2026; interval 4 y 8 m 25 d | MATCH |
| Fiscal year ends (last Sunday in January; 25 October 2026 is 39 weeks after 25 January 2026) | as printed | 29 Jan 2023, 28 Jan 2024, 26 Jan 2025, 25 Jan 2026, 25 Oct 2026 are all Sundays; 27 July 2025 is a Sunday | MATCH |

**2.3a Q3 FY2027 row (l. 111), open question.** The ledger quote for C3-C18 reads "Third-quarter revenue was $107.6 billion, up 21% from the previous quarter and up 110% from a year ago". The ledger claim text attaches 107.6 to Data Center and gives total revenue as 115.8. The quote as printed reads like the total-revenue headline. If 107.6 is total revenue, the table row (a Data Center series) and "2.3 times the whole of fiscal 2024" are wrong in kind. The year-earlier implied figure (51.2) would match a Data Center figure of the year before, which supports the chapter, but the evidence is inferential. Action: re-open source 375 and quote the Data Center line itself. Separate ledger error: C3-C18 limitation says one quarter "now exceeds the full-year FY2025 figure"; 107.6 is below 115.186. The chapter correctly compares with FY2024, so the chapter is unaffected, but fix the ledger.

### 2.4 Capital expenditure

| Item | Chapter | Recomputed | Status |
|---|---|---|---|
| Alphabet 91.4/52.5 | 1.7 | 1.741 | MATCH |
| Amazon 128.3/77.7 | 1.7 | 1.651 | ROUNDING (1.65 rounds to 1.7) |
| Microsoft FY2026/FY2025: 115.948/64.551 | 1.8 | 1.796 | MATCH |
| Amazon 2026 guidance 220/128.3 | 1.7 | 1.715 | MATCH |
| Meta 135 to 145 over 72.22 | 1.9 to 2.0 | 1.869 and 2.008 | ROUNDING (1.87 to 2.01; "1.9 to 2.0" is fair) |
| Inputs against ledger (C3-C39 to C3-C44) | 52.5, 91.4, 77.7, 128.3, 72.22 (2.524 lease principal), 135 to 145, 44.477, 64.551, 115.948, 172.2 | all identical | MATCH |

Note for the capex table: Meta's 72.22 includes 2.524 of finance-lease principal; the chapter's definition cell says so. Meta's 2025 figure is the only Meta figure, so no Meta year-on-year factor is given (correct, the 2024 figure is not in the ledger). Dating: "Amazon... 172.2 in the nine months to 30 September 2026 (a result)" is labelled correctly.

### 2.5 Other derived figures

| Item | Chapter | Recomputed | Status |
|---|---|---|---|
| Transformer FLOP: 8 GPUs x 3.5 days x 9.5 TFLOPS | 2.3 x 10^19 | 2.298 x 10^19 | MATCH |
| GPT-3/Transformer | about 14,000 | 3.14e23/2.3e19 = 13,652 | ROUNDING (about 14,000 is fair; "an order of magnitude only" is stated) |
| AI Act threshold over GPT-3 estimate | about 32 times | 1e25/3.14e23 = 31.85 | MATCH |
| H100 announcement to ChatGPT, "about eight months" | 8 | 22 Mar to 30 Nov 2022 = 253 days = 8.3 months | MATCH |
| Trn1 GA to ChatGPT, "seven weeks" | 7 | 10 Oct to 30 Nov = 51 days = 7.3 weeks | MATCH |
| ILSVRC 15.3 versus 26.2 | as printed | ledger C3-B12 | MATCH |
| ASML 48 against 44 | not derived | 9 percent rise, not stated in the chapter | n/a |

## 3. Timeline table (l. 144 to 164)

- All 21 rows have five columns: year and status, event, constraint relieved, next binding layer, grade and source. No row is missing a column.
- Source numbers: every cited number exists in `research/bibliography_03.md` or `bibliography_02.md` (203, 208, 209 in 02; 301 to 399 in 03). Numbers 2, 14, 15 are earlier-volume entries and exist in `docs/29_references.md`. Numbers 203 to 399 are not yet in `docs/29_references.md`: the links `29_references.md#source-NNN` will not resolve until `research/integrate_refs.py` is run. Bibliography entries 306, 313, 325, 345 and 391 are uncited in this chapter (they will be dropped by `renumber_sources --apply` unless another chapter cites them).
- Chronological order: 2012, 2015, 2017 (10 May, 17 May), 2019-12-03, 2020, 2020, 2022 (22 Mar, 10 Oct, 30 Nov), 2023, 2023, 2024 (18 Mar, 10 Apr, Dec), 2025, 2026, 2026, 2026 H2. Order holds, with one wrinkle: the row "2023, November and December" begins with 9 November (TPU v5e GA) but follows the row for 13 November (H200). Suggest placing it first, or splitting. The legend (l. 142) says "the year is the year of availability", but rows keyed "announced" (2017, 2022, 2023, 2024) are keyed by announcement year; the legend should say "year of the first dated event; status shown in the cell".
- Announced versus shipped is marked on V100, TPU v2, A100, H100, H200, Blackwell, MI300X/v5p; the rows for AWS Inf1/Trn1, Maia 100 (announced, no deployment date), MTIA and Trillium use "generally available"/"announced" in the event text, which is adequate. Maia 100 is listed inside the multi-product row as "announced 15 November", correct.
- Grade-count mismatches (one grade per source expected):
  - Row "2023, November and December": four sources (377 E4, 378 E3, 388 E3, 384 E3), two grades printed ("E4, E3"). Correct to "E4, E3, E3, E3" or tag each source.
  - Row "2026": three sources (379 E3, 385 E4, 387 E4), two grades printed ("E3, E4"). Correct to "E3, E4, E4".
  - Row "2026, quarter ended 25 October": two sources (375 E4, 390 E4), one grade "E4": acceptable.
  - Row "2017, announced 17 May": 333 is E3 and 334 is E2 but only "E3" is printed; add "E2 for the TPU v4 paper".
- Source-stated (s) versus book's reading (b): the text claims three (s) documents (AlexNet, first TPU, GPT-3) and the table has (s) in exactly those rows. The GPT-3 row marks "Constraint relieved: aggregate memory and compute through parallelism (s)" and "L2 Memory (s)". Ledger C3-B37 supports only that model parallelism was used "without running out of memory"; the paper does not name memory as the next limit. The ledger itself (l. 125) lists "C3-B37 GPT-3 memory and cluster network" under "source says", but its limitation text says "Source says model size exceeded single-GPU memory". The chapter text (l. 95) already concedes "the paper's statement is about memory". Recommendation: keep (s) for the memory statement, mark the "constraint relieved" cell (b), and soften l. 167, l. 318 and l. 350 from "name the next limit after arithmetic" to "record memory as the limit that shaped the design" for GPT-3.
- Consistency of the last two columns: row "2026, quarter ended 25 October" gives "Constraint relieved: Not assessed" with "Next binding layer: L4 Facility and L5 Energy (b)". A next layer without a relieved one is inconsistent with the other rows; set both to "Not assessed" or add the relieved constraint.
- Row 2015 grade: "E2 paper; 92 TOPS is E3" while the ledger (C3-B22) grades the 92 TOPS claim E3 and C3-B24 E2: consistent.
- Row dated "2024-12" mixes AWS GA 3 December and the Google release note of 16 December; the ledger (C3-C23) notes Google's blog of 11 December says GA. Acceptable, as the cell names the release note.
- Row "2026, second half, expected": Intel sampling expected; grade E3 matches ledger C3-C37. Correctly labelled *expected*.

## 4. Mermaid diagram

Source (9 nodes, 8 edges): A Dennard scaling ends; B Power limits single threads; C Specialised parallel engines; D L1 Silicon: arithmetic relieved; X Scaling laws and LLM demand; E L2 Memory binds; F L3 Interconnect binds; G L4 Facility, L5 Energy: to be tested; H Token ledger as the unit.

- Limits: 9 boxes (max 12): pass. Words: all at most 5 except G with 7 (max 7): pass, at the limit. Characters: longest is G with 36 (max 45): pass. No label is truncated.
- Logic: the spine A to H agrees with the chapter order. Problems:
  1. The edge X to E ("Scaling laws and LLM demand" into "L2 Memory binds") reads as demand causing the memory limit. The chapter says the opposite for the hardware (l. 103: the shock "met an existing generation and cannot have caused it; what it changed is volume") and the memory limit is source-stated from 2012, 2015 and 2020, before and independent of the demand shock. Suggest X to H (demand feeds the token ledger) or X to F/G, or label the edge "volume".
  2. Evidence level is not visible. The caption says L1 to L3 follow the sources and L4 and L5 are the book's reading, but E and F share one style (`geon-accent`), although L2 is source-stated and L3 is partly supported (one sourced observation plus the book's reading, l. 318). Suggest a distinct class for F or "(partly the book's reading)" is too long; a legend line in the caption is enough: "L2 source-stated; L3 partly; L4 and L5 the book's reading".
  3. D is "L1 Silicon: arithmetic relieved" but the chapter calls the L1 relief a series of steps (AlexNet, V100, first TPU, A100); the box is fine as a summary.
  4. Direction: `flowchart TB` with X placed on a side branch makes the layout wide at the top; readable at 9 nodes. The PNG exists (`diagram_03_from_cpu_to_accelerator.png`); whether it matches the source could not be checked without the engine.
- Caption (l. 11) and alt text (l. 9) are adequate; the alt text repeats the figure title only. Suggest alt text that states the sequence.

## 5. Nordvik Region and Hansa Mutual (l. 340 to 344)

Every statement agrees with `docs/EXAMPLE_ORGANISATIONS.md`:
- Nordvik: no data centre of its own, regional shared-services platform and a public cloud contract, heaviest work on a national or EuroHPC allocation, demand W2/W3 at interactive latency, W4, W5 at the edge in hospital imaging, small W1, constraints data residency and public procurement: all present in the "In this book" profile.
- Hansa: commercial cloud inside the Union, colocation in Germany for a fixed-size inference estate, research cluster for training and catastrophe-model work, compute outside the Union in a separate arrangement under export-control review: all present.
- No headcounts, identifiers (AIDR, HWD, TKL, SRD) or new organisational facts appear in the chapter, so nothing needs to be added to the profile. The chapter's derived advice (contract names a generation and a delivery date; ask which accelerators are installed; claim-dating record in tenders; refresh as planning input) is the book's reading and is presented as such.
- Minor: the profile's "Where each fact appears" table does not list Chapter 3 for any Nordvik or Hansa fact; if Chapter 3's paragraph repeats the profile's demand mix, add Chapter 3 to the row "Nordvik's mixed demand" and "Hansa's hybrid" or shorten the chapter to refer to Chapters 21, 24 and 25.
- The profile says the book's narrative is set from December 2026; the chapter's `as_of` 2026-12-04 and "status as of 2026-12-04" agree.

## 6. Errors and corrections, in order of priority

| # | Location | Problem | Correction |
|---|---|---|---|
| 1 | l. 222 to 232 | A stray "The" (l. 222) and a second, slightly different copy of the results table follow the first (l. 213 to 220). Two versions of the reading column disagree in wording | Delete l. 222 to 232 and keep one table (the first has the clearer Hennessy and Patterson caveat) |
| 2 | l. 110 and ledger C3-C16 | Compute 162,361 plus Networking 31,334 is 193,695, not 193,737 | Re-open source 373; correct whichever of the three numbers is wrong |
| 3 | l. 111 and ledger C3-C18 | Quote reads "Third-quarter revenue was $107.6 billion"; the claim text calls it Data Center. Ledger also says one quarter "now exceeds" FY2025 (false: 107.6 < 115.2) | Re-open source 375, quote the Data Center line; correct the ledger limitation |
| 4 | l. 215, 227 | "The printed labels are rounded" is not true for RISC (59 percent implied against 52 printed) or multicore (21.9 against 23) | Replace with "approximate"; name RISC as the widest gap |
| 5 | l. 157, 162 | Grade lists shorter than source lists | Supply one grade per source (see section 3) |
| 6 | l. 157 | Row begins 9 November, placed after 13 November | Reorder |
| 7 | l. 152, 167, 318, 350 | GPT-3 counted as a document that "names the next limit"; the paper says only that model parallelism avoided running out of memory | Soften or mark "constraint relieved" as (b) |
| 8 | l. 163 | "Not assessed" relieved constraint beside an assessed next layer | Make both "Not assessed" or fill both |
| 9 | l. 253 to 275 | YAML: `generally_available` wording contradicts step 3 ("not found"); omits vendor-reported GA; missing generation, per-date attributor, fiscal period, owner and verifier | See section 1 |
| 10 | diagram edge X to E | Suggests demand caused the memory limit | Re-route X (see section 4) |
| 11 | l. 171 | "Can be reproduced with the script" holds only for the table | Add the other calculations or reword |
| 12 | l. 234 | "rose over three generations and then held" while 247 is below 295 | "then stayed within 247 to 315" |
| 13 | l. 142 | Legend says year of availability; several rows are keyed by announcement | Reword legend |
| 14 | citations | Labels such as "[305, Hennessy & J.L. and Patterson, 2019]", "Thompson & N.C. and Spanuth", "Sevilla & J. and Roldán", "Dean & J. and Hölzle", "Vahdat & A. and Lohmeyer", "Wang & S. and Kanwar", "Hernandez & D. and Brown", "ASML (n.d.), n.d.", "ASML Holding N.V" (no full stop) are malformed. They come from the bibliography entries (`Hennessy, J.L. & Patterson, D.A.`) | Rewrite those entries as "Surname and Surname" and rerun `format_citations --fix` |
| 15 | `29_references.md` | Entries 203 to 399 are not in the book's bibliography yet, so every link in the chapter is dead until integration | Run `research/integrate_refs.py`, then `renumber_sources --apply`, `format_citations --fix`, `update_reference_backlinks` |

## 7. Ledger items found while checking (not in the chapter)

- C3-A15 limitation says the CISC era is 2.5 years because "1.22^3.5 = 2.0". That is backwards: ln2/ln1.22 = 3.49, so 3.5 years is the doubling time at 22 percent and the slide's "2X/3.5 yrs" is the consistent one. The chapter does not use CISC; correct the ledger note before anyone does.
- C3-A29 and the chapter agree on 8 months (abstract) and 8.4 months (body); the Python uses 8.

## 8. What passed

Python runs and agrees with its table; YAML parses; every other derived ratio matches or rounds correctly; TPU, V100 and A100 ridge points and their ratios are correct; the Hennessy and Patterson 3.5 percent claim is correct as stated; fiscal-date arithmetic is correct; Nordvik and Hansa statements agree with the canonical profile; the diagram is within the box, word and character limits; every timeline row has all five fields and every source number exists in the research bibliographies.
