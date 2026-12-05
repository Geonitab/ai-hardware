# About the author {#about-the-author .unnumbered}

## Who made this book {#who-made-this-book}

Conceived, directed and published by Gunnar Nordqvist. The text was written by AI agents under his briefs and was reviewed and approved by him. He is not the author of the book in the ordinary sense of having written its sentences; he is the person who conceived it, directs it and answers for it.

- **Gunnar Nordqvist's part:** the subject, the table of contents, the brief for every chapter, the author persona and the style rules; review of every change; approval of what is published; and responsibility for the positions the book takes.
- **The AI agents' part:** drafting the prose against those briefs, running the checks on citations, structure and style, and formatting the manuscript and its diagrams.

Elsewhere in the book, "the author" means Gunnar Nordqvist in that role: the person who sets the brief, judges the result and answers for it. It does not mean that he wrote the text.

## Gunnar Nordqvist

![Portrait of Gunnar Nordqvist](images/gunnar_nordqvist.jpg){ width=30% }

*Figure 30.1: Portrait of Gunnar Nordqvist. Source: supplied by the author; illustrative of the author's role, not of the subject of the book.*

**Gunnar Nordqvist** is a self-employed certified Chief Architect and IT Architect consultant in the Kvadrat network, a Swedish consultancy network of independent specialists ([10, Kvadrat, n.d.](29_references.md#source-10)). As an IT generalist with a deep interest in technology, Gunnar has worked across diverse roles throughout his career, including IT architect, technical project manager, and systems technician.

### Professional background

Gunnar's experience spans solution and enterprise architecture, IT infrastructure, and information security engagements for large enterprises and public authorities. His technical background encompasses network solutions, servers, virtualisation, cloud platforms, and IT security, and in recent years the architecture of data platforms and AI-enabled services in regulated settings.

**Core areas of expertise:**

- Solution and enterprise architecture
- Architecture as Code and Infrastructure as Code
- AI Architecture, model governance, and the European regulatory framework
- IT security, risk management, and compliance
- Cloud architecture, virtualisation, and digital sovereignty
- DevOps, CI/CD automation, and platform engineering

### From Architecture as Code to this book

*Architecture as Code* argued that architecture becomes trustworthy when it is codified, version-controlled, and continuously validated ([1, Nordqvist, 2025](29_references.md#source-1)). *AI Governance* applied that argument to the risk, governance, and assurance of AI ([2, Nordqvist, 2026](29_references.md#source-2)). This book continues that line at the point where the thing to be trusted is neither an architecture nor a model but an answer: the candidate solution that an AI system returns, in hours, to a problem that used to take a few people years. Its thesis is that the rate-limiting step has moved from finding candidates to knowing that they are right, understanding them and deciding to adopt them (Chapter 1). The answer it gives is the series' own: what makes a result trustworthy is the evidence kept beside it, held in records that others can replay and that a named person answers for. The earlier volumes supply the parts that it reuses and summarises where needed: the mandate, budget and stop path that run outside the system they stop (*AI Platform and Security* ([3, Nordqvist, 2026](29_references.md#source-3)) and *AI Governance* ([2, Nordqvist, 2026](29_references.md#source-2))), independent review of what AI proposes (*AI Purple* ([5, Nordqvist, 2026](29_references.md#source-5))), the consultation of employee representatives (*AI Boss* ([4, Nordqvist, 2026](29_references.md#source-4))) and the export-control and sovereignty questions raised by compute (*AI Export Control* ([8, Nordqvist, 2026](29_references.md#source-8))). Like every volume it refers only to those before it.

## About Kvadrat

Gunnar Nordqvist works as an independent consultant through Kvadrat, which describes itself as Sweden's largest network of self-employed people (egenföretagare) and has offices across Sweden ([10, Kvadrat, n.d.](29_references.md#source-10)).

## How this book was made {#how-this-book-was-made}

Most of the prose in this book was drafted by a team of specialist AI agents, each configured for a single role: a writer that drafts a chapter against its brief, a researcher that locates and checks sources, a verifier that compares claims with the evidence, an editor that applies the style guide, a critic that probes arguments for weaknesses and a graphic designer that produces the diagrams. The author's part is that of a conductor: setting the score, deciding who plays what, listening, and asking for a passage again.

The method, in short. The book has 31 chapters in eight parts. Its evidence is kept in twenty evidence keys, one for each domain or subject the chapters rest on, with one row per claim: the source, the check, the level on the verification ladder, the limitation and the steps for re-checking. Each chapter has a claims ledger that links every factual sentence to its source number and evidence row. Integrators then merged the chapters, the bibliography (827 numbered sources) and the shared files, and ran the repository's checks (`bookengine test`, `bookengine run audit_references`, `bookengine run renumber_sources --check`). Appendix C, [How This Book Was Made](appendix_how_this_book_was_made.md), describes the evidence, the levels, what the verifiers could not do and the corrections found afterwards; this page does not repeat it.

The division of labour does not divide the responsibility. Four things remain the author's:

- **The design of the book.** The choice of subject, the table of contents, the brief for every chapter, the author persona, the style guide and the rules the agents work under.
- **Review and approval.** Every change reaches the manuscript through a branch and a pull request that the author reads and then redirects, rejects or approves.
- **Judgement.** The positions the book takes, its recommendations and its projections are the author's.
- **Sources.** The author answers for the bibliography. Automated checks confirm that every citation points to an entry that exists; the author checks that the sources say what the text claims.

## The book's technical foundation

All volumes are produced with the same automated publishing pipeline: Markdown manuscript, Mermaid diagrams, Pandoc and XeLaTeX for PDF, EPUB, and DOCX, MkDocs for the website, and GitHub Actions for continuous validation. The pipeline lives in the shared engine `geon-book-engine`, which every book of the series installs.
