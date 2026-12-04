# Documentation Workflow Guide {#documentation-workflow}

## Purpose

This workflow keeps the manuscript of *AI Hardware*, its diagrams, its evidence and its records in step. The chapters and the back matter are listed in `scripts/toc_definition.py`. Every factual sentence is tied to a source in `docs/34_references.md`, and every source to a row of evidence, so that a reader or reviewer can replay the check.

## Where things live

| Location | What it holds |
|---|---|
| `docs/NN_*.md` | The chapters (01 to 26) and back matter (27 to 30); `docs/appendix_templates_and_tools.md` (Appendix B) |
| `scripts/toc_definition.py` | The one definition of the table of contents; `python3 scripts/toc_definition.py --write` regenerates `docs/book_index.json`, the `nav` of `mkdocs.yml` and the chapter list of `BOOK_REQUIREMENTS.md` |
| `docs/BOOK_BLUEPRINT.md`, `docs/book_structure.md` | The brief and status of each chapter, and the structure of the parts |
| `research/evidence_*.md` | The evidence register, one row per claim, with addenda for corrections |
| `research/work/` | Working files: `claims_NN.md` (claims ledger of chapter NN), `facts_NN.md` (new facts about the example organisations), `open_issues_NN.md`, `proposals_*.md`, `glossary_*.md`, `bibliography_*.md`, `integration_notes.md` |
| `process/` | `decisions.md`, `corrections.md`, `workflows/` (the orchestration scripts that ran the work) and `README.md` |
| `research/WRITING_PLAN.md`, `research/QUALITY_RUBRIC.md` | The plan, the standard for a chapter and the review rubric |

## Branching and pull requests

1. **Create a branch** for every change and never commit directly to `main`: `docs/<topic>` for manuscript changes, `fix/<topic>` for corrections, `chore/<topic>` for tooling and housekeeping. Push it with `git push -u origin <branch>`.
2. **Edit text, diagrams and records together.** A change to a Mermaid `.mmd` source is committed with its rendered `.png`; a new fact about Nordvik Region or Hansa Mutual goes into `docs/EXAMPLE_ORGANISATIONS.md` in the same change.
3. **Run the checks** listed below before opening the pull request.
4. **Open a pull request against `main`** with a concise summary, the checks run and links to any issue.
5. **Review.** At least one reviewer validates technical accuracy, the status of every source against what the text claims, British English and consistency with the terminology of the series.

## How the book was reviewed and integrated

The work went through the following steps, kept as records in `research/` and `process/`:

1. **Evidence first.** Researchers filled the evidence register for twenty keys (domains and subjects); verifiers then checked each row against its source and recorded the result beside it.
2. **Chapter drafting by round.** A writer drafted each chapter against its brief in at least three rounds, keeping a claims ledger and listing new facts about the two example organisations in `research/work/facts_NN.md`.
3. **Review of finished chapters.** A planning editor and independent critics read chapters against `research/QUALITY_RUBRIC.md`; findings are in `research/REVIEW_FINISHED_CHAPTERS.md` and the per-chapter `open_issues` files.
4. **Integration.** Integrators merged the bibliography fragments into one numbered list, normalised citations, renamed the back matter, regenerated the table of contents and reconciled the shared files (`research/work/integration_notes.md`). Errors found afterwards are logged in `process/corrections.md`.

## Automation and checks

- `bookengine test -q` runs the content validation suite; `bookengine check` runs the standard structural checks.
- `bookengine run audit_references` and `bookengine run verify_sources` check that citations resolve and sources are reachable; `bookengine run format_citations --fix` normalises citations; `bookengine run renumber_sources --check` confirms the bibliography is numbered 1 to N without gaps (`--apply` fixes it), followed by `bookengine run update_reference_backlinks`.
- `bookengine run check_doc_numbering` checks chapter numbering; `bookengine run check_mermaid_diagrams` validates that every PNG matches its source (`--write-missing` renders missing or outdated ones).
- `bookengine run fetch_eu_law check` confirms that every cited article of EU law exists.
- `bookengine build --all-formats` builds PDF, EPUB and DOCX into `releases/book/`; `bookengine release --zip` adds the presentation, whitepapers and archive; `mkdocs build` (or `bookengine site`) builds the website at https://aihardware.geon.se.
- `make verify-env` checks the toolchain against the locked versions.
- Continuous integration runs the same checks through the engine's reusable workflows. Changes to the scripts, tests or workflows are made in the engine repository (Geonitab/book-engine), not here.

## Merging and maintenance

- Merge only after all automated checks pass and a reviewer approves.
- Before a merge to `main`, run `bookengine run renumber_sources --apply`, then `format_citations --fix` and `update_reference_backlinks`, so that unused sources are removed.
- Keep this file in step with the process; update it when the process changes.

## Incident response

When a checker or reviewer finds an error in the published book:

1. **Reproduce the issue** locally with the commands above.
2. **Patch** the affected chapter, diagram or record in a `fix/<topic>` branch; add a correction beside the evidence row rather than deleting it.
3. **Extend the tests or checks** if the gap was not caught automatically.
4. **Log the error** in `process/corrections.md`: what was wrong, how it was found and what was changed.
