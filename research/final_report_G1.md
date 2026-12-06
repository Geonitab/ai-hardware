# Final report, key G1 (Chapters 2 to 7, Part II)

Most cross-fix items had already been applied in fix/A, fix/B and fix/C; I checked each against the text before touching anything.

## Changed
- docs/02_foundations.md, evidence-grade table (L2): E3 now covers consortium specifications (OCP MX, UALink); E4 covers a consortium's own unaudited summary of results; a note says that author independence is stated beside a preprint and does not raise its grade. Filings E2 and preprints E4 were already in the table. No new sources were used and none were added.

## Checked, no change needed
- Chapter 4: rack power points to Chapter 16 (no "documented once" or "not published" remains for GB200, GB300 or Vera Rubin NVL72); 440 kW is labelled as nameplate; the facility-binds statement is gone.
- Chapters 2 and 6: TKL-NR-0201 is superseded by TKL-NR-2501 and the usage mode is Mode 1. Chapter 6 points to 2501 and keeps 0601 as chapter-local.
- Chapter 2: the MFU range is attributed to the PaLM table and Llama 3, and the nested boundaries and the Hansa estate/cloud distinction are stated.
- Chapter 7: the Figure 7.1 caption has "Source:", Table 7.2 follows the preprint rule (E4), and the 2027 and 2028 dates are labelled *expected*.
- Tests `figures or citation or numbering`: 16 passed. `validate_diagram_readability`: all 26 diagrams readable.

## Not verified or left
- The open items in open_issues_02 to 07 that depend on sources I could not open were not resolved (AMD pages returning 503, paywalled InferenceMAX, 10-K rows for Chapter 3, the unopened vendor pages of Chapters 5 to 7, the legal checks listed in open_issues_07). I opened no sources in this pass and invented none.
- Chapter 2 prose is about 100 words over its ceiling, as fix/A noted. I made no further trim.
