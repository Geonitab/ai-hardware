# Editorial Style Guide {#style-guide}

## Purpose
This guide defines the editorial standards for all reader-facing content in the repository of the book. It ensures that every manuscript chapter, supporting document, and diagram text is written in consistent British English while respecting technical terminology and brand language.

## Language Standard
- Use Oxford-standard British English spelling and grammar across all Markdown, HTML, and diagram annotations.
- Retain original spelling for proper nouns, trademarks, API fields, CLI commands, configuration keys, and code identifiers.
- Prefer inclusive, internationally recognisable phrasing and avoid colloquialisms.

## Preferred Spellings
The following table lists common conversions that must be applied during reviews:

| American English | British English |
| ---------------- | --------------- |
| organize, organized, organizing | organise, organised, organising |
| organization, organizations, organizational | organisation, organisations, organisational |
| optimize, optimized, optimizing | optimise, optimised, optimising |
| optimization, optimizations, optimizer | optimisation, optimisations, optimiser |
| color, colors, color-coded | colour, colours, colour-coded |
| center, centered, centers | centre, centred, centres |
| behavior, behavioral | behaviour, behavioural |
| digitization, digitalization | digitisation, digitalisation |
| containerization | containerisation |
| analyze, analyzing | analyse, analysing |
| labeling, labeled | labelling, labelled |
| modeling, modeled | modelling, modelled |
| modernization, standardization | modernisation, standardisation |

> **Note:** When a spelling appears inside code samples, configuration files, or API responses, keep the source spelling. Update accompanying prose and comments to British English instead.

## Grammar and Punctuation
- Apply the serial (Oxford) comma in lists for clarity.
- Use single quotation marks (`‘ ’`) for quotations within quotations; otherwise prefer double quotation marks.
- Write dates in ISO format (`2025-10-15`) or in long-form style (`15 October 2025`).
- Hyphenate compound adjectives where it improves readability (e.g., “code-first mindset”).

## Terminology and Tone
- Refer to this book by its title, in italics, and to the earlier volumes as *Architecture as Code*, *AI Governance*, *AI Platform and Security*, *AI Red Team*, *AI Threat*, *The Transformed Security Architect*, *AI Boss*, *AI Blue*, *AI Purple*, *AI Operations*, *AI Leader*, *AI Developer*, *Vibe to Dev*, *AI Environment* and *AI Export Control*, as far as the series order allows. **AI Architecture** remains the name of the discipline of the series' AI volumes.
- Use the series' usage modes by their exact names, from **Mode 0 Ambient AI** to **Mode 5 Autonomous production agents**, and the autonomy levels from **Level 0 Advisory** to **Level 4 Autonomous** as **degrees of delegation**.
- Describe adversary behaviour by technique (for example MITRE ATT&CK or ATLAS) at the level needed to design detections, controls and tests. Never include working exploit code, malware, payloads, jailbreak or prompt-injection strings, phishing kits or step-by-step intrusion instructions. Write "AI" rather than "A.I." or "artificial intelligence" after first use.
- Refer to the companion discipline and book as **Architecture as Code**, keeping “as” in lower case and capitalising “Architecture” and “Code”. Avoid “Architecture As Code” or “architecture as code”.
- Use the European Union's own terminology for regulatory roles and concepts: **provider**, **deployer**, **high-risk AI system**, **general-purpose AI model**, **systemic risk**, **conformity assessment**, **notified body**, **market surveillance authority**. Write the regulation as **the AI Act** after first introducing it as Regulation (EU) 2024/1689.
- Refer to Directive (EU) 2022/2555 as **NIS 2**, to Regulation (EU) 2022/2554 as **DORA**, to Regulation (EU) 2024/2847 as **the Cyber Resilience Act**, to the General Data Protection Regulation as **the GDPR** and to the Charter of Fundamental Rights of the European Union as **the Charter**, after first citing the legal instrument. Cite articles exactly as the instrument does (for example NIS 2 Article 23, DORA Articles 17 to 19, GDPR Article 33), each verified against the live text at eur-lex.europa.eu.
- Write model and technique names consistently: **large language model (LLM)**, **foundation model**, **retrieval-augmented generation (RAG)**, **agent**, **orchestrator**, **tool use**, **Model Context Protocol (MCP)**.
- Do not anthropomorphise systems. A system ranks, assigns, flags, scores, recommends or drafts; it does not want, judge, trust or decide in the human sense. Write “the scheduling system assigned the shift” rather than “the algorithm decided she was unreliable”. Write “decides” for a system only where a decision was formally delegated to it, and then name who delegated it and under which delegation profile.
- Legal statements describe organisational and architectural implications; they are not legal advice. Attribute them to the specific instrument and article where possible, and name the member state whose national law an example uses.
- Refer to audiences collectively as “practitioners”, “security leaders”, “employee representatives”, “teams” or “organisations” rather than region-specific labels unless the chapter explicitly targets a geography.
- Use “programme” for initiatives and “programme owners” in keeping with British usage.
- Maintain formal, instructional tone that suits professional and academic readers.

## Diagram and Asset Text
- When editing Mermaid, Structurizr, or image annotations, ensure on-screen captions, callouts, and labels follow British English.
- Regenerate images or diagrams after updating embedded text to keep rendered assets in sync.

### Gantt Chart Best Practices
When creating or updating Gantt chart diagrams:
1. **Theme Configuration**: Always include the GEON theme init block at the top of `.mmd` files:
   ```mermaid
   %%{init: {'theme':'base', 'themeVariables': {...}}}%%
   ```
