# Response to critic_05_r4 (Chapter 5)

Date: 2026-12-04. Files changed: `docs/05_tpus_and_custom_asics.md`, `research/open_issues_05.md`, `research/claims_05.md`, this file. `docs/29_references.md` untouched; `integrate_refs.py` not run. `bookengine` is not installed, so `bookengine test` was not run. Prose count by `wc5.py`: 6,894 (was 6,898; limit 6,900). No em- or en-dashes.

## Substantive
1. **Anthropic label.** The rule now reads: expected when the date has not passed and the statement is either contracted or dated and resting on a delivered predecessor of the same class and scale or a reported milestone; speculation when without a contract, baseline or milestone. Anthropic's capacity (well over a gigawatt in 2026, multiple gigawatts from 2027) is labelled under the contracted arm, with "scale not shown, since Rainier has a chip count and no power figure, so the multi-gigawatt part from 2027 rests on the agreements alone". Qualcomm stays speculation (no contract, no same-scale predecessor), so the rule is applied to both alike.
2. **Proposition 7 and Summary.** Table 5.9 row 7 now says "a regional premium more than 10 points above same-era GPU instances in two of three regions (Ireland, Frankfurt)"; the Summary says Inf2 premiums "are more than 10 points above the GPU premiums of the same region in two of three regions". The claim that it exceeds the pooled GPU range is gone.

## Minor
1. Europe section: "Trainium2 and Trainium3 have no European price; Trainium1 has a Capacity Block price in Stockholm (USD 9.532 per 16-chip instance), outside Table 5.7."
2. Table 5.5 Qualcomm: "Qualcomm AI 100 Standard accelerators, eight per dl2q.24xlarge, were offered on AWS from 15 November 2023, in Oregon and Frankfurt".
3. Labels paragraph: Broadcom's XPV target of more than 20 GW through 2028 and the tranche for more than 1 GW are *speculation* (owner Broadcom, June 2026; targets without signed demand or power figure; also tagged in the Financing section); the USD 730 billion aggregate of four companies' 2026 capex guidance is *expected* (each company's guidance, sum of midpoints).
4. Proposition 7 falsifier: the second test is dropped; the widest spread is stated as 3.6 points.
5. Answer in brief: "the second source for these parts, a merchant GPU, is also US-designed".
6. `open_issues_05.md` (R2-1, R4-1, R4-6, R4-7) and `claims_05.md` (provisional note, Qualcomm row) updated; "Cloud AI 100" and "card-class" removed.
7. Arithmetic paragraph: "(58% below; per-chip fees of a 16-chip instance and a 64-chip UltraServer)".

## Cuts to pay for the additions
The sentence on dated GPU comparisons in the v4 paper (and "Two further points" became "One further point"); "the central question rests on such an absence (Proposition 6)"; the closing list of unexamined programmes in the European silicon section (kept in Tables 5.8 and 5.9); the sentence restating the two thresholds in the segmentation paragraph (kept in Table 5.9 row 6); "Submitters choose what to enter"; "and the book draws none"; the T0 to T5 restatement in the Summary shortened. The v4 paper (source 502) is still cited in Table 5.1 and the SparseCores sentence, so the Sources list is unchanged.

## Left for the author
Engine tests, `audit_references` and `fetch_eu_law check` were not run. Whether the cut sentence on dated GPU comparisons should return in the Summary or Chapter 4 is an editorial call.
