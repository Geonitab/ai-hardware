# data/token_prices: public list price per million tokens of hosted models (Chapter 15)

Series label: PROVIDER LIST PRICE (E3), per million tokens, USD. Price is not cost: it is what a provider charges, not what it costs to produce a token, and it is not corrected for model capability, tokenizer, caching, batch discounts, rate limits, or the reasoning tokens a model generates (those are billed as output tokens, claims C15D-040 and C15D-041). Euro values are the book's derived estimate (USD divided by the ECB reference rate, claim C15D-050), not source figures.

Collected 2026-12-04 by the C15D research session. Columns of tidy.csv: provider, model, date_available, input_usd_per_mtok, output_usd_per_mtok, source_id, grade, archive_url, notes.

Conventions
- date_available is the date of the provider's announcement page (dated by the page) unless the cell says "not stated" or "not verified"; those rows carry a price read from the provider's current page on 2026-12-04 and must not be plotted against time without a verified date.
- Grade E3 = provider price page or announcement; "E3-derived" = computed from a percentage the provider states (rows gpt-4o 2024-05-13 and gemini-1.5-flash before cut).
- archive_url is empty for every row: web.archive.org was unreachable in this session (see claims file header).
- source_id 1561 to 1580 are in research/bibliography_15_D.md; X1 to X25 are verified overflow sources listed at the bottom of that file and need numbers from the integrator.
- Per-row place in source: prices are read from the table or sentence named in the matching claim ID: 1561 C15D-001; 1562 -002; 1563 -003; 1565 -004; 1564 -005; 1566 -006; 1567 -007; X1/X2 -008; X4/X5 -009; X6 -010; 1569 -011; X13 -012; X7/X8 -013; 1572 + 1570 -014; X9-X12 -015; 1570 -016 and -018; 1574 -019; X14 -020; 1573 -021; 1575/X17 -022; X23 -023.
- Tokenizer differences (Claude 4.7 and later about 30 per cent more tokens for the same text, 1570) and context-tier pricing (Gemini 3.1 Pro above 200k, Haiku 5.5 above 100k) mean rows are not like-for-like.
- Same model over time (cuts and rises): gpt-3.5-turbo 2.00/2.00 to 0.50/1.50; gpt-4o 5/15 to 2.50/10; gemini-1.5-flash about 0.34/1.03 to 0.075/0.30; gemini-2.5-flash input up 0.15 to 0.30, output down 3.50 to 2.50; Opus 15/75 (Opus 4.1) to 5/25 (Opus 4.5) as a new model at a new price; Sonnet 5 launch price kept at 2/10 instead of the planned 3/15; Gemini 3.6/3.8 Flash announced to double on 2027-01-01.

Not in the dataset because not verified: see "Unverified" in research/claims_15_D.md (Claude 2, text-davinci-003, Gemini 1.0, 1.5 Pro and 2.0 prices, Mistral Large launch prices, GPT-6 and Fable release dates).

Trend numbers (Epoch 9x to 900x per year; 13x per year; a16z 10x per year; Gundlach 5x to 10x) are in the claims file, not in tidy.csv, because they are fitted rates from other authors' definitions of price, not list prices.
