# Shared instructions for round-1 researchers (Chapters 22 and 23, *AI Hardware*, Book 17)

Date today: 2026-12-04. Repository: /home/user/ai-hardware, branch chapters/22-law-regulation-and-reporting. The engine is installed: `. ~/venv/bin/activate` then `bookengine run fetch_eu_law ...` (works against the Publications Office's Cellar service; `list`, `get <key-or-CELEX> --article N [--paragraph P] [--recital R] [--toc]`, `latest <celex>`, `sfs ...` for Swedish statutes from the Riksdag; a CELEX number also works for instruments not in `list`, including consolidated versions such as 02024R1689-20260727; use `latest` to find consolidated versions). Read first: CLAUDE.md, research/WRITING_PLAN.md (sections 0, 1, 1.1 and the briefs of Chapters 22 and 23 in 2.1), research/QUALITY_RUBRIC.md.

## Rules
- Open every primary source in this session (WebFetch, WebSearch, fetch_eu_law, the vendor or standard-body page). Memory is not a source. A fact you cannot open is not recorded as verified; put it in your "unverified" list.
- Law: verify with the instrument text (consolidated version), quote the exact words (short), give article, paragraph and point. State the status and date of any proposal, and whether an act is in force, applies, and from when (as of 2026-12-04). Check whether an amending act changed the provision (e.g. the AI Act simplification Regulation (EU) 2026/1744; the Omnibus changes to the CSRD). Frame as implications, never as legal advice.
- Security (Chapter 23): describe attacks by class and by control. No exploit code, no proof-of-concept steps, no payloads. Cite papers and advisories by identifier (CVE only where you opened the advisory).
- Evidence grades: E1 independently measured under a published method; E2 standard, regulator's text, peer-reviewed paper; E3 vendor specification or documentation; E4 vendor-reported result; E5 estimate. Never grade higher than the source supports.
- No personal details of anyone in any outside request. No invented sources, figures, quotations or article numbers.
- Do not edit any file except your own output files named below. Do not commit or push; the lead does that.

## Output 1: claims ledger part, `research/work/claims_<your-id>.md`
A Markdown table, one row per claim: `ID | Claim (one sentence, as it could appear in the chapter) | Source no. | URL | Retrieved | Exact quote (short, verbatim) | Grade | Limitation`. IDs are `<your-id>-01`, `-02`, ... (for example `22A-01`). Include rows for counter-evidence and limitations too (retractions, disputes, single-source status, vendor-only status, abstract-only reads). For law rows, the quote is the operative words of the provision; put article/paragraph in the claim.

## Output 2: bibliography fragment part, `research/work/bib_<your-id>.md`
Only for sources you opened and used. Format, exactly, one line per source, numbers only from YOUR range:
`- [**Source [N]:**]{#source-N} Author or organisation (Year). *Title.* Publisher. Available at: [url](url) (accessed 2026-12-04).`
Use the authentic title, author, year and a stable address (for EU law the EUR-Lex ELI or CELEX address, e.g. https://eur-lex.europa.eu/eli/reg/2024/1689/oj; for Swedish statutes the Riksdag or lagen.nu address as opened). One entry per source; do not duplicate a URL. Sources 1 to 16 are the series (source N is Book N); do not add them.

## Output 3: a short report as your final message (under 400 words)
What you verified, what changed since your expectations (for instance a provision amended, a date moved, a proposal withdrawn or adopted), the 5 to 8 findings the chapter writer must know, and the unverified list. Do not paste the ledger into the message.

Prefer fewer, better-evidenced rows (aim for 25 to 45 rows) to coverage. Rows must be sufficient for a writer to draft from the ledger alone.
