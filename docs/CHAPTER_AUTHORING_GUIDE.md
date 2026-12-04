# Chapter Authoring Guide {#chapter-authoring-guide}

This guide is the operational checklist for anyone drafting or revising a chapter of the book, whether a human contributor or an AI-assisted writer. Read `BOOK_BLUEPRINT.md` for the chapter brief, `EXAMPLE_ORGANISATIONS.md` for the profiles of the two fictional organisations, `AUTHOR_PERSONA.md` for voice and `STYLE_GUIDE.md` for language rules before writing.

## File layout

- Chapter file: `docs/NN_short_name.md`, where `NN` is the two-digit chapter number from `book_index.json`.
- Diagram source: `docs/images/diagram_NN_topic.mmd`. The rendered `docs/images/diagram_NN_topic.png` is produced by `bookengine run check_mermaid_diagrams --write-missing` and committed alongside the source.
- No YAML front matter. The first content line is the H1 title with a Pandoc anchor: `# Title {#anchor}`.

## Required structure

```markdown
# Chapter Title {#chapter-anchor}

Opening paragraph that states what the chapter covers, why it matters to the reader and which of the book's red-thread concepts it concerns, by their exact names.

![Alt text describing the diagram](images/diagram_NN_topic.png)

*Figure NN.1: One-sentence caption.*

## First major section

Prose. Use ### subsections where they improve clarity.

## Further sections ...

### Across the usage modes          (or ### Across the degrees of delegation)

### Nordvik Region and Hansa Mutual

## Summary

Three to five paragraphs that recap the chapter, name the red-thread concepts it concerns and point to the next chapter.

## Sources

1. **Author, A. (Year).** *Title.* Publisher. ([N, Author, Year](NN_references.md#source-N))
```

## Rules

