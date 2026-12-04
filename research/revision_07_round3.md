# Revision, Chapter 7, round 3

Date: 2026-12-04. Chapter: `docs/07_cpus_npus_and_the_edge.md`. Prose 6,395 words by the critic's method (excludes tables, code, citations and Sources; includes headings and captions; the same script gives 6,452 for the round-2 text). Checks run in a throwaway copy (`integrate_refs.py` applied there only; the real `docs/29_references.md` was not touched; I did run two read-only git commands before noting the no-git rule, nothing was changed by them): `bookengine test -q` 262 passed, 3 failed, the same three as in round 2 and outside this chapter (stub chapters below minimum length and paragraph count; a LaTeX figure test); `format_citations --check` 0 problems; `audit_references` 0 malformed, 0 missing anchors; `check_doc_numbering` passed; `validate_diagram_readability` all four readable; YAML parses (43 lines); the 71 Sources entries equal the 71 cited numbers. Figure 7.1 re-rendered in the copy with `check_mermaid_diagrams --write-missing` and copied back.

## Corrections to the round-2 log

- Round 2 said the fact-check's A4 wording ("among the rows read") was applied. It was not. It is now ("Among the GPU rows read").
- Round 2 said the critic's Article 2(2) wording "does not match the consolidated text". It does match; the chapter's did not. The consolidated text (`02024R1689-20260727.eng.xhtml`, marker M1) reads "only Article 6(1), Article 60a and Articles 102 to 112 shall apply. Articles 57, 58 and 59 shall apply only in so far as ...". (`fetch_eu_law get 32024R1689 --article 2` returns the as-adopted text, which is what misled round 2.)
- Round 2 said N4 (bibliography 779 wording) was applied. It was not; done now.

## Specific instructions

| # | Action |
|---|---|
| 1 | Article 2(2) restated from the consolidated text in the paragraph, Table 7.2 and ledger 7R-20 (both wordings recorded there). Article 60a named (real-world testing outside sandboxes). Article 6(1a) and (1b) stated in one clause, 6(1c) in the Table 7.2 provision column and ledger. Machinery row: Article 8 as amended by Regulation 2026/1744 Article 3(1) verified in `32026R1744.eng.xhtml` ("shall apply by 2 August 2028"), cited to source 762, in the paragraph and Table 7.2. Mobileye removed from the vehicle sentence (uncited). |
| 2 | "Audited" removed from the chapter except in the grade rule's own sentence (MLCommons audits at most two submissions per round, only Available closed-division ones; nothing in the file shows which rows were audited). Rule restated: published closed-division Available row by an independent party E1; vendor's own E4; other class E2. H200 rdi row now E2; OEM CPU rows E1 with "on Intel's software" in the cell and a conditional sentence; Atlas and GB10 and RTX PRO rows E1 on the rule, Thor E4. Applied in Answer, Proposition 2, headings, Tables 7.1 and 7.3, W5, retrieval, Summary, ledger 7R-23. |
| 3 | "About 15 per cent" (15.4 in the table) in Answer, Proposition 2, Summary; "about 25" for Offline. |
| 4 | Apple: "after its optimisations (2-bit quantisation-aware training, 4-bit embeddings and recovery adapters)"; ASTC dropped; ledger 7B-26 and 7R-29. |
| 5 | RAG-DB: "the file's notes give the collection as 2,515 Wikipedia pages, and what one sample is was not found"; ledger 7R-14. |
| 6 | "Throughputs of a desktop system and a server" for the GB10 and RTX PRO rows. |
| 7 | Bibliography 713 and 779 descriptions and the chapter's Sources entries corrected; ledger 7R-10 corrected. iPhone 14 on 17 configurations, Pixel 8 on 18 (text, ledger 7R-26). Rule 11 monitoring limb stated in the MDR paragraph and marked not applied (7R-24). |
| 8 | Answer in brief now carries the energy limb and matches the Summary. Summary T2: the host CPU is a hypothesis (Chung et al. alone measure time to first token; Meng et al. show PCIe-limited offload; neither gives host-CPU joules or tokens); Proposition 1 and the host-CPU section say the same. Summary T1 now "open", with the reason (no cost or energy per token for any CPU row). |
| 9 | "Google's routing" and the Mode 0 claim now rest on source 787 (Android documentation; restored from `work_07/bibliography_7E.md`, ledger 7E-33, 7R-28); Phi Silica and Apple removed from that claim; source 784 not used (Microsoft authors). Energy leg: stated at its best (no network, no idle server, offline), said to have no evidence in the sources opened, answered with Guégain and Coignion (about 3 times in energy; 5 to 7 times CO2e under their allocation; 84 to 90 per cent embodied carbon) and conceded against a batched server. "Embodied carbon is sunk" replaced by the book's allocation choice against the study's. |
| 10 | Figure 7.1 rebuilt: a load that fails fit or quality and is bound by an offline or on-site duty goes to "Edge or on-site", otherwise to "Near-data or cascade"; residency alone is not a device test (a near-data server meets it); D is "Offline or on-site data?". Caption and YAML R3 (`offline_or_on_site_duty_applies`, `decided_by` on_site_duty) and the Nordvik sentence changed to match. Labels were shortened to keep the PNG under 1,800 px (now 1,708 wide). |
| 11 | "Among the GPU rows read"; the 27 and 42 per cent are stated as Intel's CPU row against Intel's B70 row. The sorted-CSV scan was not done (the CSV is not in the repository). |
| 12 | MLPerf v6.1 publication date (about 16 September 2026, ledger 7A-26) and the master-branch note added; Table 7.3 Orin and Hailo years "not established (no date on the page cited)", Grace "not established", DRIVE Thor target worded as past; "laptops of 16 GB, which is why such models ship" replaced by an assumed 16 GB laptop; "largest module listed"; Mobileye removed; "Reading the comparison" cut to the points not in the Answer or table; the CRA application-date sentence replaced by a pointer to Table 7.2; a Chapter 22 pointer sentence removed; reader action (three items) in the Summary; one sentence for employee representatives, sourced only from the chapter's GDPR reading (Articles 4(7) and 32). Atlas rows described and graded. Ledger rows for the edge category (eight-GPU Lambda row) and Atlas added (7R-30). |

## Cuts to meet the 6,400-word ceiling

Round 3 additions took the text to about 6,900. To return below 6,400 without losing a finding, five sources that carried only a supporting sentence were dropped and removed from the Sources list and `bibliography_07.md` (renumbered 1 to 71): 708 (GH200 offload blog), 710 (AMX brief), 746 (Renesas V4H ASIL wording), 783 (Ehsani et al.), 792 (IDC forecast). Their lines are recorded in `open_issues_07.md`. The Intel "only standalone server CPU" quotation, the Cisco scaling remark, the Tiny example boundary sentence and several parentheticals were also cut.

## Not done, and why

- The 4 unverifiable items stay hedged (negative searches; the "rdi" expansion is now "named in the rules text").
- OEM E1 versus Intel software remains a decision for Chapter 2 (open_issues).
- Cai et al. possibly published in Proc. ACM Meas. Anal. Comput. Syst. 10(3); not verified here, bibliography unchanged.
