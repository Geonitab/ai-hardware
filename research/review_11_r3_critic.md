# Critic review, round 3: Chapter 11, Interconnect

Date: 2026-12-04. File reviewed: `docs/11_interconnect.md` after revision round 2. Standard: `research/QUALITY_RUBRIC.md` (30 items), Chapter 11 brief in `research/WRITING_PLAN.md` section 2.1. Evidence: `claims_11.md`, `bibliography_11.md`, `open_issues_11.md`, `open_issues_11_writer.md`, `review_11_r2_critic.md`, `revision_log_11_r2.md`. Chapter not edited. S = SUBSTANTIVE, C = COSMETIC.

Verdict: 4 substantive, 8 cosmetic. Not closeable until the four substantive items are resolved. The round-2 repairs hold; the four remaining items are one verdict that contradicts the body, one asserted limit that no source states, one negative claim a networking vendor would attack first, and unlabelled futures in the Europe section.

## Part A. Round-2 substantive objections: resolution check

- S1 (MegaScale ablation): resolved. Table 11.5 row and the utilisation section carry the ablation; arithmetic checked (47.7 + 5.6 + 6.2 + 1.7 + 1.1 + 3.0 = 65.3; total +17.6; 6.2 = 2.2 + 2.5 + 1.5). Ledger rows C11-E01 and E02 exist.
- S2 (T0 verdict): resolved in wording (generational datum 0.9, 1.8, 3 TB/s, 3.3 times, checked; present-limit part sent to Chapters 16 to 19). The replacement sentence creates new objection N1.
- S3 (Ethernet label): resolved for the labels (carriage observable; InfiniBand displacement speculation; "one operator" now agrees with the MLPerf text). The search-scope sentence leaves new objection N3.
- S4 (97 per cent): resolved; now in Table 11.5 with baseline, range and E4 (16.12 / 4.14 = 3.89, 97.3 per cent, checked).
- S5 (acceptance test scope): resolved; Purpose and Summary say the test measures the fabric against the contract.
- S6 ("no scale-up product found"): resolved; "open Ethernet scale-up" is defined once and used consistently; Tomahawk Ultra, Gaudi 3 and Helios are stated separately.
- S7 (optical scale-up): partly resolved; Google TPU v4 and the Google-side unknowns are now stated. The copper claim in proposition 7 is still asserted without a source that states it (N2).
- S8 (proposition 5): resolved; throughput against own earlier designs, link speed not tested.
- Cosmetics C1 to C9: resolved or cut as logged. Checked: diagram has 9 boxes, no LO to MM edge, PNG (20:49:25) post-dates the `.mmd` (20:49:08); all three YAML blocks parse; every cited ID is in the Sources list and the bibliography fragment and no Sources entry is uncited; no em-dashes; arithmetic in Tables 11.1, 11.4 and 11.5 and in the latency terms recomputed and correct.

## Part B. New objections

**N1. [Items 2, 17, 20, 21; SUBSTANTIVE] The T0 verdict contradicts the body and asserts a positive that nothing shows.**
Location: Summary paragraph 2 ("Against it, network faults were 42 of 419 unexpected interruptions"); box ("the fabric is a design constraint at every generation read"); Summary ("a design constraint at every generation read").
Problems. (a) The utilisation section states that "the interruption share is a statement about availability and does not test whether the fabric limits efficiency", yet the Summary lists the same 42 of 419 as evidence against the fabric being the binding constraint. A figure cannot be both not-a-test and counter-evidence. (b) The 42 includes 7 NIC interruptions that Meta categorises as Host, and the sentence sorts "for" and "against" by operator reports (HPN, enhanced ECMP) that compare a design with the operator's own earlier design and say nothing about whether the fabric hardware binds. (c) "A design constraint at every generation read" is the one positive T0 statement, and no row shows it: Table 11.2 lists specifications, and proposition 2 shows the volumes that fix where each parallelism lives, which holds for any fabric.
Remedy: in the Summary, move 42 of 419 out of "against" and say it bears on availability only; split the evidence into what bears on efficiency (MegaScale ablation, 97 per cent scaling, Llama 3 batch-size attribution) and what bears on availability; replace "design constraint at every generation read" with what is shown ("scale-up bandwidth and domain size are specified at every generation read, and proposition 2 fixes where each parallelism can live; whether they constrained the design is not tested"). Make the box and the Summary say the same.

**N2. [Items 8, 16, 17; SUBSTANTIVE] "Copper bounds rack-scale NVLink domains" is not supported by any source read.**
Location: proposition 7; section "Optics and the limit of copper" (heading and l.233); Summary does not repeat it.
Problem. The evidence is NVIDIA's "for operational simplicity" (a design reason, not a limit), a 20 kW transceiver remark of E5 that the chapter itself says is unverified, and the UALink 1.0 copper reach of "a few metres" (a specification of a different fabric). The chapter then states "no vendor states a copper reach in metres", yet the proposition and heading assert a bound ("limit of copper", "bounds"). The step from "NVIDIA chose copper in a rack" to "copper bounds the domain" does not follow from the evidence given.
Remedy: restate proposition 7 and the heading as "Copper is used inside rack-scale NVLink and UALink 1.0 domains; no source read states a copper limit on domain size; the one quantitative argument for copper is unverified (E5); optical scale-up is deployed at Google (TPU v4, E4)". Keep "optics as the next binding limit" as speculation.

