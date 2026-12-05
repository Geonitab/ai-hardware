# Review C (editor): chapters 15 and 16, figure captions

Method: grep and `bookengine run validate_figure_captions` / `validate_heading_capitalization` (both pass). Read-only; docs/ not edited.
Clean: no em-dashes or en-dashes in either chapter; no marketing language in prose; citation form `([N, Author, Year](29_references.md#source-N))` consistent; headings sentence case; future statements carry *expected*/*observable*/*speculation* where found (15:62, 134, 292, 306, 352, 463; 16:3, 15, 40, 46, 158, 162, 164, 200, 295). Figures 15.1 to 15.5 and 16.1 have captions with Source or Illustrative. Chart alt texts are neutral.

## Findings (file, line, current, replacement)

1. docs/15_generations_of_tokens.md:140 (anthropomorphism / "decides" without delegation)
   current: "the boundary of the power measurement decides the number more than the chip does"
   replace: "the boundary of the power measurement sets the number more than the chip does"
2. docs/16_power_and_cooling.md:98
   current: "The return temperature decides what heat can be reused"
   replace: "The return temperature sets what heat can be reused"
3. docs/16_power_and_cooling.md:184 (heading)
   current: "...the rack inlet decides how much mechanical cooling remains; ..."
   replace: "...the rack inlet sets how much mechanical cooling remains; ..."
4. docs/16_power_and_cooling.md:285
   current: "the facility-water supply chosen in step 4 decides whether a heat pump is needed"
   replace: "the facility-water supply chosen in step 4 determines whether a heat pump is needed"
5. docs/16_power_and_cooling.md:110 (marketing-sounding, in a citation of ASHRAE)
   current: "more than the 1,900 cfm of a best-in-class floor tile"
   replace: "more than the 1,900 cfm of the best floor tile" (the figure is ASHRAE's; line 78 already says "best floor tile")
6. docs/15_generations_of_tokens.md:304, end of Figure 15.4 caption (unclear wording; also long, with explanatory text that belongs in the body)
   current: "the marked Opus 5.5 point per same text applies the approximate 30 per cent tokenizer factor."
   replace: "the marked Opus 5.5 point applies the approximate 30 per cent tokenizer factor stated in the text." Also "tokenizer" is fine in British English.
7. Table captions without Source (STYLE_GUIDE form asks for source or "Illustrative"): docs/15_generations_of_tokens.md:32 (Table 15.1), 132 (15.5), 160 (15.6), 320 (15.8), 342 (15.9), 381 (15.10), 420 (15.11); docs/16_power_and_cooling.md:25 (16.1), 54 (16.2). Sources are in the table cells, so add a closing clause, e.g. "Sources: as cited in the rows." or, for 15.1, 15.10, 15.11 (the book's own reading), "The book's own arrangement." Author call; not wrong, only inconsistent with 15.3, 15.4, 15.7 and 16.3 captions.
8. docs/16_power_and_cooling.md:11 (Figure 16.1 caption): ends "Illustrative: the book's own arrangement of sources cited in the text." Form is accepted; for consistency with Figure 15.1 consider "Source: the sources cited in the text; the arrangement is the book's own." Optional.
9. docs/16_power_and_cooling.md:152 (heading, future-tense claim "is moving towards ... on announced roadmaps"): the body at 158 labels *expected*, but the heading does not. Optional: "...is moving towards higher-voltage DC on announced roadmaps (expected), ..." or leave, since the heading carries "announced".

## Not defects (checked)
- "Realizing", "Optimized", "Maximizing", "Datacenters", "center" (16:323, 342, 343, 363, 377, 383) are titles of cited works in the bibliography; keep as published.
- "AMD" matches, "datacenter" at 15:563 is a source title.
- Chart files: chart_cost_per_mtok_utilisation, chart_hosted_model_output_price, chart_llama2_70b_per_accelerator, chart_rebound_tokens_electricity (png and svg) are referenced at 15:68, 278, 302, 346; captions at 15:70, 280, 304, 348. No chart in chapter 16 (Figure 16.1 is diagram_16_power_cooling.png).