2. **Colour Palette**: Use approved GEON colours for consistency:
   - Done tasks: `#1E3A8A` (GEON Blue Dark) with white text `#F8FAFC`
   - Active tasks: `#2563EB` (GEON Blue) with white text `#F8FAFC`
   - Future tasks: `#60A5FA` (GEON Blue Light) with dark text `#0F172A`
   - Backgrounds: `#E0F2FE` (Ice Blue) and `#F8FAFF` (Ice Blue Light)
3. **Accessibility**: Ensure all text has sufficient contrast (WCAG AA minimum 4.5:1 for normal text)
4. **Typography**: Use Inter font family matching the book's design system
5. **British English**: Task labels must use British spelling (e.g., "Optimisation" not "Optimization")
6. **Regeneration**: Run `npx mmdc -i <file>.mmd -o <file>.png -b transparent` after any changes

## Citation and Reference Style

All chapters must follow a single consistent citation standard throughout the manuscript.

### Inline citations

Every inline citation gives the source number, the author or organisation, and the year, and links to the bibliography entry:

```markdown
The AI Act assigns obligations by role ([1, European Union, 2024](34_references.md#source-1)).
```

This renders as "(1, European Union, 2024)". The rules for the author label are:

- One author: the surname, for example `Westrum`.
- Two authors: both surnames joined by an ampersand, for example `Skelton & Pais`.
- Three or more authors: the first surname followed by `et al.`, for example `Raji et al.`.
- Organisations: a short, recognisable name, for example `European Union` for EU legislation, `NIST`, `ENISA`, `ISO/IEC`, `OWASP`, `NCSC`.
- Year: the publication year; `n.d.` for undated web pages and living documentation.

Do not write labels by hand. Add the entry to `34_references.md`, cite it with any label, and run `bookengine run format_citations --fix`, which derives the label and year from the bibliography entry. `bookengine run format_citations --check` and the test suite fail when a label does not match the bibliography.

Where an author is named in the sentence, do not repeat the year in prose; let the citation carry it:

```markdown
The Cyber AI Profile ([17, NIST, 2025](34_references.md#source-17)) distinguishes three focus areas for AI in cybersecurity.
```

Do **not** use bare attributions such as `Red Hat (2023)` without an accompanying citation, and do not wrap a citation in a second pair of parentheses.

### End-of-chapter sources sections

Each chapter closes with a `## Sources` section listing the works it cites as an ordered list. Each entry gives the authors and year in **bold**, the title in *italics*, the publisher or URL, and ends with the inline citation for that source:

```markdown
## Sources

1. **National Institute of Standards and Technology.** *Cybersecurity Framework Profile for Artificial Intelligence (Cyber AI Profile).* NIST. ([17, NIST, n.d.](34_references.md#source-17))
2. **MITRE Corporation.** *MITRE ATT&CK.* ([8, MITRE, n.d.](34_references.md#source-8))
```

### One series, no duplicates

On `main`, sources are numbered 1, 2, 3 … without gaps, in the order they appear in `34_references.md`, each source appears exactly once, however many times it is cited, and the bibliography contains only works the book cites. Work in progress may use a reserved number range to avoid collisions between parallel drafts; before merging to `main`, run `bookengine run renumber_sources --apply`, which removes uncited sources, merges duplicates (same URL, or same title and year) and renumbers every citation, anchor and Sources list, then `bookengine run format_citations --fix` and `bookengine run update_reference_backlinks`.

### Bibliography anchor format

When adding or editing entries in `34_references.md`, use pandoc-native span syntax for numbered source anchors:

```markdown
[**Source [N]:**]{#source-N}
```

This format (using the `bracketed_spans` extension) works consistently across all output formats: MkDocs, PDF, EPUB, and DOCX.

**Do not** use HTML `<a id="source-N"></a>` anchors: they are not reliably processed by all pandoc output backends.

When adding a new source:
3. Assign the next available source number N.
4. Add `[**Source [N]:**]{#source-N} Author (Year). *Title.* Publisher.` to the appropriate category in `34_references.md`. Put the year in parentheses after the authors so that the citation label can be derived; omit it for undated pages.
5. Cite the source in the chapter and run `bookengine run format_citations --fix`.
6. Add the entry to the chapter's `## Sources` section and run `bookengine run update_reference_backlinks`.

### Prohibited citation forms

- Category descriptions such as "Industry reports on AI adoption trends" are **not** acceptable citations; replace with the actual document or remove.
- Placeholder text such as "Best practice documentation from leading organisations" must not appear in published content.
- Unresolved template strings such as `YYYYMM` in evidence file paths must be replaced with concrete values or explained in prose.

### The references chapter

`docs/34_references.md` (the file named by `references_file` in `book.yaml`) is the canonical bibliography. Every source cited inline must have a corresponding entry there. Source anchor IDs must follow the pattern `source-N` (e.g., `#source-4`).

## Review Checklist
Before submitting or approving a pull request:
1. Re-read modified content for British spelling and consistent terminology using this guide as the reference.
2. Confirm that any intentional American spellings are limited to code elements or quoted material.
3. Update diagrams and captions after changing text embedded in source files.
4. Run `bookengine test -q` and `bookengine build --all-formats` when manuscript content changes to verify outputs.

## Further Reading
- `README.md` – project overview, contribution workflow, and automation commands.
- `AUTHOR_PERSONA.md` – authorial voice, technical register, and IT architect vocabulary.
- `DIAGRAM_STYLE_GUIDE.md` – colour palette, typography, and diagram presentation standards.
- `BOOK_BLUEPRINT.md` – premise, audience, and chapter briefs for the book.
