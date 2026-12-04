# Critic, Chapter 8, round 4 (closing review)

Date: 2026-12-04. Chapter: `docs/08_beyond_digital_silicon.md` (not edited). Inputs: `critic_08_round3.md`, `factcheck_08_round3.md`, `revision_08_round3.md`, `QUALITY_RUBRIC.md` (items 1 to 3, 8, 12, 13, 16 to 26). Pages re-opened today: Zenodo record 24112408 (API), qant.com/photonic-computing, the Innatera release (EE Journal) and innatera.com, mythic.ai, exportcontrol.geon.se (chapter 8 and contents), Chalmers WACQT page, LRZ news page, Lightmatter llms.txt, Marvell release, EuroHPC releases for Euro-Q-Exa and SOL, Gimlet post. The d-Matrix release is behind a Cloudflare block today; its wording rests on round 3.

## (a) Round 3 items

The three substantive round 3 objections are resolved in substance, with residues that return below as S1 to S3. The ten fact-check rows (A10, A07, T11, A04, P14, A02, A18, A19, P15, A21) are all resolved; none is a mismatch now.

- Critic 1 ("offered"): the term is gone and "stated as shipped" is defined once. Residues: S1 and S2.
- Critic 2 (labels): Chalmers (*speculation*, Table 8.3 row), Lightmatter 2027, Marvell fiscal 2028, Euro-Q-Exa (*expected*) and the past SOL date are fixed in place. A new unlabelled future statement was introduced: S3.
- Critic 3 (frame): M0 is a default the buyer replaces, M2 no longer covers neuromorphic parts, and row M6 tests edge parts at the device boundary. Resolved. The sentence that no row is met "follows from the evidence, not the frame" is now true.
- A10: the chapter quotes both "Available now" tags and the single "Available as proof of concept" line, and counts Q.ANT as not shipped. Matches the live page. The trade-press line "Commercial systems are planned for the second half of 2027" is exact (see S3).
- A07: Zenodo record: title, 11 November 2026, five authors, one affiliated with Q.ANT (Lohrmann; Weidendorfer's affiliation is blank). Abstract: "exceeding 50x" and "25x for ResNet-18", "approximately a factor of six", "approximately 6-7 bits", conversion, data movement, electronic processing and compiler support as constraints. The chapter says no more than the abstract and says the body was not read. It leaves out the abstract's statement that accuracy "supports the evaluated AI and image preprocessing tasks" and its conclusion that the results "support further investigation". That is not an overstatement, but a Q.ANT-side reader would add it. Match.
- T11: the release is datelined Delft and says "headquartered in Delft"; the home page footer gives Rijswijk. Chapter: "Delft, per its release". Match.
- A04: full alt text exact; menu lists Vanguard, Starlight, Mead, M1; no other dated trace of a later part in the page text. Match. "Operational, proven, and available today", the evaluation kit and "up to 100x ... vs. comparable conventional digital/GPU inference" are exact.
- P14: matches the live chapter 8 ("one argument, narrower than its title"; the rule "does not make a cloud service an export"; it controls the shipment to a data centre). It is Chapter 8 of the site's contents. Match.
- A18, A19: "can open the door ... with focused advances" and "believe ... could be ready" are in the text and Table 8.3. LRZ page wording exact.
- Ledger rows C8A-62 to 65 and C8B-58 to 62: quote and chapter sentence agree in each. C8A-65 is the book's classification. C8B-58 is checked above. C8B-59 to 61 agree with the pages. C8B-62: Chalmers page "one hundred well-functioning qubits and to run at least one useful algorithm"; page updated 19 November 2025; no date for the aim. Match.
- Marvell: "second half of fiscal 2028", completed 2 February 2026. Lightmatter: "near-optics 2026, co-packaged optics in 2027" (llms.txt). Euro-Q-Exa: "by the end of 2026", "early 2027". SOL: "expected ... by autumn", 140 qubits analogue, "planned upgrade in 2027", EUR 13 million. All match; the chapter labels each in place.
- Arithmetic reproduced again (6,200; 4,000; 7,778; 1,151; 11.3 and 20.9 mJ; 2.10 mJ; 2.147e10 = 15.3%; 2.45 times; 620). No em-dashes (grep 0). "Offered" survives only in "no offer found" and "an offer" (ordinary use).

## (b) and (c) Objections

Count: 3 SUBSTANTIVE, 5 COSMETIC.

**S1. Rubric 23, 12. SUBSTANTIVE (small). The "stated as shipped" test is not applied uniformly to Innatera.**
- Location: definition paragraph under "The record"; Answer in brief; Mode 0 row; Summary paragraph 1; Table 8.1 Innatera.
- Problem: the definition requires "a dated vendor statement that the part ships or is in volume production". The Innatera release (2025-05-21) says "first commercially available microcontroller" and "Pulsar is available now". It does not say shipping, sampling or volume. "Available now" is the same wording on the Q.ANT page, and "available today" on the Mythic page; both are rejected because of the fine print beside them. Innatera's own current page (the chapter's source 812, cited only for the address) says the developer programme is "now open to early adopters", with a registration form and "We will reach out to you in few days". That is the fine print the chapter calls early access. The definition says the test was applied to the pages read, and 812 was read. "Neuromorphic microcontrollers" is a group of one vendor, and Mode 0 says "Edge neuromorphic parts" (plural), which includes Akida 2 (a cloud service, "not a silicon shipment" in Table 8.1).
- Resolution: either widen the definition to "ships, is commercially available or is in volume production" and say that the Innatera release and the Q.ANT tag differ only in the Q.ANT proof-of-concept line, or drop neuromorphic from the group and say Innatera is "stated as commercially available (release of 2025-05-21); its page of 2026-12-04 describes an early-adopter developer programme". Name Innatera, not "parts", in the Mode 0 row.