1. **Language.** Oxford-standard British English. Headings in sentence case except for proper nouns and the series' fixed terms. Every heading starts with a capital letter. No em-dashes in prose; use a colon, a comma or a new sentence.
2. **Length.** Numbered narrative chapters 3,600 to 5,500 words of prose (excluding code blocks and tables) unless the brief says otherwise. Expand a short chapter with substance, not padding; split a chapter or a section that grows far beyond the range into a chapter of its own, and record the decision in the brief.
3. **Diagrams.** At least one Mermaid diagram per chapter. Use `graph`, `flowchart`, `sequenceDiagram`, `quadrantChart`, `mindmap` or `classDiagram`. Apply the GEON classes (`:::geon-primary`, `:::geon-accent`, `:::geon-highlight`, `:::geon-muted`, `:::geon-pattern`). No emojis, British English labels, at most 7 words and 45 characters per label and at most 12 boxes (`bookengine run validate_diagram_readability`). Show people as roles, never as faces. See `DIAGRAM_STYLE_GUIDE.md`.
4. **Code.** At least one fenced code block with a language identifier (`yaml`, `json`, `python`, `bash`, `rego`, `sql`). YAML and JSON must parse. Keep examples under 60 lines; longer versions belong in Appendix A.
5. **Citations.** Cite only sources that exist in the bibliography, in the form `([N, Author, Year](NN_references.md#source-N))`. Run `bookengine run format_citations --fix` to derive the label from the bibliography. Do not invent sources. Add entries to the bibliography first, with the next free number, and verify title, author, date and URL or ISBN. Verify every article number, recital and judgment against its live text before citing it, and list in your report every claim you could not verify.
6. **Sources section.** The final section is `## Sources`, a numbered list, one entry per cited source, with the source link at the end of each entry.
7. **Europe first.** Include at least one concrete European or public-sector consideration. Attribute legal statements to the instrument and article, and say which member state's law an example uses. Frame them as organisational and architectural implications, not legal advice. Use `bookengine run fetch_eu_law get <instrument> --article N`.
8. **Codify it.** Show at least one artefact that belongs in version control.
9. **Practical guides.** Where a chapter prescribes measures, include at least one `### Practical guide: <task>` with the purpose, the roles involved, numbered steps, a codified artefact where it helps, and a short definition of done. Prefer concrete defaults (time limits, thresholds, review intervals) and say when a default must be adapted to the contract, the works agreement or the organisation's risk appetite.
10. **Worked examples.** Where a chapter recommends an artefact, include at least one complete, realistic example at the point where the concept is explained, as a `### Worked example: <artefact>` subsection marked as illustrative. Use the shared fictional organisations Nordvik Region (a regional public authority in a Nordic EU member state) and Hansa Mutual (a multinational mutual insurance group headquartered in Germany), keeping every fact consistent with `docs/EXAMPLE_ORGANISATIONS.md`; a new fact goes into the profile in the same change. Use the identifier range the book reserves for itself (AI Decision Records, records of its own). Make sure every YAML and JSON block parses. Every narrative chapter ends, before its Summary, with a short `### Nordvik Region and Hansa Mutual` subsection.
11. **Red thread.** The red thread of this book is in `BOOK_BLUEPRINT.md` and `research/WRITING_PLAN.md` section 0.1: the five layers (**L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility**, **L5 Energy**), the workload classes (**W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed**, **W5 Perceive at the edge**), the binding constraint, the token ledger and the evidence grades **E1** to **E5**. Every chapter names the ones it concerns in its opening and its Summary, by their exact names, and says which of T0 to T5 it tests. Every narrative chapter has an `### Across the usage modes` subsection, normally a compact table, using the usage modes by their exact names (**Mode 0 Ambient AI**, **Mode 1 Conversational assistants**, **Mode 2 Embedded workplace assistants**, **Mode 3 Agentic work tools**, **Mode 4 Built AI applications**, **Mode 5 Autonomous production agents**) as the demand side of the hardware.
12. **Observable, expected, speculation.** Every statement about the future carries one of the three labels of *AI Governance*, Chapter 22: **observable** (happening now and documented), **expected** (supported by a stated trend or a decided instrument) or **speculation** (plausible but unsupported by present evidence). Confine the author's own projections to the concluding chapters and label them as the author's judgement; elsewhere attribute forecasts to the source that makes them.
13. **Cross-references.** Refer to chapters of this book as "Chapter N". Refer to earlier volumes in plain text, without a link, as "*Architecture as Code* (Chapter N)", "*AI Governance*, Chapter N" and so on, and cite them as (Nordqvist, 2025) for Book 1 or (Nordqvist, 2026) for the later volumes. Summarise just enough of an earlier volume that the reader is not left with a gap. The series builds strictly in publication order: a book refers only to the books before it (`test_series_references.py`). Never refer to a later volume. Every new claim either cites an external source or is the book's own conclusion, drawn in a conclusions section or summary; a reference to an earlier volume never stands in for an external source for a factual claim.
14. **Defensive and constructive.** Describe adversary behaviour by technique (MITRE ATT&CK or ATLAS identifiers) at the level needed to design controls, decisions and tests. Never include working exploit code, malware, payloads, jailbreak or prompt-injection strings, phishing kits or step-by-step intrusion instructions. Never include instructions for covert monitoring of people or for defeating the rights of employee representatives.
15. **Voice.** No marketing language, no hype, no anthropomorphism, no rhetorical questions as transitions, no filler openers. Active voice, imperative mood for instructions. Describe people with respect: never call anyone lazy, stupid or replaceable, and describe effects on people by what studies measured.
16. **Constructive debate.** Where the brief asks for a debate, use four subsections in this order: `### The case for concern`, `### The case for calm`, `### Where the positions meet` and `### What can be done`, followed by a verdict. State each position at its strongest, separate what a source reports from interpretation, and end with something the reader can do.
17. **No anthropomorphism, and "decides" only where a decision was delegated.** An AI system enriches, correlates, ranks, flags, drafts, recommends or executes a playbook; it does not suspect, understand, judge or decide in the human sense. Use "decides" for a system only where a decision was formally delegated, and name who delegated it, under which delegation profile and at which level.

## Before you submit

```bash
bookengine test -q
bookengine run check_mermaid_diagrams --write-missing
bookengine run audit_references
```
