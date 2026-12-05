# Critic, Chapter 8, round 3

Date: 2026-12-04. Chapter: `docs/08_beyond_digital_silicon.md` (chapter not edited). Rubric: `research/QUALITY_RUBRIC.md`; plan sections 0, 1 and brief 2.1 Chapter 8; round 2: `critic_08_round2.md`, `revision_08_round2.md`. `bookengine` was not run; checks below were done by hand.

## Verdict on round 2

All fourteen round-2 items are resolved in substance.

- 1: "offered" is defined; Mythic and Q.ANT are excluded and named; the answer and Summary say that availability to a European buyer was not verified. A residue is item 1 below.
- 2: Table 8.4 gives thresholds M0 to M5. A residue is item 3 below.
- 3: present vendor claims are *observable*, vendor-reported; roadmaps are *expected*; Table 8.3 row 2 is split by source and date.
- 4: W-05 is E4 and W-03 is E2 with the offered product E5 noted. The YAML parses: 7 entries (limit 8), every source number is in the Sources list, and every grade matches Tables 8.1 and 8.2.
- 5: T5 is no longer claimed as supported (wording residue in item 4).
- 6: "ledger" now means the token ledger throughout (grep confirms; the remaining uses are "decode ledger" and "putting a figure into a ledger").
- 7: no T3, T0 or T2 reference remains in the chapter.
- 8 to 14: fixed.

Fact-check rows R02, R17, R22 to R29: the new rows C8A-55 to C8A-61 and C8B-54 to C8B-57 match the chapter text. Source 826 is in the Sources list and the bibliography fragment. 9.475% and 9.258% agree with C8A-59; 9 million is marked A5 and derived (C8A-61); "programmed before inference begins" agrees with C8A-60; 4 Gop/s with C8B-56; "announced 2026-11-09, beginning November 2026" with C8B-57.

Recomputation (all reproduce):

- 70e9 x 3.1 / 35e6 = 6,200 chips.
- 70e9 x 2 / 35e6 = 4,000 chips.
- 70e9 / 9e6 = 7,778 chips.
- 13e9 x 3.1 / 35e6 = 1,151 chips.
- 1.4e11 / 12.4e12 = 11.3 mJ, and / 6.7e12 = 20.9 mJ.
- 2.6e10 / 12.4e12 = 2.10 mJ.
- 4 x 80 x 8,192 x 8,192 = 2.147e10, which is 15.3% of 1.4e11.
- At 131,072 tokens: 3.436e11, which is 2.45 times, and the text says about 2.5.
- 7e9 x 3.1 / 35e6 = 620 chips, which matches M3.
- 214e12 / 4e9 = 53,500, which matches "tens of thousands of times".

No em-dashes. Prose is inside the 4,500 to 7,000 range (about 5,300 words, tables and code excluded).

Count: 7 objections, 3 SUBSTANTIVE, 4 COSMETIC.

## Objections

1. **Rubric 23, 1. SUBSTANTIVE.** Location: "The record" paragraph (definitions); Tables 8.1 and 8.2; Summary, paragraph 1.
   - Problem, term in two senses: "limited product" is defined as "offered to a few customers, as a pilot or as a proof of concept". "Offered" is then defined as a vendor statement of general availability or volume, and "a pilot for selected participants is not an offer in this sense". The chapter therefore uses "offered" in the first definition in the sense it excludes in the second. Table 8.1 also classes d-Matrix (volume to "priority customers") and Q.ANT (a pilot) in the same class, while only d-Matrix counts as "offered".
   - Problem, uneven application: Mythic and Q.ANT are excluded on fine print found on their pages (an evaluation kit, a pilot). Innatera, Axelera and d-Matrix are admitted on press releases whose fine print was not tested. Axelera's shipment date is "not verified". The Q.ANT page says "available now", the same wording as Innatera's.
   - Resolution: use "sold or shipped" (or "stated as generally available") in the definition of the three groups, and keep "limited product" for pilots, evaluation and priority customers. Say that the exclusion test was applied only to the vendor pages read. Note Axelera as admitted on description only, or drop it from the group.