**N3. [Items 3, 8, 12; SUBSTANTIVE] The strongest scale-out Ethernet counter-evidence is not weighed, and the negative claim is unfalsifiable as written.**
Location: l.220 ("The sources searched hold no other operator's report of a very large Ethernet training cluster"); proposition 6 and Summary (Ethernet carriage "at one operator").
Problem. A networking-vendor reviewer will raise first the other very large Ethernet-based training clusters that operators and NVIDIA have announced (for example, to my knowledge, NVIDIA's October 2024 announcement that xAI's Colossus runs on Spectrum-X Ethernet, and Oracle and Meta cluster statements). I could not verify these in this review and they are not in the bibliography, so I do not assert them; but a negative claim limited to "the sources searched" with no record of what was searched is not a limit a thesis examiner can test. "Observable at one operator" may be an under-count, and Table 11.6's Spectrum-X claim of 1.6 times is the only related item.
Remedy: either search for and verify operator or vendor reports of 10,000-plus-accelerator Ethernet training clusters (E4 at best, as vendor statements) and add them to proposition 6's support list with their limits, or state in the chapter and in `open_issues_11.md` the exact search terms and dates used and drop "one operator" in the box and Summary in favour of "one operator in the sources read".

**N4. [Items 16, 17; SUBSTANTIVE] Unlabelled future statements and an unlabelled own conclusion in the Europe section; the Summary contradicts the body on which European systems run which fabric.**
Location: Table 11.2 Alibaba row ("Planned; compatibility testing next"); Europe section ("Alice Recoque ... is to use a Bull BXI v3 interconnect"; "v3 is the planned successor"); l.256 ("so plural sources are not sovereign diversification"); Summary paragraph 3 ("the European systems named run NVIDIA InfiniBand or HPE Slingshot").
Problems. (a) The AL144 plan, the Alice Recoque interconnect and the BXI v3 successor are statements about the future with no *observable* / *expected* / *speculation* label or named basis (the basis is EuroHPC's contract and the NET4EXA preprint, both stated, but not labelled; LUMI-AI is labelled, so the treatment is inconsistent). (b) "Plural sources are not sovereign diversification" is the book's conclusion, stated in a body section without the "my reading" marker the chapter uses elsewhere. (c) The Summary says the European systems named run InfiniBand or Slingshot, but the body names Alice Recoque (BXI v3, planned) and LUMI-AI (BXI complement, expected 2027) as European-interconnect systems; the Summary omits them while also calling BXI the only European product-level interconnect.
Remedy: label the three futures *expected* on the named instrument or document; prefix l.256's inference with "my reading" or move it to the Summary; in the Summary say "the European systems in operation named run ...; two planned systems name BXI".

## Cosmetic

C1. [6] The same figures (42 of 419, 6.2 of 17.6, 6 to 18, 3.3 times) appear in the opening paragraph, box, propositions, body, diagram and Summary. Cut the generational figures from the opening paragraph (they belong to the Summary and Table 11.2) to shorten the dense first paragraph.
C2. [26] The MegaScale ablation's 3.0 points from the larger batch is, by the chapter's own account of Llama 3, also a communication-ratio effect; "6.2 of 17.6" therefore understates the communication-related share. Add one clause in the utilisation section.
C3. [1, 4] The brief asked for an all-reduce example "on two fabrics"; the example compares the NVLink and InfiniBand tiers of one cluster. The chapter says the 1.55 is not the cost of leaving the domain; add one sentence that no Ethernet-against-InfiniBand all-reduce comparison on the same stated gradient was found.
C4. [10] Source 1120 cites Gaudi 3 V1 Rev. 2 from a mirror while Intel's own copy is Rev. 3 (open issue recorded). Re-read the networking section of Rev. 3 and re-cite, or state "Rev. 2, mirror" in the Sources entry.
C5. [4, 23] "Bull's BXI is the only European product-level interconnect" mixes v2 (Top500 2021, 100 Gb/s) with v3 (planned, FPGA NIC). Say "BXI v2 is the only one in the evidence with a deployment record; v3 is planned".
C6. [23] Proposition 4 and the box write "network faults ... 42 of 419"; 7 of the 42 are NIC interruptions that Meta categorises as Host. Write "network switch, cable and NIC interruptions".
C7. [2] T5 is described as "supported as to the dependency"; what is shown is that the dependency exists, not that it is a risk (the chapter says no effect was measured). Write "the dependency is shown; its risk is not measured".
C8. [26] Appendix YAML `all-to-all pass: 0.80 * supplier demonstrated figure` and the 5-minute recovery are labelled judgement in the prose but not in the YAML comments (only the recovery has one); add the same comment to the spread, concurrent-job and all-to-all lines.

## Closing note

Stop rule: not met on (a), because N1 to N4 are substantive. All four are repairable by rewording, one added search (N3) and relabelling; none needs new arithmetic.
