# Quality rubric: thesis level

Date: 2026-12-04. For the writers, the critic, fact-check and editor sub-agents and the integrators of *AI Hardware* (Book 17). The bar set by the author: the result must be at the level a doctoral student could submit as a thesis, must get to the bottom of the questions and must not be a mass of text. Companion to `research/WRITING_PLAN.md`. Where this rubric and `docs/CHAPTER_AUTHORING_GUIDE.md` differ on a point, the stricter applies.

Each item is a test the critic can answer yes or no, with a location. A "no" is an objection; section 6 says which objections are substantive.

## 1. Question and argument

1. **Stated research question.** The chapter states one research question in the box after its opening paragraph, and the question can be answered from the evidence the chapter uses. The answer in brief (written last) matches the Summary.
2. **An argument, not a survey.** The chapter makes a claim that can be wrong, in five to eight numbered propositions, each supported in the text and traceable to evidence. Description with no proposition it supports is cut.
3. **Counter-position taken seriously.** The strongest opposing view (named in the brief) is stated at its best, with the evidence for it, and answered or conceded. Straw positions are an objection.
4. **Counter-evidence and limits stated.** Every domain table or claim shows what weakens it: failures, retractions, single-source or vendor-source status, abstract-level checks, selection effects. The evidence files' *Limitation* column is carried into the chapter, not only into the ledger.
5. **Scope.** What the chapter does not claim is said once, where the reader would otherwise assume it.
6. **No padding, no repetition.** No sentence restates another sentence or another chapter. A concept is defined only in its home chapter (WRITING_PLAN 0.1) and used elsewhere with a pointer. Every paragraph does work: removing it would lose a claim, an example, a counter or a transition the argument needs.
7. **No unsupported superlatives.** "First", "largest", "unprecedented", "breakthrough", "revolutionary", "dramatic", "solved" appear only with a source and a date that supports the exact word, or not at all. "Solved" is used only where the deciding instrument says so.

## 2. Evidence and citation

