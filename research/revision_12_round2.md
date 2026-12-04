# Revision record, Chapter 12 (Systems and software), round 2

Date: 2026-12-04. Reports resolved: `research/critic_12_round2.md` (S1 to S5, C6 to C14), `research/itarch_12_round2.md` (findings 1 to 18), `research/factcheck_12_round2.md` (N03, N27, non-blocking notes). Not committed.

Word count. Round 1 recorded 6,975 by the critic's round-1 method. Counted this round on the same text with two methods (headings, caption and answer box included; tables, code, citations and Sources excluded): tokens beginning with a letter or digit, 6,902 (6,965 before this round); plain whitespace split, as the round-2 critic counted, 6,977 (7,042 before). Both are at or below 7,000. Net change is about 65 words shorter.

Checks run in a throwaway copy (`/tmp/claude-0/s/972179347546/scratchpad/ch12_check2`): `integrate_refs.py` (the two problems reported are in `bibliography_13.md`, not Chapter 12), `format_citations --check` (0 problems), `audit_references` (no malformed citations, no missing anchors; 20 orphaned anchors belong to other chapters), `check_doc_numbering` (passed), `bookengine test -q -k 12` (1 passed, 2 skipped). The chapter YAML (44 lines) and the Appendix A YAML parse with a duplicate-key-rejecting loader; the chapter block is a recursive strict subset of the appendix block (every key and value equal); token arithmetic: W2 8,001, W3 1,536, W4 512, all within 8,192. `docs/29_references.md` is unchanged in the real tree.

## Critic, substantive

| Id | Disposition | What was done |
|---|---|---|
| S1 | fixed | Answer in brief now opens with the answer to the research question (vendor-specific items below the framework; equivalence not established; no cost measurement) and carries the hardware point after it, limited to NVIDIA's two SuperPOD documents. Proposition 1 restated to what those two documents and Table 12.1 show; "fabric" dropped (also from recommendation 2 and the Summary); the section heading names NVIDIA; the Limitation cells of Helios, Gaudi 3, Ironwood and Trainium3 now record that no reference architecture or facility envelope was opened. |
| S2 | fixed | Proposition 8, Answer in brief, Summary and the sovereignty paragraph restated: instruments assess cloud services; SOV-6 is one criterion and Parliament's description of CADA lists AI-optimised servers; no text opened sets a requirement on an accelerator purchase or an open software stack. "2026 sovereignty instruments" removed; the Framework is said to date from October 2025 (body already did). Heading of the section changed from "stop short of the accelerator" to "assess cloud services". |
| S3 | fixed (restated, definition kept) | Proposition 4 now says vendor-specific components, tool limits and a licence clause are documented, none shown to lack an equivalent, no cost measured. Section heading and opener say which items do not meet the definition (kernel point generational; translation tools mitigations; licence a clause; closed components in one engine while vLLM and SGLang list a second platform). Definitions paragraph says "not all of which meet the definition of a dependence"; Summary and Answer changed to "vendor-specific items", with translation tools and the clause as limits on leaving; T5 premise "partly documented". |
| S4 | fixed | Article 42 text read with the tool (live). Proposition 7, Answer, Summary, Table 12.5 row, recommendation 6 and the Nordvik paragraph now put the 3(a) route under paragraph 6 (tenderer shows in its tender that its offer meets the requirements; "proof of compliance, not of equivalence") and equivalence under 3(b) and paragraph 5. Paragraph 6 given its full list of standards; one clause says paragraph 6 protects tenders that comply with the listed standards and that nothing read shows a vendor interface is one. N03 fixed (below). Ledger: 12C-25 correction note, new row 12C-49 (paragraph 6, E2, retrieved 2026-12-04, quote from the tool). |
| S5 | removed | The Summary sentence on T1 and fit deleted; the T1 paragraph now starts "For T1, the Chapter 1 falsifier is ...". |

## Critic, cosmetic

| Id | Disposition | What was done |
|---|---|---|
| C6 | softened | "Rose" removed everywhere: T3 paragraph says the requirement is higher in the later document (about 2 MW against 1.2 MW per SU) with boundaries not itemised in either, so not known to be comparable; Summary and recommendation 2 likewise ("one observed step" removed). |
| C7 | fixed | Answer in brief now says T5 and T1 remain open; it and the Summary cover the same findings (portability claim, efficiency evidence, orchestration, Article 42, sovereignty). |
| C8 | fixed | "A dozen" replaced by "ten and seven platform entries" (the section-3 count sentence shortened to a back-reference); "long-standing" removed ("the earlier route"). |
| C9 | fixed | Table 12.3 row 1 grade is "E1 (independence qualified by vendor support)"; the limitation already states the AMD support. |
| C10 | fixed in text; figure to be relabelled by the designer | Alt text now matches the caption. The `.mmd` changes needed are listed in the hand-over below. The text already says tier "Kernels and libraries" and treats collectives as not shown. |
| C11 | fixed | "The practical guide proposes a way to measure it."; recommendation 8 now "one way to keep a requirement to what can be shown is to name the part of the stack it applies to". |
| C12 | fixed | Software "tiers" kept; the facility class is written in full as "the Uptime Institute Tier 3 facility class". |
| C13 | fixed | See word count. Cuts: T3 tail, NVIDIA design-intent sentence, Dell tail, datasheet clause, UXL "steering", counter-position upstream sentence, Davis duplication, TorchTPU 5,000-models clause, regulator and Swedish-act clauses, Hansa and Nordvik trailing clauses, "Read the table", and others. No source was lost from the Sources list. |
| C14 | fixed | (a) Paragraph 6 lists the five standards and systems as the text does. (b) Article 68(1)(b) added: verifiable environmental externalities such as greenhouse-gas emissions (body and Table 12.5 row). |

