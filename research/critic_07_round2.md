# Critic, Chapter 7, round 2

Chapter: `docs/07_cpus_npus_and_the_edge.md` (prose 6,992 words by my count, excluding code, tables, citations and Sources; the round-1 draft was 6,855). Date of review: 2026-12-04. Checked against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN 0.1, 1, 1.1 and brief 2.1, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`. The round-1 files were read first and each round-1 objection was re-tested against the text, not the revision log.

Independent checks made this round: the MLPerf Inference v6.1 `summary.csv` was fetched again (492 rows) and every row of Table 7.1, the nine CPU-only Llama 3.1 8B rows, the 33 CPU-only rows and the 24 edge rows were recomputed; the AI Act (consolidated 2026-07-27), Machinery Regulation, CRA and MDR texts were read from the cached Cellar files in `data/law/`; arXiv 2609.11940 was re-opened. `bookengine` is not installed in this session, so `bookengine test -q` was not run.

## A. Status of the 32 round-1 objections (tested against the text)

| R1 | Status | Note |
|---|---|---|
| 1 cost limb | Resolved | Question and Answer say no cost per token exists. New problem: the question asks for W2 to W5 and the answer never addresses W5 (objection 2 below). |
| 2 Proposition 2 | Resolved | Restated; concurrency given (but see objection 20). |
| 3 bandwidth regime | Partly | Body now correct (batch-1 ceiling 211 tokens/s; 9.1 and 15.3 TB/s needed). The Answer in brief still says "through batching and not memory bandwidth", which the body says the sources cannot separate (objection 6). |
| 4 E1 grade, other rows | Partly | Rows and grade-rule paragraph added; the rule contradicts the plan (objection 5). |
| 5 four-GPU framing | Partly | "Workstation-class" gone; "smallest GPU node" is now wrong and Server and Offline are mixed in the headline range (objections 1, 3). |
| 6 ceiling reported as observation | Partly | Worded as a bound; the "about a quarter measured" figure rests on two unsourced inputs (objection 7). |
| 7 NPU studies | Resolved | Cai's prefill finding reported, disagreement stated. New: "no E1 NPU ranking exists" (objection 9). |
| 8 theses | Resolved | T1, T2 named, T0 illustrated, T3 untested. Summary overclaims T2 (objection 14). |
| 9 counter-position | Mostly | Five legs, each answered, "edge" defined. Definition is self-contradictory (objection 12); trajectory leg answered one-sidedly (objection 17). |
| 10 Proposition 5 | Mostly | Hedged "in one preprint"; Proposition 5 still says "came from pooling" (objection 21). |
| 11 "only" claims | Resolved | Now "among benchmarks opened". |
| 12 scope | Mostly | Scope paragraph added; it omits the vehicle legal route, the "embed" half of W4 and the LLM-only basis of the NPU verdict (objections 2, 8, 9). |
| 13 Proposition 4 | Resolved | |
| 14 repetition, length | Not resolved | Prose is 137 words longer than the draft the critic flagged; Omnibus and CRA mechanics remain (objection 18). |
| 15 Nordvik placement | Resolved | Sensitivity table, `undecided`. New: the record does not implement Figure 7.1 (objection 13). |
| 16 legal | Partly | Provider and deployer used, buyer paragraph, RED exemption, road machine added. MDR Annex VIII Rule 11 still "not read" although it is in `data/law/32017R0745.eng.xhtml` (objection 10). |
| 17 GDPR Article 25 | Resolved | |
| 18 labels | Partly | Dates labelled. Two label faults remain (objection 15). |
| 19 "idle" | Resolved | |
| 20 modes table 3, 5 | Resolved | Mode 2 now overclaims (objection 9). |
| 21 absence claim | Resolved | Scope stated; see objection 17 for the best-known counter-example. |
| 22 identifiers, Machinery date | Resolved | arXiv page states 10 July 2026 for 2609.11940 (checked); Machinery Article 54 reads "It shall apply from 14 January 2027" (checked in the cached text). |
| 23 first person | Resolved | |
| 24 metaphors | Resolved | |
| 25 terms | Partly | "The one energy measurement" survives in the Summary (objection 14). |
| 26 table gaps | Partly | Years still blank for Orin, Hailo-10H, Grace (objection 24). |
| 27 structure | Resolved | |
| 28 front matter | Resolved | |
| 29 Figure 7.1 | Resolved | 9 boxes, quality and cascade in; see objection 13 for the YAML. |
| 30 forecast dates | Resolved | |
| 31 "about 870" | Resolved | Table 7.4 recomputed, all nine cells correct. |
| 32 wording | Resolved | |

The revision log (`revision_07_round1.md`) is not reliable on one point: it says Apple's 64.4 MMLU was qualified "after its optimisations"; the text has no such qualification (objection 17).

## B. New and remaining objections, ranked by severity

### Substantive

**1. Item 25 (like with like). SUBSTANTIVE. The headline latency-constrained range mixes Server and Offline, and "smallest GPU node" is false.**
Location: Answer in brief ("met a stated latency constraint ... at about 6 to 25 per cent of a single-GPU H200 or B300 row and 27 to 42 per cent of the smallest GPU node"); Summary; Table 7.1.
Problem: Offline has no latency constraint. Server shares are 15 (H200) and 5.6 (B300) per cent, so the latency-constrained range is about 6 to 15; the 25 is Offline (H200 7,796.59). The same slip applies to 27 to 42 (27 is Server, 42 is Offline). Four Arc Pro B70 cards is not the "smallest" node: the file holds two one-GPU nodes (H200, B300). It is the slowest GPU node, and it is slower than one H200 (4,173 against 7,377 Server). The plural "CPU-only nodes ... at about 6 to 25 per cent" also applies the percentages of Intel's best row to all nine.
Resolve: give Server and Offline separately ("6 to 15 per cent in Server, 9 to 25 in Offline"); "slowest GPU node in the file"; say the percentages are Intel's row.

**2. Items 1, 5, 21. SUBSTANTIVE. The research question asks about W2 to W5; the answer says nothing about W5, and audited edge rows already opened are unused.**
Location: research-question box, Answer in brief, "Memory, power and safety" paragraphs, MLPerf edge sentence.
Problem: W5 content is peak specifications, vendor safety wording and legal route; no perception workload is measured and the answer does not say so. The v6.1 file the chapter opened holds 24 edge rows, all `available`, with throughput or latency results: YOLO (yolo-95) on a Dell GB10 at 78.7 samples/s Offline and 13.9 ms single-stream, on an RTX PRO 4500 at 146.2 samples/s (fp32); Whisper on 4 and 5 RTX PRO 4500; a 27B-parameter LLM single-stream on the Jetson AGX Thor developer kit (1,466 ms, fp4), DGX Spark (3,808 ms) and Strix Halo (7,059 ms). The chapter reports only "power field false". The Thor row is the nearest audited test of the chapter's own memory-fit and bandwidth-ceiling arithmetic (273 GB/s, 27B at 4 bits is about 13.5 GB). Separately, W4 "Retrieve and embed" is treated only as nearest-neighbour search; embedding-model inference on CPU or NPU is not mentioned and the Scope paragraph does not list it.
Resolve: add one sentence to the Answer in brief ("for W5 no measured perception result at module level is used here" or use the rows, with the rules page for output length); use the Thor row against the derived ceiling or say why not; add embedding to Scope.

**3. Items 25, 9. SUBSTANTIVE. Comparator rows differ in precision and availability, and the table does not say so.**
Location: Table 7.1, the MLPerf paragraphs.
Problem: from the CSV: the H200 row is availability `rdi` (not commercially available), one submitter (an individual), fp8 static per-tensor PTQ; the B300 rows are fp4; the eight-GPU MI355X rows fp8; the CPU rows INT8. The text gives "INT8" for Intel only and "different submitters and software". Plan 1.1(2) and (3): availability and precision must be stated, or the non-comparability said. The closed division's common accuracy target is the reason mixed precisions are admissible, and the text does not give it. GPU rows also exist in the stricter Interactive scenario (for example eight B300, 129,168 tokens/s); no CPU-only row exists in it, so the CPU result is at the looser of two latency tiers in the same file.
Resolve: add Availability and Precision columns, mark the H200 row as RDI, state the accuracy target, and add one sentence that no CPU-only row appears in the Interactive scenario.

**4. Item 18. SUBSTANTIVE. Table 7.3 contradicts the text on the AI Act route, and vehicles have no route at all.**
Location: Table 7.3 AI Act row ("high-risk only through Annex I and third-party assessment" beside "2 Dec 2027 (Annex III)"); Proposition 7; opening paragraph ("perception hardware in vehicles").
Problem: high-risk status also arises under Article 6(2) and Annex III, which the row's own date column and the Summary's "2 December 2027 for Annex III systems" assume; the chapter never says which edge hardware falls there (for example safety components in critical infrastructure and road traffic, biometrics). Proposition 7, "the sector instrument sets the route", is wrong for Annex III. For vehicles, Annex I Section B lists Regulation (EU) 2018/858 and 2019/2144, and Article 2(2) (checked in the consolidated text) limits the Act for such systems to Article 6(1), 60a and 102 to 112, with the requirements entering through the type-approval acts; the chapter cites 2019/2144 only as a CRA exclusion and names DRIVE Thor, R-Car and Mobileye. Round-1 `open_issues_07.md` records the vehicle route as unverified; the text does not say the gap exists. Article 25(3), which makes the product manufacturer the provider for Annex I Section A safety components, is the specific provision and is not cited.
Resolve: correct the row and Proposition 7 ("through Annex I with third-party assessment, or through Annex III by use case"); add two sentences on Article 2(2) and Section B for vehicles, or list "vehicle type-approval route" in Scope; cite Article 25(3).

**5. Items 9, 25, 2 (grading). SUBSTANTIVE. The E1 grade for a vendor-submitted row redefines the book's grading, and replication is not independence.**
Location: "Grade rule" paragraph, Table 7.2 (Xeon row, MLPerf Tiny row), Summary "E1 rows, vendor-submitted".
Problem: WRITING_PLAN 0.1 defines E1 as measured by a party independent of the vendor and 1.1(4) makes a vendor-run benchmark E4, never carrying a conclusion alone. The chapter keeps E1 and says no conclusion rests on that row alone, but Answer in brief, Proposition 2 and the Summary rest on it; the "replication" by Supermicro, Dell, Cisco, QCT, Red Hat and Oracle is on Intel's software and the same Intel CPU family, so it shows reproducibility, not independence. Chapter 2 owns the grades and the paragraph redefines them locally. MLPerf Tiny's 22.2 microjoules is likewise graded E1 with "boundary not stated" and one chip-vendor submitter.
Resolve: either grade these rows E4 with "audited round" in the limitation, or record a decision for Chapter 2 that audited vendor-submitted rows are E1 and cite it; say "reproduced on one software stack", not "replicates across submitters".

**6. Items 2, 8, 26. SUBSTANTIVE. "Through batching and not memory bandwidth" is asserted in the Answer in brief and not shown in the body.**
Location: Answer in brief; Proposition 2 ("by batching"); Summary ("by batching").
Problem: the body shows only that the batch-1 formula is exceeded 5.4 and 9.1 times and then says "arithmetic, KV-cache traffic and scheduling enter, and the sources opened do not separate them". Excluding bandwidth is therefore a stronger claim than the body supports. The 211 tokens/s ceiling also assumes MRDIMM-8800 in the submitted system; the file's Dell row is `16x64GB (6400 MT/s)`, and the Intel row's memory population was not read. At 6400 MT/s the ceiling for two sockets is 154 tokens/s and the multiples 7.4 and 12.5 (this strengthens the batching point but the input is unstated).
Resolve: write "which requires batching" in the Answer; state the memory configuration read or "assumed fitted"; optionally bound prefill arithmetic with the rules page's dataset statistics against the 524 TOPS peak (objection 26).

**7. Items 21, 26, 8. SUBSTANTIVE. The "about a quarter of the bound, 0.3 per cent of the peak" figure in the Answer and Summary rests on two unsourced inputs.**
Location: Answer in brief; TOPS paragraph; worked example; Summary.
Problem: the 26 per cent is 14.19 divided by 54, where 54 = 135 GB/s (the 8-core X1-26 brief; the X1E80100 bandwidth was "not read") divided by 2.5 GB (assumed weights, "not from the paper"). The chapter itself says the paths used different quantisations. At 4 GB of weights (8-bit) the figure is 14.19 / 33.75 = 42 per cent; the 0.3 per cent of peak then also moves (0.25 per cent against 0.6 per cent bound). The Answer and Summary carry no assumption and no range. The NPU also shares LPDDR bandwidth with the CPU and GPU, so the share of the NPU-accessible ceiling is higher.
Resolve: give "26 to 42 per cent for 4.5 to 8 bits per weight, with an assumed 135 GB/s" in the Answer, or drop it from the Answer and Summary and keep it in the worked example only.

**8. Item 3 (strongest counter-position, vendor first objection). SUBSTANTIVE. The NPU verdict rests on LLM decode and prefill only.**
Location: TOPS section; Answer in brief; Proposition 3; Table 7.2.
Problem: NPUs are marketed for always-on and perception tasks (camera, speech, background processing) where energy per task, not tokens per second, is the claim. The chapter tests NPUs on LLM decode and on one RAG query and concludes "TOPS ... open". An NPU vendor will say the batch-1 decode bound picks the workload least suited to an NPU. The Answer does not say the verdict is for LLM inference.
Resolve: say "for LLM prefill and decode" in Proposition 3, Answer and Summary; add a sentence that no perception-on-NPU measurement was opened (the v6.1 edge YOLO rows are GPU, objection 2).

**9. Items 8, 20, 23. SUBSTANTIVE. "No E1 NPU ranking exists" is derived from not being able to read the results page, and Mode 2 overstates.**
Location: end of the NPU paragraph ("No result tables ... were found in the pages that could be read, so there is no E1 NPU ranking"); Summary ("no independent ranking exists"); Mode 2 row ("NPU benefit is unproven by independent results").
Problem: the first clause is a limit of the reading tool (the fact-check recorded that the results view is interactive), the second is stated as a fact about the world. MLPerf Client publishes NPU paths for AMD, Intel and Qualcomm (source 731), so results are likely to exist. Mode 2 contradicts the body: Cheng and Lai (E2, independent of the vendor, mains-measured) show a 1.7 times decode and 4 times query-energy advantage for the NPU on a laptop, and Cai reports NPUs best at prefill; the body says "split".
Resolve: "no MLPerf Client results table could be read; whether an audited NPU ranking exists is not established here"; Mode 2: "independent results are split".

**10. Item 18. SUBSTANTIVE. The one medical example leaves the AI Act route undecided although the deciding text is in the repository.**
Location: legal section, MDR paragraph; Nordvik paragraph.
Problem: "depends on the MDR classification rules (Annex VIII), which were not read". Annex VIII Rule 11 is in `data/law/32017R0745.eng.xhtml`: software providing information used for diagnostic or therapeutic decisions is class IIa at least (IIb or III where the consequence is serious deterioration or death). Class IIa and above require a notified body under the MDR, which is the Article 6(1) condition; the chapter can state the route for diagnostic imaging software and leave only class I software open. Round-1 objection 16(c) asked for this. A regulator reads Rule 11 first.
Resolve: read Rule 11 and the conformity-assessment article (verify the article number with `fetch_eu_law` before citing), state the result in two sentences, add Annex VIII and the article to Table 7.3.

**11. Items 16, 18, 23. SUBSTANTIVE. Nordvik "carries Article 26 duties" is in the present tense; the chapter's own table says they apply later.**
Location: Nordvik paragraph; buyer paragraph.
Problem: by Table 7.3 the high-risk obligations apply from 2 December 2027 (Annex III) or 2 August 2028 (Annex I; medical devices are Annex I Section A). The profile's own words ("deployer of vendor high-risk systems with Article 26 and 27(1) duties") are series common ground, but the narrative is set from December 2026 to end 2027. The road-maintenance machine is described in the profile as "automated"; nothing says it has a machine-learning safety function, so the Article 25(2) question applies only if it does.
Resolve: "will carry Article 26 duties from the applicable date (*expected*)"; "if the machine's safety function uses machine learning".

**12. Item 23. SUBSTANTIVE. "Edge" is defined as three cases, one of which is excluded.**
Location: Scope paragraph ("three cases ... a regional platform near the data, counted here as the pooled server side"); Figure 7.1; MLPerf "edge" rows; Proposition 5.
Problem: the definition says edge covers three cases and then counts the third as the server side, so edge has two cases and the word is also used for MLPerf's "edge" system type (which includes 4-GPU rack servers in the v6.1 file) and for MLPerf Tiny (microcontrollers). Proposition 5 and the energy argument use "edge" for a phone only. "At the meter" and "at the wall" (Chapter 2 and plan 0.1 define two boundaries) are used interchangeably: research question "wall-power", counter-position "wall", Nordvik YAML and Summary "meter".
Resolve: define edge as two cases, name the regional platform "near-data server", say once that MLPerf's edge category is a different use, and use "at the wall" for devices and "at the meter" only for facility.

**13. Items 26, 27. SUBSTANTIVE. The placement record does not implement the placement rule it illustrates.**
Location: YAML rules R1 to R4; Figure 7.1; worked-example text.
Problem: Figure 7.1 has five tests (fit, quality, duty, latency, pooling). The record has R1 fit (comparing assumed 2.0 GB with an assumed 16 GB times an assumed 0.5, weights only although the text defines fit with KV cache and runtime), R2 to R4 undecided or open, no quality rule and no pooling rule, although pooling is Proposition 5 and a regional platform could pool imaging across hospitals. The record decides nothing and its only passing rule is an assumption against an assumption. Table 7.4 compares transfer time with propagation, which is not the quantity R2 tests (total time against a budget).
Resolve: add `quality` and `pooling` rules (open is acceptable), include KV cache in R1, and replace the ratio table by total transfer-plus-round-trip time per cell, with the ratio as a note.

**14. Items 21, 17, 25. SUBSTANTIVE. The Summary contains claims not carried by the body.**
Location: Summary paragraphs 2 and 3.
Problem: (a) "A buyer should ask a supplier for ... tokens served by location": the body gives that as what would settle the forecast question, and a supplier does not hold a buyer's tokens by location; the "software release and precision behind every peak" is in the CPU section but the three-item list appears nowhere in the body. (b) "in audited rounds" (plural) against "an audited round" in the body. (c) "the one energy measurement favours a pooled, batched server" is unscoped; the body has four energy measurements (Li, Cai, Cheng and Lai, Guégain) and one edge-against-server study. (d) "On T2 the evidence supports the thesis for the host CPU and the TOPS figure (E2, preprints)": the TOPS point is E5 own arithmetic plus one laptop result with assumed inputs (objection 7), and the host-CPU point is two preprints, one read at abstract level; "is consistent with" is what the evidence allows.
Resolve: move the three requests into the body (Nordvik or the legal buyer paragraph) with the correct measure ("joules per image at the wall of the modality"), align plural and singular, scope the energy sentence, soften T2.

**15. Item 16. SUBSTANTIVE. One future statement is mislabelled and one is unlabelled.**
Location: buyer paragraph ("A five-year support period spans several NPU generations (*observable*: Intel's NPU rose from 11 TOPS in Q4 2023 to 50 in Q1 2026)"); TOPS paragraph ("lower sustained throughput is expected on mid-range phones, unmeasured ([783 ...])").
Problem: the first is a projection ("spans") labelled observable; only the past rise is observable, from two data points of one vendor. The second uses "expected" as an ordinary word without the label or a basis, and the cited paper (Ehsani et al.) reports, per the round-1 fact-check, an expected stronger memory pressure on mid-range devices, not sustained throughput or throttling; the plan's "peak against sustained" has no measured content in the chapter.
Resolve: "*expected*, on the basis of the 11 to 50 TOPS rise (*observable*) in one vendor's line"; either cite a thermal or sustained measurement or write "no sustained-throughput measurement was opened".

**16. Item 3. SUBSTANTIVE. The latency conclusion does not follow from the figures given.**
Location: "Pooling, latency and payload", last sentence of the Corneo paragraph.
Problem: a physical lower bound on round trip can show that a cloud placement is impossible, not that it is sufficient. The chapter concludes "latency alone favours the edge only where the loop is tighter than a few milliseconds or the network is poor". Its own example has a 7 ms budget for compute and round trip, which 715 km of fibre consumes with no compute, so loops of roughly 10 to 20 ms already favour a nearby site; the cloud-gaming result in Corneo is at a looser threshold. The measured round-trip data in Corneo are not used. The conclusion is the book's and sits in a body section.
Resolve: state "below roughly the round trip to the nearest platform plus compute (about 5 ms at 500 km)", use Corneo's measured European medians (after opening them), and mark the sentence as the book's reading.

**17. Items 3, 4. SUBSTANTIVE. The trajectory and supply legs are not at their strongest.**
Location: counter-position section.
Problem: (a) Apple's 64.4 is the optimised 2-bit model (quantisation-aware training, adapters), per the round-1 fact-check; the text gives the drop "in its own evaluation" without the qualification (the revision log says it was added; it was not), and a 3.4-point fall after optimisation is also the pro-edge reading, which the answer does not weigh. (b) The best-known edge-share forecast from memory is a Gartner statement (2018) that a majority of enterprise data would be created and processed outside a centralised data centre; it must be opened before it is cited, but a hostile reader will name it, and the answer "no forecast was found" should dispose of it by stating that it counts data, not inference.
Resolve: add the qualification and one sentence on what 3.4 points means for a task-specific small model; open and dispose of the data-share forecasts.

**18. Items 6, 14, 28. SUBSTANTIVE (home concepts). Chapter 22 and Chapter 2 material is still restated, and the chapter grew.**
Location: legal section (Omnibus move of machinery to Section B and delegated acts, CRA Article 14 reporting dates and the standardisation sentence, RED and EN 18031 details); TOPS paragraph (the two-operations-per-weight derivation); front matter versus Summary.
Problem: the revision log claims about 1,350 words removed; the net count is 6,992 against 6,855 for the draft the critic reviewed, 1,492 over the Authoring Guide's 5,500 and at the plan's 7,000 ceiling. The key figures (6 to 25, 27 to 42, one per cent, three times) appear in the Answer, the propositions, the body and the Summary.
Resolve: cut the Omnibus and CRA reporting and standardisation sentences to one pointer to Chapter 22, keep only what is specific to hardware; compress propositions 2 and 3 to a line each; target 6,200 words.

**19. Items 25, 26. SUBSTANTIVE. The coherent-link ratios mix per-link and per-superchip scopes.**
Location: "Coherent links move the boundary", Vera paragraph, Table 7.2 Grace and Vera rows.
Problem: "HBM bandwidth is about 18 times the C2C link" divides 16 TB/s (two GPUs) by 900 GB/s; the NVIDIA source for Grace Hopper is one GPU per link. If each of the two Blackwell GPUs has its own 900 GB/s link, the per-superchip ratio is about 9, and Vera's 1.8 TB/s against Grace is "twice" only if the Grace figure is per CPU. The chapter marks the figures E5 and notes direction but not link count.
Resolve: open the GB200 and Vera pages, state per link or per CPU, and restate the 18 and "twice" at one scope.

### Cosmetic

**20. Item 26. COSMETIC. "At most about 110 concurrent streams".**
1,139.51 / 10 = 113.95, so the bound is about 114. Also Server is open-loop arrivals, not a stream count. Resolve: "about 114 at the TPOT limit, treating each stream as exactly 10 tokens/s".

**21. Items 17, 10. COSMETIC. Proposition 5 still says the advantage "came from pooling users".**
The Answer says "tracked batching" and the body says the reading is the book's. Resolve: "tracked batching in one preprint, which the book reads as pooling".

**22. Item 18. COSMETIC. Article citations in the legal section.**
The CRA exclusions are cited without Article 2(2) and (3) (checked: MDR, IVDR and 2019/2144 are in 2(2); certified aviation in 2(3)); Table 7.3 cites Machinery Annex III 1.1.9, which the text never discusses, and omits GDPR Articles 44 and 28(3)(a); Annex III 1.2.1(f) and the one-year clause oblige design so that logging "is enabled", which "requires that ... is retained" and "are logged" compress.

**23. Items 24, 23. COSMETIC. Wording.**
"Memory fit decides what runs" (Answer, Proposition 4) uses "decides" for a property; "determines". "The one verified medical edge example" (Nordvik) is a vendor press release; "found". "Binds" is used for duties in the YAML (`residency_or_offline_duty_binds`) and for a layer in the text; reserve "binding constraint" for layers.

**24. Items 25, 27. COSMETIC. Table 7.2 and ordering.**
Orin and Hailo-10H years and Grace availability left blank, and the Snapdragon X2 Elite retail date unverified, in a table whose column is year of availability; DRIVE Thor "target Q4 2025" is a past target with no status; "efficiency claims contested by AMD" overstates (AMD gives its own 3.7 times estimate, not a rebuttal). Tables are first mentioned in the order 7.1, 7.4, 7.3, 7.2.

**25. Items 9, 25. COSMETIC. Battery drain and DRIVE Thor scope.**
Li's 22 to 51 per cent battery drain is for one model (Llama-3.2-3B) but follows "across four models". "Per SoC" for DRIVE AGX Thor is not on the cited page (round-1 fact-check; not applied).

**26. Item 26. COSMETIC. 524 TOPS and the 5.7 ratio are placed and then not used.**
The 524 INT8 TOPS is per socket (about 1,049 per node), the 2.0 GHz is the base clock in the source 709 title, not an assumption, and the figure is never compared with an NPU or with the Offline compute demand. The 5.7 ratio compares one socket with one GPU while the ceiling uses two sockets (2.8 times at node level).

**27. Items 4, 26. COSMETIC. Imaging payload.**
The 2007 sizes understate current tomosynthesis volumes, which only strengthens "transfer exceeds propagation"; say so, and say the YAML field `payload_mb` low and high are E5 for that reason.

**28. Item 27. COSMETIC. Hansa.**
"Cannot add capacity by adding GPUs" is not in the profile (it says "fixed-size inference estate"); and 1.47 to 7.11 times is the cost of an under-sized host, so offering it as a Hansa "sizing item" implies Hansa's hosts may be under-sized. Resolve: "if its hosts were under-sized (not stated in the profile)".

## C. Recomputation of every derived number (done by me)

| Statement | Inputs | Result | Agrees |
|---|---|---|---|
| Socket peak | 12 x 8,800 x 8 | 844.8 GB/s; two sockets 1.6896 TB/s | yes |
| H200 against socket | 4,800 / 844.8 | 5.68 | yes |
| Batch-1 ceiling | 1,689.6 / 8 | 211.2 tokens/s | yes |
| Multiples | 1,139.51 / 211.2; 1,916.74 / 211.2 | 5.40; 9.08 | yes |
| TB/s if once per token | 1,139.51 x 8 GB; 1,916.74 x 8 GB | 9.12; 15.33 | yes |
| Streams at 10 tokens/s | 1,139.51 / 10 | 113.95 | no, "about 110" (objection 20) |
| AMX per socket | 128 x 2,048 x 2.0 GHz | 524.3 TOPS | yes (per socket) |
| HBM against LPDDR5X, C2C | 16,000 / 512; 16,000 / 900 | 31.25; 17.8 | arithmetic yes, scope doubtful (19) |
| Vera against Grace | 1.8 / 0.9; 1.2 / 0.512 | 2.0; 2.34 | arithmetic yes |
| Table 7.1 percentages | all nine rows against the CSV | 100/100; 103/105; 221/156; 111/93; 27/42; 15/25; 5.6/9.0; 0.7/1.2; 0.8/1.2 | yes; CSV values match to the digit |
| Cisco against Dell Offline | 2,068.63 / 1,227.99 | 1.68 | yes (1.7) |
| Supermicro within about 4 per cent | 1,101.19 / 1,139.51; 1,833.97 / 1,916.74 | 3.4; 4.3 per cent | yes |
| v6.0 to v6.1 | 1,139.51 / 471.54; 1,916.74 / 1,229.56 | 2.42; 1.56 | yes (v6.0 unchecked) |
| Ops per byte | 45e12 / 135e9; 80e12 / 228e9 | 333; 351; bound 1.2 and 1.14 per cent (0.6, 0.57 at 8-bit) | yes |
| Decode ceilings | 135/4.0; 135/4.5; 152/4; 228/4 | 33.75; 30.0; 38.0; 57.0 | yes |
| Qwen3-4B | 135 / 2.5; 14.19 / 54; 8.17 / 54 | 54; 26.3; 15.1 per cent | arithmetic yes; inputs assumed (7) |
| Same at 4 GB | 14.19 / 33.75 | 42 per cent | not in chapter |
| T5000 | 273 / 4 | 68.25 | yes |
| 4-bit weights | 8, 70, 405 x 0.5 | 4; 35; 202.5 GB | yes |
| Fibre | 299,792.458 / 1.4682 | 204.19 km/ms; round trips 0.98, 4.90, 9.79 ms; 7 ms is 714.7 km one way | yes |
| Table 7.4 | 53.5 MB over 100, 1,000, 10,000 Mbit/s at 50, 500 km | 8,739; 874; 874; 87; 87; 8.7 | yes (about 8,700, 870, 87, 9) |
| Intel NPU | 50 / 11 | 4.5 times | yes |
| MLPerf counts | nine CPU-only rows for this model; 33 CPU-only rows; 24 edge rows from five organisations; has_power false for all 492 rows | as stated | yes |

Nordvik and Hansa facts agree with `docs/EXAMPLE_ORGANISATIONS.md` (no data centre of its own, shared-services platform, imaging at the modality, retrieval over records, German colocation, fixed-size estate; identifiers HWD-NR-0701, TKL-NR-0701, HWD-HM-0701 follow the NN-SS format); the only additions are the two inferences in objections 11 and 28. The YAML parses. The reference to "Appendix A" depends on the fragment reaching `docs/28_appendix_a_code_examples.md`. The references file does not yet hold sources 702 to 798 (integration pending), so no link target could be checked.

## Counts

Total 28: 19 SUBSTANTIVE (objections 1 to 19) and 9 COSMETIC (objections 20 to 28). Round-1 status: 19 resolved, 12 partly resolved, 1 not resolved (R1 14).

Top five: 1 (headline range mixes Server and Offline and "smallest GPU node" is false), 3 (comparator rows differ in precision and availability, the H200 row is RDI), 2 (W5 unanswered and the audited edge rows opened but unused), 4 and 10 together (AI Act route: Table 7.3 and Proposition 7 wrong for Annex III, vehicles missing, MDR Rule 11 unread though in the repository), 5 (E1 for vendor-submitted rows contradicts the plan; replication is on Intel software).