8. **Every factual claim is cited** to a source that exists in the bibliography (or in the writer's `research/bibliography_NN.md` within the reserved range, WRITING_PLAN section 5), in the form `([N, Author, Year](NN_references.md#source-N))`, and to an **ledger row** that is listed in the chapter's claims ledger `research/claims_NN.md`. No claim is made on memory.
9. **Grade named.** Each quantitative product claim carries its evidence grade (E1 to E5) in the ledger, and the text says "vendor-reported" or "specification" where that is what the source is.
10. **Primary over secondary.** A claim about a paper, rule, dataset or release rests on the primary document where one exists; secondary reports are marked as such. Quotations are short, exact and re-checked against the live page.
11. **Dates and versions.** Figures, rules and statuses carry a date (retrieval or as-of). Legal statements say as of when and, for national law, which member state.
12. **The ledger is complete.** The fact-check sub-agent re-opened every cited source and compared sentence, ledger row, bibliography entry and source; zero mismatches remain, and every unverifiable item is removed or recorded in `research/open_issues_NN.md`.
13. **No invented sources**, no category descriptions as citations, no placeholders, no `YYYYMM` strings (STYLE_GUIDE, prohibited forms).
14. **An earlier volume is never the evidence for an outside fact.** References to Books 1 to 15 support conclusions of the series (by chapter number from the verified map) and never a later volume.
15. **Corrections.** Where an ledger row has been corrected or a source was found wrong, the chapter uses the corrected text and the addendum records the date.

## 3. The future, conclusions and law

16. **Labelled future.** Every statement about the future carries one of *observable* (happening now and documented), *expected* (supported by a stated trend or a decided instrument) or *speculation* (plausible, unsupported by present evidence), with its basis (evidence row or instrument) named. Forecasts are attributed to the body that makes them.
17. **The book's own conclusions are confined** to sections headed as conclusions (a "What this means" section, the Summary, Chapter 31). Elsewhere the chapter reports; it does not assert the book's position as if a source had said it. The author's own projections are confined to Chapter 31 and labelled as the author's judgement.
18. **Legal statements** are attributed to the instrument and article (verified with `bookengine run fetch_eu_law get <instrument> --article N`; Swedish statutes with `fetch_eu_law sfs get`), framed as organisational and architectural implications, are not legal advice, and use the AI Act's own terms (provider, deployer, high-risk AI system, general-purpose AI model, systemic risk).
19. **Defensive and constructive.** No exploit code, payloads, jailbreak strings, hazardous protocols or instructions that give uplift. Adversary behaviour is at technique level. Allegations are marked as allegations; no individual, supplier or government is made a villain.

## 4. The red thread

20. **Stated in the introduction.** Chapter 1 states the question, the thesis (T0 to T5) and what would show each part wrong, and names the red-thread concepts (L1 to L5, W1 to W5, the binding constraint, the token ledger, E1 to E5, the usage modes, the three labels for the future).
21. **Advanced in every chapter.** The opening of each chapter names, by exact names, the red-thread concepts it concerns and says which of T0 to T5 it tests. Each Summary says what the chapter established for that claim: supported, weakened or open, and why.
22. **Concluded in the final part.** Chapter 26 judges each of T0 to T5 against the evidence, checks the disconfirming observations stated in Chapter 1 one by one, and introduces no new evidence.
23. **Consistent terms.** Defined terms are used exactly as defined (the layers, the workload classes, the token ledger and each of its terms, the evidence grades, the modes); "peak", "sustained", "specification" and "result" are not interchanged; a term is not used in two senses. Series titles are written exactly. The AI Act's vocabulary is not changed.
24. **No anthropomorphism.** A system ranks, flags, drafts, schedules, recommends or executes; it does not want, judge, understand or decide, except "decides" for a system to which a decision was formally delegated.
25. **Hardware facts are graded.** Each quantitative product claim carries an evidence grade E1 to E5 in the ledger and, where it matters to a conclusion, in the text; peak figures are described as specifications; announced products are not described as available; comparisons are like with like or say they are not; energy and cost figures state their boundary; every figure has an as-of date.
26. **Arithmetic is reproducible.** Every derived number (arithmetic intensity, KV-cache size, power, heat, cost per token) is shown with its inputs and units in the text or the artefact, and the it-architect has recomputed it.

## 5. Form, language and artefacts

27. **Structure** per `docs/CHAPTER_AUTHORING_GUIDE.md` and WRITING_PLAN section 1: H1 with anchor, opening paragraph, research-question box, diagram with figure caption, `### Across the usage modes`, `### Nordvik Region and Hansa Mutual` before the Summary, Summary of three to five paragraphs, `## Sources`; a practical guide or worked example where the chapter prescribes; an artefact that parses; a Europe-first consideration; Nordvik and Hansa facts consistent with the canonical profile and marked illustrative.
28. **Length** within the ranges of WRITING_PLAN section 1, prose only.
29. **Language.** Oxford British English; headings in sentence case; no em-dashes in prose; serial comma; ISO or long-form dates; active voice; no marketing language, no rhetorical questions as transitions, no filler openers.
30. **Diagrams** pass readability limits (at most 12 boxes, 7 words and 45 characters a label, GEON classes in the book's graphite and copper) and say something the text does not already say. Charts follow the dataviz rules (accessible palette, direct labels, source line).

## 6. What the critic reports

The critic returns a numbered list. Each objection has: the rubric item number, the location, what is wrong, and what would resolve it.

**Substantive** (blocks closing the chapter): any failure of items 1 to 3, 8, 12, 13, 14, 16, 17, 18, 19, 20 to 26; a claim without evidence or contradicted by its source; an evidence grade stated higher than the ledger row; a missing counter-position or limit that a hostile expert would raise first (a vendor's rival, a data-centre operator, a grid engineer); an argument step that does not follow; a new claim in a summary; a term used in two senses; repetition of another chapter's home concept; a figure or date that cannot be traced. Items 4 to 7, 10, 11, 15 are substantive when they affect a conclusion, cosmetic otherwise.

**Cosmetic** (does not block): wording, spelling, punctuation, heading case, table layout, caption text, diagram label length, small stylistic preferences that do not change a claim.

**Stop rule.** A chapter closes when (a) the critic's list has no substantive objection, (b) the fact-check has no mismatch, (c) the editor's pass is applied, (d) at least three full rounds of critic, fact-check, editor and revision have been completed, and (e) the checks below pass for the chapter's own files. At most six rounds; what remains goes to `research/open_issues_NN.md`.

## 7. Checks to run

| Check | Command | When |
|---|---|---|
| Standard suite | `bookengine test -q` | every round (expect failures from the parallel state of the branch; fix those in your own files) |
| References | `bookengine run audit_references` | every round, in the throwaway worktree with your bibliography fragment appended |
| Citation labels | `bookengine run format_citations --check` (fix with `--fix`) | after citing |
| Numbering | `bookengine run check_doc_numbering` | once the table of contents is applied |
| Diagrams | `bookengine run check_mermaid_diagrams --write-missing`, then without the flag; `bookengine run validate_diagram_readability` | after any diagram change |
| EU law | `bookengine run fetch_eu_law get <instrument> --article N`; `fetch_eu_law check` | every legal statement |
| Artefacts | parse every YAML and JSON block | every round |
| Bibliography integrity (integrators) | `bookengine run renumber_sources --check`, `--apply`, then `format_citations --fix` and `update_reference_backlinks` | before merging to `main` |
| Series references (integrators) | `bookengine test` including `test_series_references.py` | final pass |
| Whole book (integrators) | `bookengine check`, `bookengine build --all-formats`, `mkdocs build` | release |

## 8. Examination questions the final integrators ask of the whole book

1. State the thesis in two sentences. Which chapters test which part of it?
2. Take any figure in Chapter 15: what is its boundary, its precision, its model and context, its evidence grade, its source and its as-of date?
3. Which chapter would a hardware vendor's competitor dispute first, and does it rest on E1 or E2 evidence?
4. Which claim rests on a single vendor source, and is that stated where the claim is made?
5. Which statement would be most embarrassing if its ledger row were wrong, and has it been re-opened?
6. Where does heat reuse change the picture and where does it not, and is the line drawn with evidence?
7. What would a sceptical reader outside Europe say the European framing adds, and does the book answer it?
8. What is not covered, and is that said?