## IT-architect findings

| No. | Disposition | What was done |
|---|---|---|
| 1 | fixed | Five places restated (see S4); ledger row 12C-49 for paragraph 6; chapter compared with `fetch_eu_law get procurement --article 42`. |
| 2 | fixed | Rented manifest lists only tokens per second per user and per accelerator and euro per million tokens; rack, joules and the multi-node job moved to `owned_adds` in Appendix A. Platforms carry `scope: node`. |
| 3 | fixed | Throughput threshold has `direction`, `ratio`, `workloads: [W2, W3, W4]`, `at: highest_concurrency_meeting_latency`, `viable_min`, `equivalent_min` and `equivalent_effect: label_in_report`; `concurrency` added to the chapter workloads; step 6 states the rule; quality and cost carry `direction`; `latency_target_met: required` added. |
| 4 | fixed | `pinned.software` is keyed by platform (three one-line mappings); `model_hash` added to the chapter. |
| 5 | fixed | Chapter keys added: `porting.over_budget_outcome` (step 4), `correctness` (step 5), `licence_checklist` (step 7), `report` with `signed_by` (step 8), `evidence.measurer`. Chapter says it is the reduced manifest and a strict subset of Appendix A; the definition of done says the rented variant can be rerun from it. |
| 6 | fixed | `scope: node` replaces `scope: instance` in chapter and appendix; appendix intro states the vocabulary and that a rented instance is read at node scope. |
| 7 | fixed | `euro_per_million_tokens` has `basis: contract_price_over_measured_tokens`, `boundary: instance_only` and `same_basis_on_all_platforms: true`; the appendix adds the owned basis (acquisition, energy, facility share, assumed utilisation). |
| 8 | fixed | W1 entry commented "porting and correctness only; no throughput threshold"; throughput threshold applies to W2 to W4. |
| 9 | fixed | `rehearsal_metric: hours_to_first_output_within_quality_tolerance`; step 7 reworded to match. |
| 10 | fixed | `concurrency`, `translation_tools_used` and `latency_target_met` now in the chapter; the subset is checked by script. |
| 11 | fixed | See C8. |
| 12 | fixed | Ledger row 12C-50 (maturity table of the DRA driver v0.5.1, verbatim, retrieved 2026-12-04) and notes on 12C-21 and 12C-22. The chapter claim stays. |
| 13 | fixed | The DRA page text was searched; no occurrence of "NVLink", "utilization", "utilisation". Ledger note on 12C-01; table wording "The page text has no mention of NVLink or of utilisation gain". |
| 14 | fixed | Kueue TAS row: "an administrator-defined hierarchy of node labels (for example block and rack)"; ledger note on 12C-10. |
| 15 | fixed | GRES row: "By default, sharing does not fence processes or constrain device memory"; note on 12C-17. |
| 16 | softened | Slurm row quotes the page ("must be a power of two larger than the prior values") and says it is read here as a power-of-two multiple, with the page labelled 26.11 and older releases possibly different. The multiple reading is the book's, not the page's; ledger note on 12C-13. The release-notes check on 23.11 remains not made (carried). |
| 17 | fixed | See word count; both methods at or below 7,000. |
| 18 | partly fixed | Appendix intro: identifiers "used for this example only and are illustrative". The Chapter 13 use of HWD-NR-1301 is outside this task and is for Chapter 13's reviewer. |

## Fact-check

| Item | Disposition | What was done |
|---|---|---|
| N03 | fixed | Body now states 42(4) as the text does (bar unless justified by the subject-matter; exceptional reference only where no sufficiently precise description under paragraph 3 is possible; then "or equivalent"). Ledger 12C-25 carries a dated correction note. Table 12.5 row aligned. |
| N27 | removed | "Read to about 100,000 of 129,000 characters" deleted from Table 12.3. |
| N05 | fixed | Paragraph 6 list now complete. |
| N34 | fixed | "not a location" replaced by "not a synonym for on-premises", the source's phrase. |
| S-13 | carried | The MIG sentence did not re-match in round 2 and was verified in round 1; the chapter keeps "MIG only if pre-partitioned" and the ledger quote stands. Not re-verified here. |
| S-18, S-19 | no change | Notes need no action (the 1233 navigation shows a TPU subpage; the CoreWeave date follows the dateline). |
| S-22 and bibliography | fixed | Sources entries and `research/bibliography_12.md` for 1250 and 1244 now read "README and LICENSE", as for 1254. |
| R066 (optional) | fixed | "steering-member logos" now "member logos". |

## Disputed

None disputed outright. Two points of method: the word count differs by 75 between the two methods and the chapter now satisfies both; and the Slurm "power of two" reading rests on the IT architect's NVL72 example, so the chapter states it as a reading.

## Hand-over for the graphic designer (`docs/images/diagram_12_systems_software.mmd`; the PNG is not rendered)

1. Node `B1`: change the label `API coverage wide, ends here` to `API coverage stops being a measure of support`.
2. Node `K`: change the label `Kernels and collective libraries` to `Kernels and libraries`.
No other label changes; `B2` ("Efficiency parity not established") and the alt text in the chapter already agree with the caption.