**S2. Rubric 23. SUBSTANTIVE (small). Readiness classes contradict their own definition in four places.**
- Location: definition of "limited product" (sold or shipped only on restricted terms: pilot, evaluation kit, proof of concept, early access, priority customers, or one secondary source); Tables 8.1 and 8.2; Figure 8.1 caption.
- Problem: (1) EnCharge ("Early-access developers") is classed Demonstrator, though early access is named under limited product. (2) Axelera is classed "Limited product (description only; no shipment statement read)", which meets none of the listed conditions. (3) Euro-Q-Exa and SOL are classed "Limited product (research access)", which is not sold. (4) The figure caption sets "stated as shipped" (graphite) against "demonstrator or limited product" (copper), while Tables 8.1 and 8.2 class d-Matrix, NVIDIA and Innatera as limited product. A reader cannot tell whether the graphite items are products or limited products.
- Resolution: add one sentence: "'Stated as shipped' describes the evidence, not a class; such parts are limited products in the tables." Align the caption ("graphite: limited product stated as shipped by a vendor"). Move EnCharge to limited product, or remove "early access" from the definition; class Axelera and the two EuroHPC machines as demonstrator.

**S3. Rubric 16. SUBSTANTIVE (small). New unlabelled future statement.**
- Location: Photonics, Q.ANT paragraph: "a trade-press item quoted on the page says commercial systems are planned for the second half of 2027"; also Table 8.2 row.
- Problem: this future date came into the chapter in round 3 and has no *expected*, *speculation* or *observable* label in place and no row in Table 8.3, though the round 3 fix labelled the same kind of sentence for Chalmers, Lightmatter, Marvell and Euro-Q-Exa. The date is the one statement of when Q.ANT might be a product, and the chapter's "not stated as shipped" rests on it.
- Resolution: write "(*expected*, attributed to a trade-press item the vendor quotes, unconfirmed)" in place and add a Table 8.3 row. Basis: the quotation, the date of the item (25 November 2026), no vendor statement of the date found.

**C1. Rubric 6, 23. COSMETIC.** Summary, paragraph 2: "NVIDIA is the one vendor documenting volume" conflicts with Table 8.3 (no second operator's data, vendor-reported). Write "stating volume with named adopters".

**C2. Rubric 1. COSMETIC.** The research question asks what a European buyer can order today; the answer concedes that availability to a European buyer was not verified for any approach. This is honest and stated twice. Add to the Answer in brief that the question is answered for vendor statements and left open for European ordering.

**C3. Rubric 9, 25. COSMETIC.** Table 8.2 Q.ANT grade cell "E5; E4 (report)" and the text "vendor statements (E4)" for the tags; the ledger grades the tags E4 and the report E4. State which figure is E5.

**C4. Rubric 16. COSMETIC.** The counter-position quotes LRZ's "could be ready ... one or two development cycles" and the Obstacles paragraph calls IBM's 2029 date "a vendor expectation"; the labels are only in Table 8.3. Add *speculation* and *expected* in place.

**C5. Rubric 25. COSMETIC.** The Q.ANT paragraph reports the LRZ report's gains but not its conclusion that the results "support further investigation" for reduced-precision workloads. Add the clause so that the report is stated at its own strength.

## Whether a substantive objection or fact mismatch remains

Fact mismatch: none. Every ledger row C8A-62 to 65 and C8B-58 to 62, source 866, the Innatera (Delft), Q.ANT, Mythic, Chalmers, Marvell, Lightmatter, Euro-Q-Exa and SOL wording and the *AI Export Control* description agree with the live pages. The d-Matrix release could not be opened today (Cloudflare); its wording stands on round 3.

Substantive objection: yes, three remain (S1, S2, S3). Each is a local wording or classification fix; none contradicts a source or needs new evidence. After they are made, I find no further substantive objection under items 1 to 3, 8, 12, 13, 16 to 26. The chapter should not close on round 4 until they are fixed; a fifth pass need only check those three places.
