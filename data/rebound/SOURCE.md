# data/rebound: tokens processed and total data centre electricity

Source numbers: the `source_id` values are the canonical numbers of `docs/29_references.md`. The researchers' provisional keys were converted on 2026-12-06 by matching each source's address (key to address from `research/claims_15.md` and `research/bibliography_15.md`; table in `research/final_report_G6.md`). `unlisted:<address>` marks a source that is in no bibliography entry yet: the press report behind the OpenAI 6 billion tokens per minute date (address not recorded).

Retrieved 2026-12-04. Claims ledger: the C15E rows of `research/claims_15.md`.

`tidy.csv` columns: series, entity, metric, value, unit, period, date_reported, definition, source_id, grade, notes. One row per observation. Values are as reported, not smoothed. "Over" and "nearly" in a source are noted in `notes` (lower or upper bound).

Two kinds of series sit side by side and must not be merged:

- **Tokens (E4, vendor-reported).** Scopes differ: Google "products and APIs" (May 2025) and "surfaces" (July 2025 onward) are monthly totals that include internal surfaces; Google "direct API use" and OpenAI "API platform" are per-minute rates; Microsoft is a fiscal-year total for Foundry APIs only; OpenRouter is a cumulative count of traffic on one platform. None is audited. Per-minute rates are not converted to monthly totals here because the scopes differ.
- **Energy (E2, agency or laboratory model estimates and scenario projections).** IEA global and Europe figures, LBNL United States figures. 2028 and 2030 values are scenarios, not forecasts of record; label them as the IEA's or LBNL's scenarios in the text.

## Per value: source, grade, place in source

| Rows | Source | Grade | Place in source |
|---|---|---|---|
| Google 9.7 trillion and over 480 trillion | 821 | E4 | Keynote text, paragraph on tokens, 20 May 2025 |
| Google over 980 trillion | 822 | E4 | Call remarks, 23 July 2025, paragraph on tokens |
| Google over 1.3 quadrillion; 7 billion per minute | 823 | E4 | Call remarks, 29 October 2025 |
| Google over 3.2 quadrillion; 19 billion per minute | 824 | E4 | Keynote text, 19 May 2026 |
| Google nearly 32 billion per minute | 825 | E4 | Call remarks, 28 October 2026 |
| Microsoft over 500 trillion, Foundry APIs, FY2025 | 826 | E4 | Nadella prepared remarks, call of 30 July 2025 |
| OpenAI 6 billion per minute | 827 | E4 | Statistic panel on DevDay 2025 page; date from a press report that is not in the bibliography |
| OpenRouter over 100 trillion; reasoning share over 50% | 828 | E4 | Abstract; section on reasoning models (HTML v1) |
| IEA 415 TWh (2024), Europe 70 TWh, accelerated-server share 15% | 829 | E2 | Executive summary p. 13; Chapter 2 pp. 49 to 63 |
| IEA 945, 1,260, 800, 670 TWh (2030) | 829 | E2 | Executive summary p. 13; Chapter 2 summary p. 49 |
| IEA 2025 growth 17% / almost 20% | 830 | E2 | Slides 2 to 4 of the June 2026 presentation |
| LBNL 76 TWh (2018), 176 TWh (2023), 325 to 580 TWh (2028) | 831 | E2 | Executive summary, pp. 4 to 5 |
| LBNL 192 TWh (2024), 464, 649, 521 to 843 TWh | 832 | E2 | Executive summary and Section 1 "Total Energy Use", Table 2 |
| 430 TWh (IEA 2025 US 2030, second-hand) | 832 | E2 | Section comparing projections, Figure on industry estimates |

## Known limits

- No audited or independent token count exists; the vendor series show order of magnitude and direction only.
- Europe in the IEA report is the IEA region. No measured EU-27 total was found (the Commission's November 2025 page repeats the IEA; that page is not in the bibliography).
- Total tokens and total electricity are different quantities; any ratio is a derived inference, labelled E5 in the claims ledger.
