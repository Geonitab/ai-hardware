# Critic report, Chapter 12 (Systems and software), round 3 (closing)

Date: 2026-12-04. Reviewed: `docs/12_systems_and_software.md` after the editor's pass (`research/editor_12_round3.md`) against `research/QUALITY_RUBRIC.md` (all 30 items) and the Chapter 12 brief (`research/WRITING_PLAN.md` 2.1), with `research/claims_12.md`, `critic_12_round1.md`, `critic_12_round2.md`, `revision_12_round1.md`, `revision_12_round2.md`. No file other than this one was changed.

Checks run in this round: `fetch_eu_law get procurement --article 42` (read in full), `fetch_eu_law get data_act --article 25` and `--article 29`; the YAML block parses and its token arithmetic holds (W2 8,001, W3 1,536, W4 512, all within 8,192); every numeric token in the prose was searched for in the ledger (all present except the book's own arithmetic, 1.67 and 150, which the text shows with inputs); prose count (headings, caption and answer box included; tables, code, citations and Sources excluded) 6,977 words, under the 7,000 ceiling; the diagram PNG is newer than its `.mmd` and shows the round-2 labels.

Counts: 3 SUBSTANTIVE (S1 to S3), 13 COSMETIC (C4 to C16). This report is 2,360 words, under the 7,000 ceiling.

## Round-2 substantive resolutions: verified

- **S1 (Answer opens on the research question; proposition 1 limited to NVIDIA's two documents; "fabric" dropped).** Holds. The Answer starts with the software answer; proposition 1, the section heading, the Limitation cells of Helios, Gaudi 3, Ironwood and Trainium3, and the Summary all say no other vendor's reference architecture was opened. "Fabric" survives only in "buys the scale-up fabric with it (Chapter 11)", which is a pointer.
- **S2 (proposition 8 and "2026 sovereignty instruments").** Holds. Proposition 8, the Answer, the sovereignty paragraph and the Summary say: instruments assess cloud services; SOV-6 is one criterion; Parliament's description of CADA lists AI-optimised servers; no text opened sets a requirement on an accelerator purchase. The Framework is dated to October 2025 and the contract to April 2026.
- **S3 (four "dependences" against the definition).** Holds in the Answer, proposition 4, the section opener, the definitions paragraph and the Summary, with one relapse in the counter-position (S2 below).
- **S4 (equivalence under 3(a)).** Holds in the body and Table 12.5: paragraph 5 (equivalence, route 3(b)) and paragraph 6 (compliance of a standard-conforming tender, route 3(a)) match the text I read today, including the list of standards. The Answer and Summary compress paragraph 6 too far (S3 below).
- **S5 (T1 sentence in the Summary).** Holds; the sentence is gone and no new claim has taken its place. The Summary carries nothing that the body does not.

## Editor's five points: are they substantive?

All five are COSMETIC; each is listed below (C4 to C8) with a remedy. None changes a claim, a verdict or a conclusion. Point 6 (the repeated sentence) is the only one with a word-count consequence, and the chapter has 23 words of headroom.

## SUBSTANTIVE

**S1. Items 1, 23. "Efficiency parity is shown" contradicts the chapter's own definition and its Summary.**
Location: Answer in brief, "efficiency parity is shown in a few dated configurations, mostly by one analyst and one vendor"; counter-position, last paragraph, "efficiency parity is shown in a few dated configurations"; proposition 3, "the dated measurements of parity are few".
Problem: the definitions paragraph says "efficiency parity is the stronger condition that token-ledger terms are comparable at stated model, precision, context length, and latency target". The rows that are called parity are throughput comparisons (SGLang "match", MLPerf percentages). The Summary says of the one match that it carries "no cost or energy result", and the only cost figure (October 2025) is an E5 TCO normalisation with a gap against NVIDIA in two of three configurations. So by the defined sense no parity is shown anywhere; by the loose sense (a throughput match) it is. The Answer in brief and the Summary therefore differ on the same finding, and a hostile reader on either side (a rival to NVIDIA would say you understate; NVIDIA's partisans would say you overstate) can quote the first sentence against the definition.
Resolves it: replace "efficiency parity is shown in a few dated configurations" by "throughput matches are shown in a few dated configurations, with no cost or energy result" in the Answer and the counter-position, and "dated measurements of parity" by "dated throughput comparisons" in proposition 3. Net-zero words.

**S2. Item 23. "The documented dependence" reintroduces the sense the chapter disclaimed.**
Location: counter-position, "The documented dependence matters most to the two groups that meet all four tiers".
Problem: the definitions paragraph says the chapter "documents vendor-specific items, not all of which meet the definition of a dependence", and proposition 4 and the Summary say none is shown to lack an equivalent. This sentence uses "dependence" in the defined sense as if documented, which is round 2's S3 in one place that was missed.
Resolves it: "The documented vendor-specific items matter most to ...". Net-zero.

**S3. Item 18. Answer in brief and Summary state paragraph 6 more widely than Article 42(6) says.**
Location: Answer, "lets an authority specify by function, with the tenderer showing in its tender that its offer meets the requirements"; Summary, "specify by function, with the tenderer showing in its tender that its offer meets the requirements (paragraph 6)".
Problem: verified text of 42(6): the authority "shall not reject a tender ... which comply with a national standard transposing a European standard, a European technical approval, a common technical specification, an international standard or a technical reference system established by a European standardisation body", and "the tenderer shall prove ... that the work, supply or service in compliance with the standard meets the performance or functional requirements". The proof is by a tenderer whose solution complies with a standard. It is a protection for such tenders, not a general statement of what a functional specification does. The body (proposition 7 and the Technical specifications paragraph) says this correctly ("a standard-compliant offer"); the two compressions drop the qualifier and attach "(paragraph 6)" to the general statement. A procurement lawyer will read the Answer as the chapter's one-sentence statement of the law, and that sentence is imprecise.
Resolves it: in both places write "by function, where under paragraph 6 a tenderer whose offer complies with a listed standard shows in its tender that it meets the requirements". About 10 words more; offset by C8.

## COSMETIC

**C4. Item 29 (editor point 1). First mention of the AI Act without its instrument.** Location: "Chapter 22 treats the AI Act." STYLE_GUIDE asks for "Regulation (EU) 2024/1689" at first introduction. The sentence is a pointer with no legal content. Resolve: "Chapter 22 treats the AI Act (Regulation (EU) 2024/1689)." (4 words) or delete the sentence.

**C5. Item 29 (editor point 2). Mixed currency forms.** Location: "EUR 180 million" against "$132.3 billion" and "euro per million tokens". The USD figure is Dell's own and the EUR figure the Commission's, so source currency is the right rule. Resolve: keep the source currency, write "EUR 180 million" and "USD 132.3 billion" in prose (the quotation "$132.3 billion AI backlog" stays in the quoted form), or follow the book's convention if Chapter 21 sets one.

**C6. Item 29 (editor point 3). Sources entry form.** Some entries carry "(year)" after the author and the "n.d." entries do not. This mirrors the bibliography and is for the integrators with `renumber_sources` and `format_citations`; no content effect.

**C7. Item 29 (editor point 5). "OAM" undefined.** Table 12.1, Gaudi 3 row, "64 OAMs". Resolve: "64 OAMs (OCP Accelerator Modules)"; the ledger row 12A-28 uses the same term.

**C8. Item 6 (editor point 6). "No text opened sets a requirement on an accelerator purchase" appears four times.** Answer, proposition 8, the sovereignty paragraph, the Summary. The Answer and Summary repeat by design (item 1) and the proposition states what the paragraph supports, so the repetition affects no conclusion. Resolve: end the sovereignty paragraph's sentence with "(proposition 8)" and cut the restatement; this offsets S3's added words.

**C9. Item 23. "Below the framework" against the chapter's own tier order.** Location: Answer, proposition 4, section heading, Summary; Figure 12.1 puts the serving and training engine above the framework, and the closed TensorRT-LLM components are in the engine. The items are kernels shipped inside an engine, so the substance is right, but the location phrase is loose in the one place a reader tests it. Resolve: "at or below the framework tier" once in the section opener, with "the TensorRT-LLM binaries are kernels shipped inside an engine".

**C10. Items 20 to 22. Falsifier wording and scope.** Location: Summary paragraphs 2 and 3. (a) The T1 falsifier is quoted without "at stated latency, at scale" of the plan's statement; the verdict is unaffected (nothing here is at scale). (b) The T5 falsifier is a conjunction of supply, controls and software lock-in; this chapter reads only the software part, and "the falsifier is neither met nor ruled out" should say so. (c) `docs/01_introduction.md` is a 207-word stub and holds no falsifier statements, so the "Chapter 1 falsifier" cannot be compared with the actual Chapter 1 text; the integrators must check it when Chapter 1 is written. Resolve: "for the software part of the falsifier" in the T5 sentence; add "at stated latency and scale" to the T1 sentence.

**C11. Item 23. Scope label of the February 2026 row.** Table 12.3 labels it "W3 Decode", and the finding concerns disaggregated prefill with wide expert parallelism. Resolve: "W2 and W3 serving".

**C12. Item 8. The counts "ten and seven" cannot be derived from Table 12.2.** The ledger counts ten entries on vLLM's home page and seven on SGLang's README (the README also lists Moore Threads, and Trainium as in progress), while the table lists fewer by name. Resolve: "counted from the pages, 10 and 7 entries" or list the names.

**C13. Item 16. A label on a statement whose date has almost passed.** Location: "its stated 'well over a gigawatt of capacity online in 2026' is *expected* on Anthropic's statement, not verified". As of 2026-12-04, 2026 has 27 days left. Resolve: "stated in October 2025 for 2026 and not verified here", dropping the label.

**C14. Item 17. Proposition 6 states the book's position without attribution in a body section.** "Optionality has a price" is the book's reading and also T5's premise; the evidence is two citations and the admission that no cost was measured. Resolve: "On the book's reading, optionality has a price that this chapter can describe and cannot quantify."

**C15. Item 29 and readers' vocabulary. The Autorité quotations are untranslated French** ("semble avoir une position prépondérante", "ont été exprimées"). Board and employee-representative readers will not read them. Resolve: add the English meaning in brackets after each quotation (about 12 words; take them from C8's saving).

**C16. Item 23. "Equivalent" and "portable" carry three senses.** "Equivalent" appears in the dependence definition (a component with an equivalent on a second platform), in Article 42 ("or equivalent") and in the YAML key `equivalent_min` (a throughput ratio of 0.90); "not portable at that budget" uses portability for a cost, while the definition says portability means execution. The context separates them for a careful reader. Resolve: rename `equivalent_min` to `comparable_min` and write "recorded as not completed at that budget".

Two further small points that I do not count: Data Act Article 31 (exemptions for custom-built and some other services) is not mentioned, while the chapter already says reach to bare-metal GPU rental was not examined (I did not re-open Article 31 in this round); and Table 12.1 gives "about 120 kW" for NVIDIA's DGX rack beside the 150 kW per rack derived from the SU figure, which the text explains.

## Cross-checks the brief asked for

- **Answer in brief against Summary.** Same findings in the same order, with S1 above as the one difference (the Answer's "parity is shown"). Both say T5 and T1 are open; the Summary adds T3 (open for this chapter), the eight-GPU node remark and the counter-position.
- **T1, T3, T5 verdicts against evidence.** T1 open: the evidence is two GPU vendors, mostly throughput, one publisher for E1, so it cannot test a claim about fit across architectures, and the Summary says so. T3 recorded and not tested: 2 MW against 1.2 MW per SU, boundaries not itemised, no building lead time. T5 open: premise partly documented, no measured cost of leaving. No verdict claims more than its evidence.
- **Labels for the future.** Each forward statement carries one (HGX Rubin NVL8 availability, EUCS resumption, the Commission's open-standards statement, the Data Act charge rule, the next-generation envelope as speculation); the exception is C13.
- **Ledger traceability.** Every number in the prose is in `claims_12.md` or is shown as arithmetic with inputs (8 × 72, 150 and 250 kW, 330 kW and 2.64 MW, 2.0 / 1.2, 9,216 × 192 GB, 39 days). The Dell phrasing follows the corrected row 12A-30.
- **Conclusions confined.** The book's own positions sit in "What this means for a buyer", the Summary, the "Where a buyer's test fits" paragraph (marked as the book's inference), the "On the book's reading" clause on costs, and the counter-position's answer (the brief requires it). Proposition 6 is the one unattributed case (C14).
- **Hostile experts.** A GPU vendor's rival finds the E1 base stated as one publisher, the AMD-friendly rows labelled as AMD's account, and the older SemiAnalysis row dated. A data-centre operator finds TDP separated from provisioned capacity and the missing PUE, networking and storage load stated. A procurement lawyer finds Articles 42, 67 and 68 correctly mapped, the Swedish act declared unverified and no legal opinion given; S3 above is the one imprecision.

## Verdict

Three substantive objections remain (S1 to S3). Each is a one-clause fix with no change to any verdict, and the chapter is otherwise in the state the stop rule requires: no fact-check mismatch is open from my side, the editor's pass is applied, three rounds are complete, the YAML parses and the prose is under the ceiling. On the critic's side the chapter does not meet the stop rule until S1 to S3 are applied; after those edits I would close it on a check of the three sentences, without a further full round. If the three edits are applied and C4 to C16 are left to the integrators, no substantive objection would remain.
