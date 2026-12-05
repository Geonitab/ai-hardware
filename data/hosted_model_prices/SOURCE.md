# Dataset: list price per million tokens of named hosted models (Chapter 15, Figure 15.4)

Series label: PROVIDER LIST PRICE (E3), USD per million tokens, retrieved 2026-12-04. Price is not cost: it is what a provider charges, not corrected for capability, tokenizer, caching, batch discounts, rate limits or reasoning tokens (billed as output tokens). Not converted to euro.

Derived from `data/token_prices/tidy.csv`: only rows with a day-precise announcement date whose source is cited in the chapter (OpenAI 1564, 1565, 1566, 1574, 1567, 1568; Anthropic 1569, 1570, 1571; Google 1573, 1575). The GPT-4o row of May 2024 is graded E3-derived: the price follows from the percentages stated for the August 2024 cut. Rows with an unverified date and the Mistral rows (no dated row) are not plotted. The Internet Archive was not reachable in the session, so no archive snapshot is recorded; each price rests on the provider's dated announcement page.

The series follows named models. The cheapest-model-at-threshold series of Epoch AI and a16z are a different object and are not in this dataset.
