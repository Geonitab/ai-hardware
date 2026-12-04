# Critic review, round 4 (closing): Chapter 11, Interconnect

Date: 2026-12-04. File: `docs/11_interconnect.md` after revision round 3. Standard: `research/QUALITY_RUBRIC.md`, brief in `WRITING_PLAN.md` 2.1. Chapter not edited. `bookengine` is not installed in this environment, so no command checks were run; YAML blocks parse, no em-dashes, diagram PNG post-dates the `.mmd`.

Verdict: 0 substantive, 5 cosmetic. CLOSEABLE.

## Part A. Round-3 substantive objections

- N1 (T0 verdict): resolved. 42 of 419 is stated as availability only in the utilisation section, the box and the Summary; efficiency and availability evidence are split; "specified at every generation read; whether they constrained the design is not tested" appears in box and Summary and agrees. Arithmetic (3 / 0.9 = 3.3; 42 / 419 = 10.0 per cent; 49 / 419 = 11.7) correct.
- N2 (copper): resolved. Proposition 7, the section heading and the "Copper reach" paragraph state use, no source-stated limit, the E5 unverified 20 kW remark, and Google TPU v4 optical scale-up; optics as next limit is labelled speculation.
- N3 (Ethernet negative claim): resolved by option 2. "One operator in the sources read" is used in box, proposition 6, body and Summary; the limit is stated in the chapter and recorded in `open_issues_11_writer.md` line 37 with the examples to verify. The claim is now a statement about the evidence read, not about the world, and the label (observable, parity not compared) follows from Llama 3.
- N4 (futures): resolved. AL144, Alice Recoque, BXI v3 and LUMI-AI are labelled *expected* with basis; the sovereignty inference carries "in my reading"; the Summary distinguishes systems in operation from planned ones.
- C1 to C8: resolved as logged.

## Part B. Fresh review

No new substantive objection. Checked: T0 and T5 verdicts follow from the evidence and are scoped (T0 partly tested, open; T5 dependency shown, risk not measured); the Summary adds no claim absent from the body; no term used in two senses (availability, efficiency, "open Ethernet scale-up", carriage, specification, displacement are defined once); the counter-position is stated at its best with five supports and five limits; Table 11.1, 11.4 and 11.5 arithmetic and the latency terms recompute (0.69 s phase-only against 0.79 s; 5.6 microseconds; 20.5 ms and 0.2 ms); the acceptance test's scope matches its Purpose and Summary; thresholds are marked as judgement.

## Cosmetic

C1. [21] The Summary states T5 as "shown, risk not measured" and T0 as "mixed, open"; item 21 prefers the words supported, weakened or open. Adding "open" to T5 would match.
C2. [17] Line 216 ("'Ethernet' and 'non-proprietary' are different properties") and the Mode 3 table row are the book's reading without the "my reading" marker; the table carries a general marker.
C3. [4] Table 11.1 marks the Rubin NVLink figure "preliminary"; Table 11.2 does not.
C4. [10] Sources 1120 (Rev. 2, mirror) and 1141, 1136, 1139, 1147 remain at access-limited verification, recorded in open issues; wording is hedged.
C5. [6] Figures 42 of 419 and 6.2 of 17.6 still recur in box, proposition 4, body and Summary; acceptable for an argument chapter.
