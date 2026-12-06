# Cross-fixes from Chapter 22 (fix/E)

1. docs/EXAMPLE_ORGANISATIONS.md, "Programmes and identifiers": add "DCDR-NR-22-01 (data-centre disclosure record, Chapter 22)" or tell Chapter 22 to drop it (research/integration_notes.md I2).
2. docs/17_*.md (owner of Chapter 17), Article 26 pointer (integration D7): "Article 26(6)" for the duty to use waste heat and "Article 26(7)(d)" for the cost-benefit analysis, both for a total rated energy input exceeding 1 MW (verified against Directive 2023/1791 on 2026-12-05).
3. docs/19_*.md, D8: use "total rated energy input exceeding 1 MW" (Directive wording) and one clause that the Swedish bill uses installed power.
4. docs/29_references.md (lead): add 3401 to 3403 from research/bibliography_fix_E_22.md; source 1031 (third-party EnEfG mirror) is no longer cited by Chapter 22 and may be dropped if no other chapter cites it (Chapter 25 does).
5. Chapters 10, 14 (D6): label dated future provisions (AI Act 2 Dec 2027, 2 Aug 2028; CRA 11 Dec 2027) *expected*.
6. docs/29_references.md source 716 (Chapter 22 Sources item 8): the Code of Practice Transparency Chapter is the Commission's AI Office document; the author string "Oliver & Bommasani" is wrong, so the citation label in Chapter 22 reads incorrectly. Correct the entry's author to "European Commission, AI Office" and rerun `format_citations --fix`.
7. Directive (EU) 2023/1791: Chapter 22 cites source 972 (Official Journal text), Chapter 19 source 886 (consolidated 2026-08-05). Unify (integrator); Chapter 22 reads the OJ text via Cellar CELEX 32023L1791.
8. Chapter 23 (see cross_fix_E_23.md item 1): Chapter 22's block keys are now `facility_at_input` and `facility_at_meter` (were `wall` and `meter`), matching Chapter 23; Chapter 23's remark "Chapter 22's block keys it `wall`" (docs/23, line 80) can be deleted.
9. docs/29_references.md: add 3404 (Directive 2025/794) from research/bibliography_fix_E_22.md.