2. **Rubric 16. SUBSTANTIVE (small).** Location: Europe, Policy and Quantum paragraphs; Photonics paragraph.
   - Problem: future statements carry no label in place. Chalmers "aims at a superconducting quantum computer with one hundred well-functioning qubits" has no label and no row in Table 8.3. "Lightmatter's roadmap places co-packaged optics in 2027" and the 150-qubit upgrade are labelled only in Table 8.3. "User availability expected by autumn 2026" is a past date with no label.
   - Resolution: label the Chalmers aim *speculation* or *expected* (an aim, with no date, so *speculation*) and add a Table 8.3 row. Add "(*expected*)" in place for the Lightmatter and Euro-Q-Exa sentences. Mark the SOL date as past and unverified.

3. **Rubric 2, 3, 21. SUBSTANTIVE.** Location: Table 8.4, M0 and M2, the row "Digital in-memory, photonic and neuromorphic compute".
   - Problem: the common frame is a decoder of at least 70 billion weights at 8,192 tokens, and M2 applies it to neuromorphic compute. The chapter says neuromorphic parts are offered for W5 and Mode 0 sensors, so the threshold tests them against work they do not target. The chapter then reports that no source meets any row. For the neuromorphic edge parts that result follows from the frame, not from the evidence, and a neuromorphic or Innatera-type vendor would dispute it first. The frame also conflicts with the practical guide, which says "a model class the organisation runs" (Nordvik and Hansa run no 70-billion-weight decoder of their own).
   - Resolution: add a W5 row, for example "joules per inference at a stated sensor task, orderable by 2028-12-31, with an E1 or E2 result against a conventional microcontroller or NPU". Alternatively state that M0 is a default to be replaced by the buyer's model class, and that edge neuromorphic parts are tested under that row.

4. **Rubric 21. COSMETIC.** Location: Summary, paragraph 2.
   - Problem: the rubric's three outcomes are supported, weakened or open. T5 is graded "consistent, not tested", which is a fourth value. The worked example and proposition 3 bear on T2, but T2 is neither named in the opening nor recorded in the Summary.
   - Resolution: write "open (not tested)" for T5. Add one sentence naming T2 as partly supported by the incomparability finding, or state that the chapter does not test it.

5. **Rubric 17, 1.6. COSMETIC.** Location: Summary, paragraph 3; Table 8.4.
   - Problem: the book's thresholds sit in a body section, outside the confined Summary. They are labelled as assumptions, which is acceptable. The sentence "Both rest on the tables above and on nothing outside them" is inaccurate, because a factor of two and a 2028 date are reasoned choices and no table supports them. The reasoning is new content in a summary.
   - Resolution: write "Both are my choices, not drawn from any source", and keep the one-line reasons.

6. **Rubric 9, 25. COSMETIC.** Location: Table 8.1 and the Digital in-memory paragraph, Corsair row.
   - Problem: "2 to 5 times (up to 10 times) shorter end-to-end request time" merges two configurations. The 2 to 5 times figure is for interactivity-optimised and the 10 times figure for energy-optimised configurations (C8A-55). "N times shorter" is also ambiguous; the source says speedup.
   - Resolution: write "2 to 5 times speedup (interactivity-optimised), up to 10 times (energy-optimised)".

7. **Rubric 16, 23. COSMETIC.** Location: Table 8.3, row "Corsair ships in volume".
   - Problem: the row is labelled *observable* while stating that no delivery report was found. This stretches "documented" past the definition given above the table.
   - Resolution: label it "vendor-stated, unconfirmed", or keep *observable* for the statement and say the shipment itself is undocumented.

## Whether a substantive objection remains

Yes. Three remain: items 1, 2 and 3. Each is a small, local fix, and none contradicts a source or calls for new evidence. After they are fixed, I find no substantive objection. The chapter should not close on round 3.
