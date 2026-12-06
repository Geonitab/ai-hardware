# Brief for writer sessions (*AI Hardware*, Book 17)

You are one of up to twenty sessions writing a book in parallel. Read, in this order and in full: `CLAUDE.md`, `research/WRITING_PLAN.md` (sections 0 to 5 are binding; section 2.1 holds your chapter briefs), `research/QUALITY_RUBRIC.md`, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/STYLE_GUIDE.md`, `docs/AUTHOR_PERSONA.md`, `docs/DIAGRAM_STYLE_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, and `.claude/agents/*.md` (your sub-agent roles). A finished chapter of an earlier book, for tone and depth, is at https://github.com/Geonitab/Aisolver (read `docs/21_compute_energy_and_cost.md` if you can reach it; if not, work from the rules).

## What you do

1. Set up per section 3 of the plan. Create your branch `chapters/NN-<slug>` from `claude/affectionate-cannon-2lx2zq` (for two chapters use the lower number and the first slug). Push it often; push only that branch.
2. For each owned chapter, run the rounds of section 3 with sub-agents (`researcher`, `writer`, `critic`, `editor`, `graphic-designer`, `it-architect`; at most twenty at a time, in parallel where independent). The researchers must open primary sources on the web in this session and record every claim in `research/claims_NN.md`. The date today is 2026-12-04: products, prices and rules after the model's memory must be found by search, and anything that cannot be verified is removed or recorded in `research/open_issues_NN.md`.
3. Replace the stub `docs/NN_*.md` of each owned chapter with the finished chapter (keep the file name and the H1 anchor style), with its diagram `docs/images/diagram_NN_<topic>.mmd` and `.png`, and your fragments of section 4 of the plan. If you own a part introduction, write it last.
4. Meet the stop rule of the rubric (at least three full rounds). Prefer fewer, better-evidenced propositions to coverage. Lengths are ceilings.
5. Before the final push run the checks of section 3 (with your bibliography fragment merged in a working copy, restoring `docs/29_references.md` before committing). Commit with a message ending in the attribution lines you are given by your own system prompt.
6. Write `research/session_report_NN.md` (what was written, word counts, rounds, unverified items, glossary words, artefacts, anything the integrators or other chapters must know, any fact that conflicts with another chapter's brief). Push. Finish with a two-line summary.

## Constraints

- Edit only your own files. Never edit `docs/29_references.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `docs/BOOK_BLUEPRINT.md`, `scripts/toc_definition.py`, `mkdocs.yml`, `book.yaml` or another owner's chapter. If you need a fact in a shared file, say so in your report.
- Do not open a pull request, push to `main`, or push to the integration branch.
- Never invent a source, a figure, a quotation or an article number. Never cite from memory. Never refer to a later volume of the series (there is none after Book 16, *AI Solver*).
- British English, no em-dashes in prose, no marketing language, no anthropomorphism of models or chips.
- Keep private: do not put personal details of the user in any request to an outside service.
