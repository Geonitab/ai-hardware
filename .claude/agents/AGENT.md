# AI Hardware: Agent Team

This directory defines the specialist sub-agents of the book project. Each agent is a Claude Code sub-agent with a single role.

| Agent | Role |
|---|---|
| `writer` | Drafts chapter sections against a brief, in the author's voice |
| `editor` | Language, style, British English and consistency |
| `researcher` | Verifies sources, legal articles and technical claims |
| `critic` | Challenges the argument, the evidence and the labels |
| `it-architect` | Validates artefacts, code blocks and the architecture described |
| `graphic-designer` | Creates and checks the Mermaid diagrams |

## Example invocations

```
@writer Draft the section on the design decisions in chapter 04.
@researcher Verify the article numbers cited in chapter 02.
@graphic-designer Create a diagram of the evidence-to-decision flow for chapter 03.
```

## Project context

- **Instructions:** `CLAUDE.md`, `AGENTS.md`
- **Book configuration:** `book.yaml`
- **Style:** `docs/STYLE_GUIDE.md`, `docs/AUTHOR_PERSONA.md`, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/DIAGRAM_STYLE_GUIDE.md`
- **Example organisations:** `docs/EXAMPLE_ORGANISATIONS.md`
- **Blueprint:** `docs/BOOK_BLUEPRINT.md`
- **Bibliography:** the file named by `references_file` in `book.yaml`
