# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

This repository is a **book publishing platform** for *AI Hardware: Architectures, infrastructure and the economics of tokens*, Book 17 of **The Transformed Architecture**, the series by Gunnar Nordqvist (GEON IT AB). Conceived, directed and published by Gunnar Nordqvist; the text is written by AI agents under his direction. The project automates the generation of PDF, EPUB and DOCX editions, a presentation, whitepapers and a documentation website. The deliverable is the manuscript and its generated formats; there is no application front end. The book builds on the earlier volumes of the series (Books 1 to 16) and may cite only them.

**The series.** The registry of the series, with the repository and address of every book, is `data/series.json` in Geonitab/Books (https://books.geon.se). Each book stands on its own, with its own numbering, bibliography, website and releases. The series builds strictly in publication order: a book refers only to the books before it, never to a later volume (the engine's `test_series_references.py` enforces it). The published address of this book is https://aihardware.geon.se (repository `Geonitab/ai-hardware`).

**The engine.** The scripts, tests, build, Pandoc configuration, LaTeX templates, MkDocs hook, Dockerfile and reusable CI workflows are not in this repository. They live in the shared engine, the `geon-book-engine` package (Geonitab/book-engine, Apache-2.0, provided by GEON IT AB), which every book installs (`requirements.txt` pins the commit) and runs as `bookengine`. This repository holds only what is the book's own: the manuscript in `docs/`, `book.yaml`, `scripts/toc_definition.py`, the cover and any other template of its own in `templates/`, `mkdocs.yml`, `BOOK_REQUIREMENTS.md` and thin CI callers. A change to the engine is made in Geonitab/book-engine, never here. A file of the same name in the book's `scripts/`, `tests/` or `templates/` replaces the engine's. `bookengine --help` lists the commands, `bookengine info` what the book replaces.

## Essential commands

```bash
bookengine build --all-formats                          # PDF, EPUB, DOCX into releases/book/
make verify-env                                         # toolchain against the locked versions
npm ci                                                  # Mermaid CLI
bookengine run check_mermaid_diagrams --write-missing   # render missing or outdated PNGs
bookengine run check_mermaid_diagrams                   # validate that PNGs match sources
bookengine release --zip                                # book, presentation, whitepapers, archive
mkdocs serve | mkdocs build                             # the website
bookengine test -v                                      # the validation suite
bookengine run audit_references
bookengine run verify_sources
bookengine run check_doc_numbering
bookengine check                                        # the standard structural checks and the book's `checks:`
```

## Architecture overview

**Canonical sources of truth:**
- `scripts/toc_definition.py` holds the table of contents; `python3 scripts/toc_definition.py --write` regenerates the chapter lists in the three files below.
- `docs/book_index.json` defines chapter ordering and metadata.
- `mkdocs.yml` carries the same ordering (the `nav`) and is what the engine's `navigation.py` reads for the build. The two must agree (`test_book_index.py`).
- `BOOK_REQUIREMENTS.md` front matter lists every canonical chapter and the structural rules the tests enforce.
- `docs/BOOK_BLUEPRINT.md` records the editorial brief for each chapter.
- The bibliography file named by `references_file` in `book.yaml` is the only bibliography. Chapters may cite only sources listed there.
- `docs/EXAMPLE_ORGANISATIONS.md` holds the canonical profiles of the two fictional organisations, Nordvik Region and Hansa Mutual; worked examples must agree with it.

**Build pipeline.** (1) `navigation.py` resolves the chapter list from `mkdocs.yml`. (2) `bookengine build` renders Mermaid diagrams, then runs Pandoc (XeLaTeX with the Eisvogel template) for PDF and Pandoc for EPUB and DOCX; `docs/pandoc.yaml` is generated from `book.yaml` and git-ignored. (3) `bookengine presentation` and `bookengine whitepapers` produce the supplementary formats. (4) `mkdocs build` produces the website. `build-release.yml` publishes a release whose assets are the contract with everything derived from the book (see the engine's README).

## Development guidelines

### Editorial standards
- **Language:** Oxford-standard British English ("organisation", "optimisation", "colour", "centre", "programme").
- **Terminology:** write the titles of the series exactly as the series registry spells them, **AI Architecture** for the discipline of the series' AI volumes and **Architecture as Code** for the companion discipline. Use the AI Act's own terms (provider, deployer, high-risk AI system, general-purpose AI model, systemic risk). Degrees of delegation are the series' autonomy levels, Level 0 Advisory to Level 4 Autonomous; usage modes are named Mode 0 Ambient AI to Mode 5 Autonomous production agents. Never anthropomorphise models: an AI system ranks, flags, drafts, recommends or executes a playbook; it does not want or judge. "Decides" is used only for a system to which a decision was formally delegated, and the record then says who delegated it.
- **Citations:** inline citations read (ID, author or organisation, year) and are written `([N, Author, Year](NN_references.md#source-N))`, only for entries that exist in the bibliography. Run `bookengine run format_citations --fix` after citing. Before anything is merged to `main` the bibliography must be numbered 1..N without gaps, each source must appear once, and sources that no chapter cites are removed: `bookengine run renumber_sources --apply`, then `format_citations --fix` and `update_reference_backlinks`. CI runs `renumber_sources --check` on pull requests to `main`. Every narrative chapter ends with `## Sources`. Never invent a source; add new entries to the bibliography first.
- **Cross-references:** refer to this book's chapters as "Chapter N". Refer to earlier volumes in plain text, without a link, as "*Architecture as Code* (Chapter N)", "*AI Governance*, Chapter N" and so on, and cite their bibliography entries (Nordqvist, 2025; Nordqvist, 2026). Summarise enough of an earlier-volume topic that the reader is not left with a gap. Every new claim either cites an external source or is the book's own conclusion, drawn in a conclusions section or summary; a reference to an earlier volume never stands in for an external source for a factual claim.
- **Legal content:** attribute statements to the instrument and article; frame them as organisational and architectural implications, not legal advice. `eur-lex.europa.eu` serves a JavaScript loader to automated clients, so verify EU law against the Publications Office's Cellar service: `bookengine run fetch_eu_law get <instrument> --article N` (`list` shows the instruments; the AI Act is read in its consolidated version), `fetch_eu_law check` confirms that every cited article exists, and `fetch_eu_law sfs get <statute> --section N` reads Swedish statutes from the Riksdag's database. Comparing the sentence with the text is the writer's and reviewer's job.
- **Observable, expected, speculation:** every statement about the future carries one of the three labels (*AI Governance*, Chapter 22). The author's own projections are kept to the concluding chapters and labelled as such.
- See `docs/STYLE_GUIDE.md`, `docs/AUTHOR_PERSONA.md` and `docs/CHAPTER_AUTHORING_GUIDE.md`.

### Branching and pull requests
- Never commit directly to `main` (the first commit of a repository made from the template excepted). Create a branch (`docs/<topic>`, `fix/<topic>`, `chore/<topic>`), push it with `git push -u origin <branch>` and open a pull request against `main`.
- Run the checks in "Essential commands" before opening the pull request, and let the CI workflows (content validation, diagram verification, numbering, MkDocs build) pass before merging.

### Making changes
1. **Manuscript edits:** edit `docs/NN_*.md`, then run `bookengine test -q` and `bookengine run audit_references`.
2. **Diagram changes:** edit the `.mmd`, run `bookengine run check_mermaid_diagrams --write-missing`, and commit both `.mmd` and `.png`.
3. **New chapters:** edit `scripts/toc_definition.py` and run it with `--write`, then update `docs/book_structure.md` and `docs/BOOK_BLUEPRINT.md`. Chapter numbers are fixed across the series once the book is published.
4. **Automation changes:** these belong to the engine. Change Geonitab/book-engine, run `bookengine test` there against this book, and move the pin in `requirements.txt` and in `.github/workflows/` to the same commit.

### Timing notes
- Never cancel long-running dependency installs (TeXLive takes 8+ minutes).
- Content tests: seconds. A complete build with diagrams: about a minute. The full CI pipeline: 15+ minutes.

## Technology stack
Python 3.12.3, Pandoc 3.1.9, XeLaTeX (TeXLive), Mermaid CLI, Node.js 20.11.1, MkDocs, pytest, GitHub Actions. Version locks: `BOOK_REQUIREMENTS.md`, `requirements.txt`, `package.json`, `package-lock.json`; verify with `make verify-env`.

## CI/CD workflows
Thin callers of the engine's reusable workflows, all pinned to the same engine commit: `unified-build-release.yml` (build and release), `build-mkdocs.yml` (website), `verify-mermaid-diagrams.yml`, `verify-diagram-readability.yml`, `content-validation.yml`, `validate-doc-numbering.yml`, `secret-scan.yml`, plus the `claude*.yml` workflows for `@claude` mentions and issue planning.

## Troubleshooting
- **Mermaid CLI Chrome error:** set `PUPPETEER_EXECUTABLE_PATH` to a Chrome or Chromium, or give a Puppeteer config file via `PUPPETEER_CONFIG_FILE` with `--no-sandbox`.
- **Pandoc template missing:** `bookengine build` installs the Eisvogel template automatically.
- **Environment mismatch:** `make verify-env`, then `python3 -m pip install -r requirements.txt` and `npm ci`.
