# Contributing

Thank you for helping to improve the book. The manuscript is conceived and directed by Gunnar Nordqvist; the text is written by AI agents under his direction, and every change reaches `main` through a pull request that he reviews.

## Setup

```bash
git clone <this repository> && cd <this repository>
python3 -m pip install -r requirements.txt    # installs bookengine at the pinned commit
npm ci                                        # Mermaid CLI
make verify-env                               # toolchain against BOOK_REQUIREMENTS.md
```

Pandoc, XeLaTeX (TeXLive) and a Chrome or Chromium (`PUPPETEER_EXECUTABLE_PATH`) are needed for a full build. `bookengine --help` lists every command.

## Workflow

1. Create a branch: `docs/<topic>`, `fix/<topic>` or `chore/<topic>`. Never commit to `main`.
2. Edit the manuscript in `docs/NN_*.md`. Start a new chapter from `templates/chapter_template.md`, and follow `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/STYLE_GUIDE.md` and `docs/AUTHOR_PERSONA.md`.
3. Edit diagram sources (`docs/images/*.mmd`) and render them: `bookengine run check_mermaid_diagrams --write-missing`. Commit the `.mmd` and the `.png` together. Follow `docs/DIAGRAM_STYLE_GUIDE.md`.
4. A new chapter changes the table of contents: edit `scripts/toc_definition.py`, run `python3 scripts/toc_definition.py --write`, then update `docs/book_structure.md` and `docs/BOOK_BLUEPRINT.md`. Chapter numbers are fixed across the series, because the later volumes refer back to them.
5. Cite only sources in the bibliography; add a new entry there first, run `bookengine run format_citations --fix`, and before merging to `main` run `bookengine run renumber_sources --apply` so that the bibliography is numbered 1..N without gaps and holds no uncited source.
6. Run the checks and open a pull request.

```bash
bookengine test -q
bookengine run audit_references
bookengine run check_doc_numbering
bookengine run check_mermaid_diagrams
bookengine build --all-formats      # when the manuscript changed
```

## Engine changes

The scripts, tests, generators, build, templates and reusable workflows belong to the engine (Geonitab/book-engine). Change them there, run `bookengine test` against a book, and move the pin in `requirements.txt` and in `.github/workflows/` to the new commit. A file of the same name in a book's `scripts/`, `tests/` or `templates/` replaces the engine's, which a book should do only for what is truly its own.

## Language

Oxford-standard British English, active voice, no marketing language and no anthropomorphism of models. See `docs/STYLE_GUIDE.md`.
