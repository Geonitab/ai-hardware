# Open issues, Chapter 23

Date: 2026-12-04. Drafted from `research/claims_23.md` and `research/claims_22.md` only.

## Ledger rows found inconsistent or needing a decision

1. **23A-05 (Llama 3 Table 5).** The row says the counts sum to 419. The nine categories listed in the row sum to 389 (148+72+54+35+32+19+17+6+6), so at least 30 interruptions sit in categories the row does not list. The chapter names only the four largest categories and the GPU-related total (268 = 148+72+19+17+6+6, 64.0 per cent of 419, derived). The printed percentage column is inconsistent with the counts, as the row says; the chapter uses counts and says so.
2. **23A-11, 23A-12, 23A-13 (Meta RSC).** The job-level figures and the cluster failure rates are on different bases: 7.9 hours for 1,024 GPUs (128 nodes) implies about 24 failures per 1,000 node-days, and 47.7 days for one node about 21, while the fitted projections (1.8 hours for 2,048 nodes; 0.23 hours for 16,384 nodes) imply about 6.5, and the cluster rates in 23A-13 are 2.5 to 17.5. The chapter does not convert between them and states that the bases differ. A reviewer should read the paper's model definition before any conversion is added.
3. **23C-16.** The abstract says below 7 per cent and the body below 9 per cent; the chapter gives both.
4. **23B-16 and the driver table.** The count of 5 CVEs for the January 2026 bulletin comes from source X8, which has no number in the range. The table cites 2330, 2331 and 2332 for "5, 15 and 114"; 2332 lists the bulletins and does not give counts. X8 needs a number or the "5" should be cited from it once numbered.
5. **23A-44.** The review does not name Virginia in the passages read; the chapter says only "Eastern Interconnection".
6. **Citation of the ledger's E-grades.** Superseded in round 2 (revision 2): 23C-16, 23C-17 and 23C-19 are graded E5 in the ledger and the chapter (preprints, no confirmed venue, no replication); the chapter grades nothing E1.

## Left out of the text, and why

