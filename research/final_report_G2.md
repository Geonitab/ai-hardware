# Final report G2 (chapters 8 to 13, Part III introduction), 2026-12-06

## Changed
- docs/08_beyond_digital_silicon.md: Table 8.1 SpiNNaker2 row regraded E3 to E4 (preprint, no peer-reviewed version confirmed; Chapter 2 rule).
- docs/09_memory.md: Figure 9.1 caption repaired (stray parenthesis, "Source:" kept so test_figures passes).
- docs/10_numerical_formats.md: the Qin 2026 preprint regraded E5 to E4 in six places (Answer in brief, ceiling paragraph, scope sentence, sparsity evidence, summary); the 54 per cent ratio is marked as the book's arithmetic.
- docs/12_systems_and_software.md: generic "Source: as cited in the rows" captions of Tables 12.1 to 12.5 made specific (open_issues_12 round 2).
- docs/11_interconnect.md, part_iii_memory_numbers_networks.md: no edit needed.

## Found already done (no change)
- Chapter 11 UALink 200G 1.0 graded E3; Chapter 10 consortium specifications E3 and MLCommons summary E4; Vera Rubin "NVIDIA states that it has shipped (17 November 2026); no delivery count is public" is the same phrase in Chapters 9, 11, 12; Chapter 10 line 235 dates (2 December 2027, 2 August 2028) already labelled expected; Chapter 13 Hansa 512 H100-class cluster wording and the O --> E edge in diagram_13_training_demands.mmd.
- Machinery Regulation 14 January 2027 and CRA dates do not occur in my chapters (Chapters 14 and 22).
- The one "20 January" in Chapter 12 is a Commission Q&A publication date, correct.

## Not verified / left
- No web verification done; the remaining open_issues items (JEDEC primary pages, MLCommons tables, Nechipurenko body, Young and Daly papers, IEA/Epoch splits, UXL members, Rubin delivery count) need access this session did not use and stay open as stated in the chapters.
- Chapter 12 author's-note placement of the Anthropic drafting disclosure: editorial decision, not changed.
- Chapter 9 Table 9.x and Chapter 13 Figure 13.1 PNG not re-rendered.
- Checks: validate_diagram_readability passes (26 diagrams); `bookengine test -q -k "figures or citation or numbering"`: 16 passed, 1 skipped. No new sources; no bibliography_final_G2.md.
