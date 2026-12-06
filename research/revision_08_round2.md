# Revision, Chapter 8, round 2

Date: 2026-12-04. Inputs: `critic_08_round2.md`, `factcheck_08_round2.md`. Prose: 5,288 words without citations, 5,498 with (round 1: 5,143 and 5,363). Checks run: `integrate_refs.py`, `format_citations --check` (0 problems), `audit_references`, `validate_diagram_readability`, `bookengine test -q` (3 failures, all in other chapters or engine fixtures: stub chapters below minimum length, LaTeX caption test; none concerns Chapter 8). `docs/29_references.md` restored.

## Critic objections

| # | Verdict | What was done |
|---|---|---|
| 1 | fixed | "Offered" is defined (dated vendor statement of general availability or volume; evaluation kit, early access or pilot excluded). Mythic (evaluation kit) and Q.ANT (pilot for selected participants) fall outside and are named in the answer and Summary. Answer and Summary say availability to a European buyer was not verified and that none reaches product. |
| 2 | fixed | "Matter" is defined as eligibility for a purchase case under the practical-guide rule. New Table 8.4 gives thresholds M0 to M5 (model class, factor of two in joules per token, orderable by 2028-12-31, interoperability, many-tile accuracy, cooling inside the boundary, IBM roadmap plus end-to-end estimate) as assumptions of the book. The reasons for the thresholds are in the Summary only. |
| 3 | fixed | Present vendor claims are *observable*, "vendor-reported", never *expected*; definitions restated and the series departure removed. Row 2 split into Broadcom (observable, trade press), Lightmatter (*expected*, 2027) and Marvell (*expected*, fiscal 2028, later than 2027); neither shown to be a switch. Row 3 (Corsair, summer 2026) is observable, vendor-reported, unconfirmed. |
| 4 | fixed | W-05 now E4 (NorthPole, Innatera; Hala Point specification E3); W-03 now E2 (830, 832 added) with the offered product E5 noted; field comment defines the grade as that of a figure in Tables 8.1 and 8.2. Appendix A.8.1 matches. |
| 5 | fixed | T5 graded "consistent, not tested"; the Summary says concentration among stated volumes is the premise, not evidence, and states the interoperability condition. d-Matrix volume statement included. |
| 6 | fixed | "Ledger" now means the token ledger only; the other uses became "the sources read". |
| 7 | fixed | T3 dropped from the opening and the Summary. The opening now says the chapter bears on T1 and T5 and that the Summary records whether the sources test either. |
| 8 | fixed | 9 million weights marked A5, derived (45 million / 5), with the uneven spread noted; code prints `4 * layers * width * ctx` unscaled (2.147e+10); "floor, at the best chip's efficiency". Appendix updated. |
| 9 | fixed | "At one 2023 research chip's device density"; device density named as the untested variable; hybrid and static weights conceded. |
| 10 | fixed | LRZ's own total of 4 Gop/s (with its misprint) used; comparison given as "tens of thousands of times", the book's own and indicative. |
| 11 | fixed | Euro-Q-Exa and SOL row graded E5 (public-body press release). |
| 12 | fixed | Citation 835 moved to Table 8.4, against the redesigned-model clause. |
| 13 | fixed | "In the book's view" added to the two sentences. |
| 14 | fixed | Summary sentence reworded; opening says "targets". |

## Fact-check rows

| Row | Verdict | What was done |
|---|---|---|
| R02 Mythic | fixed | Alt text quoted exactly in Table 8.1, evaluation kit added; ledger C8A-58. |
| R17 | fixed | Proposition 5 rewritten (university authors, one patent declaration, cloud-oriented heterogeneous systems with large vector inputs). |
| R22 | fixed | 9.475% given with 9.258% after weight expansion (2.9 to 3.1 devices per weight); C8A-59. |
| R23 | fixed | "programmed before inference begins"; C8A-60. |
| R24 | fixed | A5, derived, not the paper's; C8A-61. |
| R26 | fixed | 24 s dropped; Gimlet's 2 to 5 times (up to 10 times) at equal energy, measured and modelled data; new source 826 and bibliography entry; C8A-55 to C8A-57. |
| R27 | fixed | LRZ's 50 to 84 percent and 350 to 420 W reported without workload or boundary; C8B-54, C8B-55. |
| R28 | fixed | LRZ's 4 Gop/s used; C8B-56. |
| R29 | fixed | "Announced 2026-11-09, beginning November 2026"; C8B-57. |
| R06 | fixed | "in early results" removed. |
| R12 | fixed | "data-centre totals". |
| R15, R18 | conceded | MLPerf Tiny results sheet and the Nature Photonics body remain unread; the chapter says so and uses the abstract only. |
| R08, R19 optional additions | rejected | Left out for length; the three dates and the unconfirmed state are already stated. |
| other rows | MATCH | No change. |
