# AI Hardware Book: Development Instructions

**Follow these instructions first and search further only if they are incomplete or wrong.**

## Project overview

This repository has a single goal: automated generation and publishing of *AI Hardware: Architectures, infrastructure and the economics of tokens*, Book 17 of The Transformed Architecture, as PDF, EPUB and DOCX, a presentation, whitepapers and a website, built with the shared engine `geon-book-engine`. It builds on Books 1 to 15 (*Architecture as Code*, *AI Governance*, *AI Platform and Security*, *AI Red Team*, *AI Threat*, *The Transformed Security Architect*, *AI Boss*, *AI Blue*, *AI Purple*, *AI Operations*, *AI Leader*, *AI Developer*, *Vibe to Dev*, *AI Environment* and *AI Export Control*) and refers to no later volume.

## Setup

```bash
python3 -m pip install -r requirements.txt            # the engine, at the pinned commit
npm ci                                                # Mermaid CLI
sudo apt-get install -y pandoc texlive-xetex texlive-fonts-recommended texlive-plain-generic librsvg2-bin   # 8+ minutes, never cancel
make verify-env
```

## Build and test

```bash
bookengine build --all-formats      # about a minute
bookengine test -q                  # seconds
bookengine run check_mermaid_diagrams --write-missing
bookengine run audit_references
```

## After any manuscript change

1. `bookengine test -q` must pass.
2. `bookengine run audit_references` must report no broken citations.
3. If a `.mmd` changed, regenerate and commit its PNG.
4. Never commit to `main`; work on a branch and open a pull request.

## Editorial rules for agents

Follow `CLAUDE.md`, `docs/STYLE_GUIDE.md`, `docs/AUTHOR_PERSONA.md` and `docs/CHAPTER_AUTHORING_GUIDE.md`. Never invent a source; add it to the bibliography first. Never refer to a later volume of the series. A change to the engine is made in Geonitab/book-engine.
