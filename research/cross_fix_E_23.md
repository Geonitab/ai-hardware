# Cross-fixes needed from Chapter 23 (fix/E)

1. docs/22_law_regulation_and_reporting.md line 213 and the block at 266: the energy keys `wall` and `meter`. Chapter 2 defines "at the wall" as the AC input of the system under test and "at the meter" as the facility utility meter. Chapter 22's `wall` is E_DC at the facility supply input. Chapter 23 now names it `facility_at_input` and says it is the same boundary as Chapter 22's `wall`. Suggest Chapter 22 rename `wall` to `facility_at_input` (or state the difference).
2. docs/28_appendix_a_code_examples.md holds no metrics_definition or retirement_record schema for Chapter 23 (research/appendix_a_23.md exists, unmerged). Chapter 23 no longer points to Appendix A; add the schemas if wanted.
3. docs/EXAMPLE_ORGANISATIONS.md: add RDR as a record type (illustrative, Chapter 23), the Hansa 2027 tranche retirement scenario, and the Nordvik platform-hosted-elsewhere sentence (integrator).
4. docs/20 or others stating the EU Annex I: Chapter 23 now relies on Delegated Regulation (EU) 2026/2288 as read directly from Cellar (3A501.a.16, 4A507, 4A003.b above 70 WT; no 3A090/4A090).