- **Sources without a number in the range (overflow X1 to X8).** Not cited because the form `([N, Author, Year](29_references.md#source-N))` needs a number: X1 and X2 (NVIDIA location verification and "no kill switch"), X3 and X4 (Chip Security Act, committee press release and the MIT Technology Review account of 12 November 2026), X5 (EU ICT Supply Chain Toolbox, 13 February 2026; the text states only that no Article 22 assessment of accelerators was found in this research), X6 (ENISA, securing machine learning algorithms), X7 (NIS 2, cited as 2275 instead), X8 (see above). Integrators may assign numbers if the supply-chain paragraph is to carry location verification.
- **23B-45** (smuggling cases, justice.gov not opened) and any allegation without a primary source.
- **23B-28 GPUThor** is used only as a labelled secondary report; the paper was not read.
- **23B-31** (Binarly's claims on an earlier fix) and the CVSS differences between Supermicro and the press.
- **23C-15** (AWS Nitro Enclaves, not in the bibliography), **23C-20** (NVIDIA's 98 per cent Blackwell claim, unopened), **23C-25** (Intel and Google TDX reviews, source 2362 not cited), **23C-36** (AMD GPU confidential computing, search summaries only: stated as an open question), **23C-40** (Apple Private Cloud Compute, not in the bibliography).
- **23A-43** (Alibaba MLaaS trace, source 2320 not cited), **23A-46** secondary details of the NERC alert (deadline, registry threshold).
- **23D-30** (a further delegated act on Annex I reported as adopted on 14 September 2026, act not opened): the chapter says only that Annex I is replaced by delegated act at intervals and that a further update is expected. **23D-38 and 23D-39** (A100 life-cycle study and BLOOM, not in the bibliography). **23D-55 to 23D-57** (AWS reuse article, CoreWeave A100 contract reported in secondary press, a reported shareholder letter), **23D-25** "over 100,000 GPU-years" (search summary).
- **23D-20** Amazon's dollar effect and the attribution to AI and machine learning: returned by a page reader and flagged in the ledger for a re-check, so only the change from six to five years is in the text.
- **EDPS TechSonar (2369).** The text no longer cites it: the ledger flags the key sentence on side channels and sophisticated physical attacks as coming from a search snippet.

## Gaps stated in the text

- **AMD.** No AMD advisory was opened (the bulletin pages returned HTTP 503). The text states the gap and says nothing about AMD patch cadence. AMD confidential computing is stated as an open question (23C-36, U1).
- **Time-slicing and SR-IOV vGPU** documentation was not opened (23C U6): the ladder does not rank them.
- **NVIDIA local attestation** without NVIDIA's reference and revocation services (23C-09, U3): stated as not confirmed.
- **Google Cloud GA status** of confidential GPU virtual machines (23C-14, U2): stated as unverified.
- **No statement of volatility** for a data-centre accelerator, and no vendor document listing persistent state on a GPU baseboard, NIC or DPU. That NICs and DPUs hold persistent state is the book's inference and is labelled so.
- **ISO/IEC 30134-2** category definitions and the status of a newer edition (23A-49).
- **No fleet-independent GPU failure rate** and **no joules per token at the wall** under a published method for an operating fleet (23A-50): the researcher's finding from one pass, stated as such.
- **No inference-specific SDC rate.**

## Items for the integrators and the lead

1. **Working tree.** `docs/29_references.md` is modified in the working tree (the bibliography fragments of Chapters 22 and 23 are merged; `integrate_refs.py` reported "added 0 entries", so the merge was already there when I started). I did not restore it with `git checkout -- docs/29_references.md`, because it carries the other writer's work too. `docs/22_law_regulation_and_reporting.md` is modified by the Chapter 22 writer; `format_citations --fix` rewrote citation labels in it on my first run (labels only, derived from the bibliography). Check that file before committing.
2. **Sources in the bibliography that the chapter does not cite:** 2320, 2326, 2341, 2346, 2347, 2362, 2369 (and 2292). They fall out at `renumber_sources` unless another chapter cites them.
3. **Chapter length.** Prose is 6,878 words excluding citation labels, tables and code (7,404 with the labels counted as words); the engine's `analyze_chapter_lengths` counts everything including tables, code and the 105-entry Sources list and reports 12,545 words, which is its own 2x-mean check against stub chapters and not the brief's ceiling.
4. **Diagram.** `docs/images/diagram_23_operating_lifecycle.mmd` and `.png` are not made (graphic designer). Content wanted: a left-to-right flow of at most 12 boxes, labels of at most 7 words: Procure (vendor statements: support end date, bill of materials, volatility) , Accept (screen devices), Operate (metrics definition, goodput), Patch (evidence, management planes), Isolate (rung by tenant trust), Attest (decision rule), Refresh (retirement review), Sanitise (per component), Export check, Retire (registers, WEEE). The two test names T3 and T5 can appear as notes. The test `test_completeness` warns about the missing file.
5. **Profile extension.** The worked example adds a scenario to `docs/EXAMPLE_ORGANISATIONS.md` for Hansa Mutual (retirement of one tranche of the colocation estate in 2027, with record ids `RDR-HM-2301` and `TKL-HM-2301` in the chapter's own illustrative format) and a shared GPU service for Nordvik Region. Both are marked illustrative in the chapter; the profile needs the same sentence in the same change. No AIDR number was used, to avoid collision with other chapters.
6. **Pointers to be checked when the other chapters exist:** Chapter 2 (token ledger definition), Chapter 15 (the record), Chapters 16 and 19 (cooling, WUE), Chapter 18 (energy supply), Chapter 21 (depreciation economics), Chapter 22 (scope and dates of the laws), Chapter 24 (next chapter). Series pointers: *AI Export Control*, Chapters 6 and 8 (verified map).
7. **Facts to re-open at fact-check:** the CRA dates and Articles 13, 14, 69 and 71 (22D-31, 22D-33, 22D-34); the Ecodesign servers Annex II point 1.2 dates (22C-29); WEEE Art 13 and Art 2(4) (22C-37 to 22C-40); DORA Articles 8, 9, 28, 30 and the ESA list (23D-46 to 23D-54); the attribution of "out of scope" to Intel and AMD (23C-21, 23C-22); MLSys 2026 findings (23C-26); the 2025 filer lives (23D-17 to 23D-22).
8. **Heading and structure.** The chapter groups the usage-mode table, the practical guide, the worked example and the Nordvik-and-Hansa section under an H2 "From evidence to practice" so that the prescribed `###` headings stay at level three.

## Round 2 (revision after the critic, fact-check and IT-architect reports)

Resolved: ledger row 23A-05 corrected (nine listed rows sum to 389; the six GPU rows sum to 268; the source gives both 58.7 and 64.0 per cent and the chapter prints both); the January 2026 bulletin (X8) is now source 2326, the Commission toolbox (X5) 2346, The Register (X1) 2347, MIT Technology Review (X4) 2369 and the AWS reuse article 2320, each replacing an entry that no chapter cited (Wiz 2024, Caliptra, OCP S.A.F.E., EDPS TechSonar, Weng et al.); 2332 now points at the 2026 folder; WEEE Article 13 corrected in the chapter and in ledger row 22C-40; the Chapter 22 boundary names are used in the metrics block.

Still open:

1. **Intel and AMD scoping.** Superseded in revision 2: AMD's own bulletin AMD-SB-3024 is now cited (source 2397). For Intel the scoping of SGX and TDX is still stated only by the researchers; Intel's announcement of 28 October 2025 and its page on encrypted memory frameworks concern SGX and AES-XTS memory encryption and do not mention TDX, and no bibliography number was free for them.
2. **Cloud-sovereignty and EUCS status** are as of 3 November 2025 and 2026 guidance; re-check at print.
3. **Uncited by this chapter, still in the bibliography:** 2260, 2261 (ESPR Article 79 and the working plan, now left to Chapter 22), 2277 (Cybersäkerhetsförordning), 2293 (NIS 2 simplification procedure). They fall out at `renumber_sources` unless Chapter 22 or another chapter cites them. (Revision 2: the numbers 2337 and 2397, formerly BleepingComputer and the Microsoft water blog, are now Google Project Zero 2023 and AMD-SB-3024; the two old entries are removed.)
4. **Sources without a number:** X2 (NVIDIA blog on kill switches), X3 (House committee press release), X6 (ENISA), X7 (NIS 2 on EUR-Lex, cited through 2275). The chapter does not rely on them.
5. **Depreciation table.** The six-filer table is kept because Chapter 21 as it now stands does not hold it, although the Blueprint assigns the disclosed lives to Chapter 21. If Chapter 21 prints the table, remove it here.
6. **Export classification source.** 3A090 and 4A090 are described only through *AI Export Control*, Chapter 6; no external United States regulation source is in the bibliography (range full). The EU Annex I statement itself rests on the book's own text search of the consolidated Annex.
7. **Inference-fleet evidence.** No inference interruption or goodput figure was found. A later round could search operator papers on serving-fleet failures.
8. **Grades.** The ledger still grades the GPUThor secondary report E2 and the discoverers' write-ups E2 in some rows; the chapter applies the rule stated in Proposition 1 (press reports of a discoverer's claim E4). The ledger rows should be aligned at the next pass.
9. **Chapter 21 and 24 pointers** and the registration of RDR and DCGM-style identifiers in `docs/EXAMPLE_ORGANISATIONS.md` remain for the integrators.

## Round 3 (revision 2, after the second critic and fact-check)

Decisions the lead should confirm:

1. **Grades.** A benchmark preprint with no confirmed venue and no replication is graded E5 (Zhu et al., Wang et al.), as the lead directed; the rule in Proposition 1 now says so and states that nothing is graded E1. Hu et al. (Acme) and Gu et al. (H100 analysis) are also arXiv papers with unconfirmed venues and stay E2; apply E5 to them if the lead wants one rule for all preprints.
2. **Confidential-computing verdict.** One four-part test (adversary, platform and mode, overhead within a threshold the buyer sets in advance, verifier with an exit path); no source sets a threshold, and the chapter says so. The verdict is "defensible in production, not assured".
3. **Boundary vocabulary.** Chapter 23 now uses `it_at_ups`, `wall`, `meter` (Chapter 22), plus `gpu` and `system`, mapped explicitly to sit inside `it_at_ups`. Appendix A matches.
4. **Length.** Prose 6,996 words excluding citation labels, tables and code (7,233 with citation labels counted). The critic's independent count was higher; if the engine's counter disagrees, the first cuts are the six-filer table (when Chapter 21 holds it), the e-waste table, and the DORA paragraph.
5. **Chapter 21.** The six-filer depreciation table stays here until Chapter 21 is written; Chapter 21 must cite this table and not repeat it, or the table is removed here.
6. **Chapter 22 duplicate.** `docs/22_law_regulation_and_reporting.md` appears to contain repeated blocks (line 428 onward repeat lines 122 onward); this is the Chapter 22 writer's file and was not touched.
7. **Intel evidence.** No Intel document scoping TDX was found; Intel's 2025-10-28 announcement and encrypted-memory page could be added if a bibliography number is freed.
8. **AMD.** AMD-SB-3024 was opened this round (browser-like User-Agent, HTTP/1.1). AMD's bulletin index and advisory history remain unsurveyed; T5 stays open for AMD.
