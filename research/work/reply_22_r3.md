# Reply, Chapter 22, round 3

Prose count (stripped counter): 6,822 (HEAD before this round: 6,720; ceiling 7,000).

## Critic
- R3-1 done. Answer in brief, Proposition 5 title, body (l.309 paragraph) and Summary now say five institutional duties with a date set in an instrument were checked, each late or pending, no rate drawn. "Slow", "often late", "runs late" removed. Acts delivered on time (2024/2690, 2025/2392) have no ledger row; not added, the selection rule is stated instead.
- R3-2 done. "The book's reading: ... the duty is carried in practice by the reporting sites; the cost of carrying it was not measured."
- R3-3 done. Proposition 8 closing sentence: free capacity is the condition (4 kap. 2 §); whether it is the clock that binds was not measured. Statement of Proposition 8 unchanged in substance.
- R3-4 done in Proposition 5 (four clocks) and Proposition 8: Article 26(7)(d) requires Member States to ensure the analysis; in Sweden it binds an operator only through the bill, *expected* if adopted as proposed, with 4 a § from 1 April 2027.
- C1 done ("T4 is therefore open." in the body). C2 declined (status is global in "Reading the instruments" and given for moving items; no column added, no words). C3 done. C4 done (Nordvik sentence marked as assumption; CADA row "Proposal; no decision (*speculation* on timing)"). C5 done in text (300 kW "in some Member States", as 22B-43; 22B-36 does not state it, no ledger change needed). C6 done (second feature dropped). C7 done. C8 done ("assumed"). C9 done (Article 26(8)(c) clause in T4 paragraph, 22B-29). C10 and N9 for the lead.

## Fact-check
- Item 1 done: "about 13.5 months late" (ledger 22D-65 already says it).
- Item 2 done: "A time plan is required (4 kap. 8 §), and distribution network companies must report progress within three months and then quarterly (8 a §)". Ledger 22D-60 already has this wording; no ledger change.
- Optional wordings done: "uninterruptible power system (UPS)"; "(the book's translation)" at the bill quotation.

## IT architect
- power_utilisation comment in Appendix A now: "Annex VII indicator; its definition in the Regulation was not established (22B-10)".
- rated_energy_input_mw comment: "design ratio of 1.5, the assumed ratio of total to IT power" in the chapter block and Appendix A.
- Boundary keys unchanged: it_at_ups, wall, meter.
- Chapter 23 items (evidence grade, `system`, HOST-FW-0001, W4 phrase) are not Chapter 22's.

## Facts for the integrators (docs/EXAMPLE_ORGANISATIONS.md), from itarch_r3 section 8
1. Identifiers: DCDR-NR-2201 (Nordvik, Chapter 22), RDR-HM-2301, TKL-HM-2301 (Chapter 23).
2. Nordvik design case (assumption, Chapter 22): installed IT power 1,200 kW, rated energy input 1.8 MW at design ratio 1.5, first full reporting year 2027.
3. Nordvik fine-tuning scale: 1,000 H100-hours (assumed), about one nineteenth of the modification criterion.
4. Hansa research cluster: hypothetical 512 accelerators for 90 days (about 2.0e24 FLOP).
5. Roles used and not in the profile: platform operations lead, asset manager, facility operator, facility manager, platform owner, information security, finance.
6. "Where each fact appears": add Chapter 22 to the Nordvik demand row.

## Checks
format_citations --check 0 problems; audit_references (25 orphaned anchors, pre-existing, other chapters); heading and caption checks pass; YAML blocks parse.
