# Fix report E, Chapter 24 (2026-12-05)

## Changed in `docs/24_choosing_hardware.md`
- Law re-verified with `fetch_eu_law get`: Data Act Art. 25 (now "maximum notice two months, transitional period at most 30 calendar days, alternative at most seven months"), DORA Art. 28(8) (exit strategies for ICT services supporting critical or important functions; "sufficiently tested and reviewed periodically"), CRA Art. 13(8) and (19), 69(2), 71(2) (application 11 Dec 2027; Art. 14 from 11 Sept 2026), Directive 2014/24/EU Arts. 42(4), 67(5), 68(2), EED Art. 12. Sentences corrected or completed to match the text.
- F7/L3/I1: Nordvik's citizen-facing assistant has one target, TKL-NR-2501 (with HWD-NR-2501), Mode 1 Conversational assistants; earlier TKL-NR-0201 to 1501 are illustrative and superseded.
- D1 (Vera Rubin phrase), D3/T3 (reworded in the chapter and its Summary; "replaced in quarters" removed), F1/F2 (rack power points to Chapter 16 with its grades), F9 (inputs of Chapters 15 and 21 stated and why they differ; 10,000 EUR is a unit step), I5 (AIDR-1700 to 1749 Nordvik, 1750 to 1799 Hansa), thresholds 0.70/0.90 checked against Chapter 12.
- V1 to V7: T1 and T2 "consistent" (and untested here), T3 and T5 "open", with the earlier chapters' verdicts named.
- Citation fix: sources for Meta 5.5 years and Amazon six to five years were cited as 141 (Alphabet); now 3450 and 3451, opened on sec.gov.
- Cross-reference fixes: CPU-row figures belong to Chapter 14 (not 7); Chapter 20 dates of 10 and 27 January and 17 February 2027 stated as Chapter 20 has them; Chapter 14 ratio ranges stated with the sets they describe.
- Prose trimmed by about 350 words of repetition to stay at the ceiling (about 6,970 on the reviewers' count).

## Could not be verified
CRA Annex I Part II (SBOM) text (annex not served); Swedish procurement act; independent Vera Rubin delivery count; no decision-method outcome studies searched.

## Remains
No critic/fact-check/editor sub-agents were run (no agent tool in this session). `format_citations --check` and two reference tests report 3450 and 3451 as absent from `docs/29_references.md` until the integrator appends `research/bibliography_fix_E_24.md`. Other failing tests (figures in other chapters, LaTeX captions) are not in this file.

## Cross-fixes needed
See `research/cross_fix_E_24.md` (source 141 in Chapters 15, 21, 23; Chapter 18 line 228; Chapter 21 reason for 1.15 and five years).

## Second pass (critic, editor, fact-check reviews applied)
Verdict words now Chapter 1's five (T1 supported in part, T2 supported with limits, T3 open, T5 supported in part); screens re-ordered (S1 and S2 by class, S3 and S6 per option after step 4, S4 and S5 at step 5) and Figure 24.1 redrawn with the return loop; W1 stated as outside the T1 statement; worked example gets an eight-accelerator node line and labels the 25 times as single-accelerator; T2 pair called an illustration with a stated failure condition; scoring scores called placeholders; operator counter-position and proportionality added; accounting lives two to six (Chapter 21, Table 21.6); Table 24.3 retitled and corrected (14 providers, xAI "start to finish", TPU clause cited to [214] and [234], columns aligned); Table 24.4 numbered; Anthropic cited [229]; Pope 2022; nested parentheses fixed; future-date labels; Vera Rubin phrase dated 17 November 2026 with Chapter 16's "in production" noted; Svk "legal form is open" dropped; unverified ratios marked. Prose cut from about 7,500 back to about 6,900 by the plain count (about 7,000 with headings). Checks: format_citations reports only 3450 and 3451 (not yet in 29_references.md); audit_references, fetch_eu_law check, check_mermaid_diagrams clean for this chapter. Cross-fixes 4 to 7 added to cross_fix_E_24.md.
