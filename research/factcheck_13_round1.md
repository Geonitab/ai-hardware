# Fact-check of Chapter 13 (docs/13_training_hardware.md), round 1

Date of check: 2026-12-04. Checker: lead researcher sub-agent. Chapter and ledger were not edited.

Method. Every cited sentence was compared with (a) the ledger row(s) in research/claims_13.md and (b) the live source, opened on 2026-12-04 (arXiv PDFs through pdftotext; web pages through curl; MLCommons dashboard data parsed from the records embedded in the page, 2,685 records, 250 for v6.1; TOP500 November 2026 list pages 1 to 5; Epoch CSV files downloaded and recounted; EU law through `bookengine run fetch_eu_law` and the loaded `ai_act` and `ai_omnibus` texts). All arithmetic in the chapter (sizing table, checkpoint arithmetic, Young/Daly table, energy table, 10^25 FLOP table, allocation arithmetic, YAML record) was recomputed and agrees.

Location is the line number in docs/13_training_hardware.md. Ledger row ids are those of research/claims_13.md (C13A-, C13B-, 13C- as written there).

## Totals

| Verdict | Rows |
|---|---|
| MATCH | 134 |
| MISMATCH | 5 |
| UNVERIFIABLE | 7 |
| Total rows | 146 (bundled rows cover all 215 citation instances; 81 distinct source numbers) |

Bibliography. All 78 numbered external sources cited in the chapter exist in research/bibliography_13.md; numbers 3, 15 and 16 exist in docs/29_references.md. Author, year and title in every citation tag agree with the bibliography entries. Titles, authors and dates of the arXiv entries agree with arXiv (GPipe: the arXiv metadata still shows the 2018 title "Efficient Training of Giant Neural Networks using Pipeline Parallelism"; the v5 PDF cited, 25 July 2019, carries "Easy Scaling with Micro-Batch Pipeline Parallelism", so the entry is correct). Duplicates inside bibliography_13.md (1341 = 1312, 1345 = 1323, 1347 = 1311, 1354 = 1368 by URL) are not cited in the chapter.

## Mismatches (summary)

1. Line 73 (also lines 7, 19, 355 as "38% to 57%"): the stated MFUs run from 38% to 56.3%. The 57.0% and 57.8% figures are HFU (Korthikanti 1T, PaLM), not MFU. Proposed: "38% to 56%", or say "MFU 38% to 56%, HFU up to 57.8%".
2. Line 107: "stops when validation log perplexity reaches 5.6" is cited to 1338. The value 5.6 is in the MLPerf Training Rules (1337, v6.0 table row for Llama31_405B); 1338 names the log-perplexity metric and the median of three runs but gives no value. Proposed: cite 1337 for 5.6.
3. Line 260: "the consortium carries the rest and all operating costs" misstates Regulation (EU) 2026/150. The Union pays up to 17% of CAPEX of the computing infrastructure; "one or more Participating States shall at least match the Union contribution"; the remaining investment and the OPEX are covered by the consortium. Proposed: "the Union contributes up to 17% of the capital expenditure, Participating States at least match that, and the consortium carries the remaining investment and all operating costs".
4. Line 250: Berzelius "Not among the ranks read". The November 2026 list holds Berzelius3 (DGX H200, No. 277, 6.42 PFLOP/s), Berzelius (DGX A100, No. 316, 5.25) and Berzelius2 (DGX A100 80 GB, No. 362, 4.21), all NSC Sweden. Proposed: replace with "No. 277 (Berzelius3, H200); Berzelius and Berzelius2 (A100) Nos. 316 and 362".
5. Line 256: "most older systems integrate AI Factories with 'AI-optimised' resources still to be added" is cited to 1379. 1379 does not say it; the statement is in 1376 (JUPITER release, November 2025: "now also integrate AI Factories ... with additional AI-optimised computing resources to be added soon"), which is a year old. Proposed: cite 1376 and state its date, or drop.

## Unverifiable or only partly verifiable (summary)

1. Line 108: "Entries come mostly from vendors and cloud partners on their own systems at sizes they choose ([1332])". 1332 states no such thing (it gives 122 NVIDIA systems from 21 submitters and the largest systems). Support is the dashboard data (1335) plus the book's inference. Proposed: label it the book's reading of 1335, or cite the dashboard submitter field.
2. Line 241: "HPL is a double-precision benchmark ... JUPITER's 1.000 exaflop/s ... is FP64" and "The TOP500 is also voluntary". Neither 1383 nor 1384 says so (they give Rmax 1.000 EFLOP/s and No. 5). It is general knowledge; cite HPL or TOP500 documentation, or mark it as the book's statement. The 14.8 ratio (990/67) matches 1389.
3. Line 211: "I found no delegated act amending the 10^25 figure" and "I found none" for the Article 52(6) list. Absence claims; the consolidated text of Article 51 carries no amendment, but the Commission's register and list page could not be queried. Left as the chapter's own hedges.
4. Line 237: "Epoch notes that facilities run many workloads in parallel" was not found on the cited Epoch pages (1360, 1362); 1360 states only that its figures are IT-power estimates. Cite the page or drop.
5. Lines 260 and 351: cross-references to earlier volumes. *AI Platform and Security* Chapter 13 is "Infrastructure sovereignty" and *AI Solver* Chapter 24 is "Europe's research base" (both agree with the published sites). *AI Export Control* Chapter 8 is "Services and remote access", while "When compute is elsewhere" is Chapter 4. Chapter 8 itself says that the Union's dual-use Regulation (EU) 2021/821 does not treat renting out compute as an export (it reaches AI and HPC services through sanctions on Russia and Belarus), which sits uneasily with "subject to export-control review" in line 351. Check the chapter number and the wording against the volume before release.

## Notes that are not mismatches

- Line 256: the Large Scale page states that for MareNostrum 5 ACC (4,644,864 per proposal, 339,000 per month) "the minimum duration of the project would be 12 months"; the chapter's 13.7 months (4,644,864 / 339,000 = 13.70) is correct arithmetic and flags the page's own inconsistency, but does not tell the reader that the page says 12. Worth one clause.
- Line 221: the three Epoch files give 25 (large-scale), 26 (notable) and 28 (all models, two of which are GPT-4 versions); the frontier file flags 23 "Estimated over 1e25". The chapter's "about 25 ... 4 at or above 10^26 ... the files differ (23 to 26)" holds; add that the all-models file gives 28.
- Line 70: DeepSeek-V3 343 TFLOP/s uses the 2.664M pre-training GPU-hours (3.29e24 / (2.664e6 x 3600)); with the 2.788M total it would be 328. The chapter does not say which hours; add "pre-training GPU-hours".
- Line 68: Llama 3 Table 4 header reads "BF16 MFU", so the precision is stated; only the numeric peak is not. "Denominator not stated" is therefore slightly too strong.
- Line 66, 186: Luccioni et al.'s 433 MWh is GPU TDP without PUE as stated; their own Table 4 applies PUE 1.2 for comparison. Chapter wording "no PUE" refers to the 433 MWh and is correct.
- Line 233: the Amazon page says both "now on more than 1 million Trainium2 chips" (lead) and "expected to be on more than 1 million ... by the end of the year" (body). The chapter uses the second; correct.
- Line 254: EuroHPC also lists DAEDALUS (Greece, GH200) among its twelve systems; "mostly of the A100 generation" is hedged and still true, but the sentence names no GH200 mid-range system besides Arrhenius.
- Line 256: both gigafactory deadlines: Lot 1 4 February 2027 (extended, notice of 5 November) and Lot 2 30 December 2026 (notice of 25 November says the new deadline "remains set" on 30 December); "both extended in November" is a fair reading of the notices, but the Lot 2 notice is ambiguous.

## Row-by-row table

| location | sentence (abridged) | ledger row | live-source finding | verdict | proposed correction |
|---|---|---|---|---|---|
| 28 | Kaplan et al.: C ≈ 6N FLOP per training token, two forward, about four backward ([1301]) | C13A-01 | "approximately twice the compute as the forwards pass ... C ≈ 6N" (arXiv 2001.08361, §2.1) | MATCH | none |
| 28 | Kaplan flag omission of context terms for very long contexts ([1301]) | C13A-01 | context-dependent terms omitted for d_model > n_ctx/12 | MATCH | none |
| 28 | Hoffmann adopt 6ND; within 0.99 to 1.10 of exact count for 73M to 6.8B ([1302]) | C13A-02, -03 | Table A4: 1.03 (73M), 1.10 (305M), 0.99 (6.8B); "FLOPs(N, D) ≈ 6ND (Kaplan et al., 2020)" | MATCH | none |
| 28 | 6 x 405e9 x 15.6e12 = 3.79e25 vs 3.8e25 stated ([1312]) | C13A-06 | "3.8 × 10^25 FLOPs", "405B ... 15.6T tokens"; arithmetic 3.7908e25 | MATCH | none |
| 28 | MoE compute follows activated parameters ([1310]) | C13A-08 | Switch Transformer FLOP-matched to T5-Base | MATCH | none |
| 28 | 6ND on 37B active, 14.8T tokens = 3.29e24 ([1311]) | C13A-07 | 37B activated, 14.8T tokens; 3.29e24 recomputed | MATCH | none |
| 30 | 2Ψ + 2Ψ + 12Ψ = 16Ψ; fp32 copy, momentum, variance ([1303]) | C13A-09 | "2Ψ + 2Ψ + KΨ = 16Ψ bytes", K = 12 | MATCH | none |
| 30 | DeepSeek-V3 keeps Adam moments in BF16 ([1311]) | C13A-11 | "adopt the BF16 data format instead of FP32 to track the first and second moments" | MATCH | none |
| 30 | Selective recomputation saves 70% (GPT-3) and 65% (MT-NLG) at 2.7% and 1.6% FLOP ([1304]) | C13A-13 | verbatim: "70% and 65% ... 2.7% and 1.6% FLOPs overhead" | MATCH | none |
| 32 | 70B on 1.4T tokens, Chinchilla, 20 tokens per parameter ([1302]) | C13A-05 | Chinchilla 70B, 1.4T tokens | MATCH | none |
| 32 | Utilisation 0.4 near Llama 3's 38% to 43% ([1312]) | C13A-26 | "overall BF16 MFU of 38-43%" | MATCH | none |
| 32 | 989 TFLOP/s dense BF16 for H100 used in the guidelines ([1368]) | 13C-16 | guidelines Annex example: "peak performance of 989 TFLOP/second" | MATCH | none |
| 34-40 | Sizing table (5.88e23 FLOP; 1.12 TB; 14 x 80 GB; 4.1e5 H100-hours; 16.8 and 4.2 days) | C13A-05 inputs | recomputed: 5.88e23; 1.12e12 B; 14.0; 4.13e5; 16.8; 4.2 | MATCH | none |
| 42 | Gopher 5.76e23 FLOP, budget matched by Chinchilla ([1302]) | C13A-05 | "number of FLOPs used to train Gopher (5.76 × 10^23)" | MATCH | none |
| 48 | ZeRO: gradient reduction 2Ψ; 3Ψ if parameters partitioned ([1303]) | C13A-53 | Pos+g same volume as DP; Pos+g+p "50% increase" | MATCH | none |
| 49 | Tensor: two all-reduces forward, two backward; 8bsh(t-1)/t per layer per device ([1305]) | C13A-17 | text and formula as quoted | MATCH | none |
| 50 | Pipeline: bsh between stages; idle fraction (p-1)/m ([1305], [1307]) | C13A-18, -20 | bubble fraction (p-1)/m; GPipe micro-batches | MATCH | none |
| 51 | Expert: all-to-all; cost grows with sqrt of devices in GShard ([1309], [1310]) | C13A-22, -23 | GShard AllToAll cost grows with √D | MATCH | none |
| 52 | Sequence: two all-to-alls; constant volume when length and devices grow together ([1330]) | C13A-25 | abstract: "maintains constant communication volume when sequence length and compute devices are increased proportionally" | MATCH | none |
| 54 | GShard: 16x experts raised time about 3.75x, dispatch share 16% to 36% ([1309]) | C13A-22 | "grows 16x from 128 to 2048 ... about 3.75x ... 16% to 36%" | MATCH | none |
| 54 | 16 stages: idle 23% at 64 and 5.9% at 256 micro-batches ([1305]) | C13A-18 | 15/64 = 23.4%; 15/256 = 5.9% | MATCH | none |
| 54 | Llama 3 405B parallelism: TP8 PP16 CP1 DP128 at 8,192 tokens; CP16 DP8 at 131,072 ([1312]) | C13A-26 | Table 4 rows agree | MATCH | none |
| 54 | DeepSeek-V3: 16-way PP, 64-way EP over eight nodes, no TP, NVLink 160 GB/s vs IB 50 GB/s ([1311]) | C13A-24 | lines 631 to 642 and 718 to 719 agree | MATCH | none |
| 58 | MFU and HFU definitions ([1313]) | C13A-27 | PaLM: MFU "observed throughput relative to theoretical max", HFU counts recomputation | MATCH | none |
| 62 | PaLM 540B, 6,144 TPU v4, MFU 46.2%, HFU 57.8% ([1313]) | C13A-27 | verbatim | MATCH | none |
| 63 | Megatron-LM 1T, 3,072 A100, 502 PFLOP/s, 52% of peak ([1305]) | C13A-19 | abstract and Table 1 | MATCH | none |
| 64 | Sequence parallelism: MFU 41.5% to 56.3%; 54.2% at 2,240 GPUs ([1304]) | C13A-15 | Table (22B 41.5%; 1T 56.3%); abstract 54.2% on 2,240 A100 | MATCH | none |
| 65 | OPT-175B, 992 A100, 147 TFLOP/s, 47% of 312 ([1314]) | C13A-30 | "992 80GB A100 ... 147 TFLOP/s"; 147/312 = 47.1% | MATCH | none |
| 66 | BLOOM, 384 A100, 156 TFLOP/s, about half of peak ([1315]) | C13A-31 | "156 TFLOPs in our fastest configuration ... half of the theoretical peak of 312" | MATCH | none |
| 67 | MegaScale: 12,288 Ampere GPUs, MFU 55.2%, down from 59.1% at fixed batch ([1319]) | C13A-29 | Table: 3,072 GPUs 59.1%; 12,288 GPUs 55.2%; text agrees | MATCH | none |
| 68 | Llama 3 405B: MFU 43%, 41%, 38% at 131,072 tokens; "denominator not stated" ([1312]) | C13A-26 | Table 4 agrees; header "BF16 MFU" gives the precision | MATCH | optional: "peak value not stated; BF16" |
| 69 | Olmo 3: about 43% (7B) and 41% (32B) ([1316]) | C13A-32 | "roughly 43% and 41% MFU", bfloat16, H100 nodes | MATCH | none |
| 70 | DeepSeek-V3: 2,048 H800, FP8; derived 343 TFLOP/s per GPU (E5) ([1311]) | C13A-34 | 3.29e24 / (2.664e6 h x 3600) = 343; 328 with 2.788M h | MATCH | add "pre-training GPU-hours" |
| 71 | Llama 4 Behemoth: 32K GPUs, FP8, 390 TFLOP/s per GPU; "still training" April 2025 ([1328]) | C13A-35 | verbatim: "FP8 and 32K GPUs, we achieved 390 TFLOPs/GPU"; "still training" | MATCH | none |
| 73 | "The stated MFUs lie between 38% and 57%" (also lines 7, 19, 355) | C13A-27, -15 | highest stated MFU is 56.3% (Korthikanti), then 55.2% (MegaScale); 57.0% and 57.8% are HFU | MISMATCH | "38% to 56%" |
| 75 | PaLM 46.2% counts attention FLOPs and is 45.7% without ([1313]) | C13A-27 | "The MFU of PaLM 540B is 45.7% without ..." | MATCH | none |
| 75 | H100 datasheet: 2,000 TFLOP/s "with sparsity", half without ([1388]) | C13B-D, 13C-41 | BF16 "2,000 TFLOPS*"; "* with sparsity. Specifications 1/2 lower without sparsity"; datasheet dated Sept 2022 | MATCH | none |
| 75 | GH200: 1,979 TFLOP/s dense FP8 against 990 BF16 ([1389]) | 13C-42 | table: FP8 dense 1,979; BF16 dense 990 | MATCH | none |
| 75 | Llama 3 MFU fell 43% to 41% as batch per DP group shrank to hold 16M tokens ([1312]) | C13A-26 | verbatim reason | MATCH | none |
| 77 | 3.8e25 / 30.84M H100-hours = 342 TFLOP/s ([1342]) | C13B-24 | 30.84M on the card; 342.3 recomputed | MATCH | none |
| 81 | 54-day snapshot: 466 interruptions, 47 planned, 419 unexpected; about 78% hardware; 3 manual; >90% effective time ([1312]) | C13A-36, -37 | verbatim lines 708 to 726; 7.8/day, 3.1 h, one per 50,700 GPU-hours recomputed | MATCH | none |
| 83 | Root-cause counts 148, 72, 54, 35, 32, 19, 17, 7, 7, 6, 6; printed 30.1% vs 35.3%; GPU 58.7% vs 64.0% ([1312]) | C13A-38 | Table 5 agrees; 148/419 = 35.3%; six GPU categories 268 = 64.0%; 30.1+17.2+4.5+4.1+1.4+1.4 = 58.7 | MATCH | none |
| 83 | OPT: at least 35 manual restarts in about two months ([1314]) | C13A-40 | "at least 35 manual restarts ... over the course of 2 months" | MATCH | none |
| 83 | BLOOM: one to two GPU failures a week, four spare nodes ([1315]) | C13A-41 | "1-2 GPU failures occurred each week"; "reserve of 4 spare nodes" | MATCH | none |
| 83 | MegaScale restarted more than 100 times on more than 10,000 GPUs ([1319]) | C13A-45 | "over 100 times" | MATCH | none |
| 83 | Meta cluster study: 6.50 per 1,000 node-days on 16K A100; MTTF 1.8 h at 16,384 GPUs, 0.23 h at 131,072 ([1322]) | C13A-42, -43 | RSC-1 16k GPUs rf = 6.50; MTTF 1.8 h and 0.23 h; 13.3 node failures/day on 2,048 nodes, 1.7x | MATCH | none |
| 85 | Silent corruption: CPU studies at Meta and Google; Gemini expects corruption every week or two ([1317], [1318], [1321]) | C13A-51, -52, -47 | Dixit: hundreds of CPUs; Hochschild "mercurial cores"; Gemini "every week or two" | MATCH | none |
| 87 | Checkpoint arithmetic (4.86, 5.67, 6.48 TB; 297, 346, 396 MB; 2.4 s, 49 s, 486 s) | C13A-39 | recomputed | MATCH | none |
| 87 | Llama 3 storage: 240 PB, 7,500 SSD servers, 2 TB/s sustained, 7 TB/s peak, 1 MB to 4 GB per GPU, bursty ([1312]) | C13A-39 | verbatim lines 512 to 516 | MATCH | none |
| 89 | Young/Daly interval √(2δM), lost δ/τ + τ/2M, as named by Kokolis ([1322]) | C13A-54 | "Daly-Young optimal" referenced; formulas standard | MATCH | none |
| 91-97 | Young/Daly table (33, 7, 43, 19, 8 min; 30.4, 4.7, 23.2, 10.4, 4.2%; effective 0.65, 0.92, 0.74, 0.87, 0.93) | C13A-54 | recomputed by script, all cells agree; 30 s write gives 0.90 | MATCH | none |
| 99 | Kokolis: ETTR 0.9 at about 12,000 GPUs needs write overhead about 10 s ([1322]) | C13A-44 | "~12,000 GPUs ... ~10 seconds or failure rate needs to dramatically improve" (5-minute restart) | MATCH | none |
| 99 | MegaScale writes to host memory, resumes, moves to storage in the background ([1319]) | C13A-46 | "two-stage approach ... host memory ... background process" | MATCH | none |
| 99 | Google Gemini: in-memory copies raised goodput of largest job from 85% to 97% ([1321]) | C13A-47 | verbatim | MATCH | none |
| 99 | Research system Gemini: recovery over 13x faster on Amazon instances ([1320]) | C13A-48 | "failure recovery by more than 13×", p4d.24xlarge | MATCH | none |
| 99 | PyTorch distributed checkpointing offers asynchronous save ([1329]) | C13A-50 | `async_save` in torch.distributed.checkpoint (2.15 docs) | MATCH | none |
| 99 | Llama 3 power swings of tens of megawatts ([1312]) | C13A-49 | "instant fluctuations ... on the order of tens of megawatts" | MATCH | none |
| 103 | Closed requires reference model; Available admits only purchasable or rentable parts ([1336]) | C13B-05 | lines 343 to 347 | MATCH | none |
| 103 | v5.0 of 4 June 2025 introduced Llama 3.1 405B ([1334]) | C13B-03 | "June 4, 2025 ... new Llama 3.1 405B benchmark" | MATCH | none |
| 103 | v6.0 of 16 June 2026: 24 submitters, 95 systems, 13 accelerator types ([1333]) | C13B-02 | "95 unique systems ... thirteen"; 24 organisations listed | MATCH | none |
| 103 | v6.1 of 16 November 2026: 153 systems, 250 results; largest Closed 10,240 GPUs and 8,192 TPU7x ([1331], [1332]) | C13B-01, -11 | "153 systems, yielding 250 test results"; 1332 line 206; dashboard has exactly 250 v6.1 records | MATCH | none |
| 103 | 405B retired; "are no longer representative of large-scale pretraining" ([1331], [1332]) | C13B-04 | verbatim in 1332 | MATCH | none |
| 103 | Last dense-model results are those of v6.0 | C13B-04 | dashboard: no v6.1 llama31_405b rows; v6.0 has 7 | MATCH | none |
| 107 | 405B benchmark resumes from fully trained Hugging Face checkpoint, tokenizer replaced, stops at validation log perplexity 5.6; median of three counts ([1338]) | C13B-07 | checkpoint, tokenizer and median of 3 are in 1338; 5.6 is only in 1337 (rules table) | MISMATCH | cite 1337 for 5.6 |
| 108 | "Entries come mostly from vendors and cloud partners on their own systems at sizes they choose" ([1332]) | C13B-11 (partial) | not stated in 1332; dashboard shows NVIDIA and cloud submitters | UNVERIFIABLE | label as book's reading of 1335 |
| 108 | No AMD or Google result for Llama 3.1 405B in v5.0, v5.1, v6.0 ([1335]) | C13B-15 | dashboard: 14, 8 and 7 Closed rows, all NVIDIA (H100, H200, GB200, B200, GB300) | MATCH | none |
| 109 | Rules pre-approve many formats; lowest precision logged from v6.1 ([1337]) | C13B-06 | rules lines 188, 207 to 214 | MATCH | none |
| 109 | v5.0 rows carry no precision field ([1335]) | C13B-12 | `precisionLinear` empty for v5.0 (and v5.1) rows | MATCH | none |
| 110 | GB200 512: 121.76 min (v5.0) to 84.94 (v5.1), 30.2% less; two v5.0 submitters 121.76 and 121.09, 0.5% apart ([1335]) | C13B-13 | dashboard Tyche rows 121.7573, 84.9401 (both "8x GB200 NVL72"); Carina 121.0926; 30.24%; 0.55% | MATCH | none |
| 111 | Five energy-measured Closed training rows since v5.0, none for 405B or DeepSeek-V3 ([1335]); v6.1 one submitter's only energy ([1332]) | C13B-09 | dashboard: 5 rows (4 Lenovo 8x B200, v5.0; TTA, v6.1); 1332 "Korea's TTA submitted the round's only energy measurement" | MATCH | none |
| 111 | Boundary is the system under test; PUE excluded by design ([1340]) | C13B-10 | "infrastructure efficiency is beyond its purview"; "PUE reflects datacenter efficiency, not ML system efficiency" | MATCH | none |
| 115-121 | MLPerf table: H100 269.12 (64 x 8, NeMo 25.01); H200 Nebius 237.61; GB200 121.76 (128 x 4, NeMo 25.04), 121.09; GB200 v5.1 84.94 (25.09); GB300 v5.1 64.61; GB300 v6.0 58.34 (nvfp4) ([1335]) | C13B-12 to -15 | dashboard records: 269.1216; 237.6060; 121.7573; 121.0926; 84.9401; 64.6052; 58.3358, nvfp4, NeMo 26.04; node counts agree | MATCH | none |
| 123 | Ratios 2.21, 2.80, 3.68, 4.61 | C13B-D1, -14 | 269.12/121.76 = 2.210; 237.61/84.94 = 2.797; 237.61/64.61 = 3.678; 269.12/58.34 = 4.613 | MATCH | none |
| 123 | DeepSeek-V3 v6.1: 8,192 GB300 1.53 min and 8,192 TPU7x 1.70 min, 11% apart; Google single interconnect slice ([1335]) | C13B-19 | dashboard 1.5295 and 1.7024 (ratio 1.113); 1332: "single ICI slice" | MATCH | none |
| 123 | 8B, 8 accelerators, v6.0: MI355X 86.84 to 92.83; B200 82.21 to 85.37; 5.6% to 8.7% longer; GB300 63.52 to 66.04 | C13B-17 | recomputed from dashboard (B200-SXM 82.21 to 85.37; MI355X 86.84 to 92.83; ratios 1.056 and 1.087; GB300 63.516 to 66.042) | MATCH | none |
| 129 | 700 W H100 SXM ([1355]); DGX H100 10.2 kW max ([1356]); GB200 NVL72 about 120 kW ([1359]) | C13B-40, -41, -44 | "Up to 700W (configurable)"; "10.2 kW max."; "rack power consumption is approximately 120kW" | MATCH | none |
| 129 | Measured anchor: 512-GPU H100 GPT-3 run, v4.0, about 973 W per GPU ([1335]) | C13B-22 | dashboard: 1,699,340 kJ, 56.87 min, 512 H100: 972.7 W | MATCH | none |
| 165-174 | Energy table and ratios (1,608; 2,928; 2,234; 1,732; 1,948; 1,208 kWh; 1.69; 1.29; 0.93; 1.31) | C13B-D1 | recomputed, all cells agree | MATCH | none |
| 176 | 2,296 GPU-hours = 0.0074% of 30.84M; about eight minutes of 16,384-GPU cluster ([1342]) | C13B-D1 | 2,296.5; 0.00744%; 8.4 min | MATCH | none |
| 180 | Llama 3.1 card: 39.3M H100 hours, 30.84M (405B), 11,390 t, 8,930 t, peak power adjusted for PUE; no MWh ([1342]) | C13B-24 | card text and table verbatim | MATCH | none |
| 180 | 21.6, 30.0, 39.3 GWh; 141 tokens/s/GPU; 5.0 to 9.1 J/token ([1312]) | C13B-D2 | recomputed: 21.6, 30.0, 39.3; 140.5; 4.98 and 9.07 | MATCH | none |
| 180 | GPT-3 1,287 MWh; scaling by FLOP ratio 121 and efficiency ratio 7.7 gives about 20 GWh ([1323]) | C13A-56, C13B-D2 | 1,287 MWh; 3.14e23 FLOP; 24.6 TFLOP/s, 330 W; 1,287 x 121 / 7.7 = 20.2 GWh | MATCH | none |
| 185 | Llama 4 card: 7.38M GPU-hours (Scout 5.0M, Maverick 2.38M); 1,999 t ([1343]) | C13B-25 | verbatim | MATCH | none |
| 186 | BLOOM: 433,196 kWh = 1,082,990 GPU-hours x 400 W; idle 256,646 kWh; TDP only, CPUs excluded ([1344]) | C13B-29 | Table 1; "do not consider the power usage of CPUs"; idle 256,646 kWh | MATCH | none |
| 187 | OLMo 7B 239 MWh; node power every 25 ms, PUE 1.1; lower bound ([1346]) | C13B-31 | "239 MWh"; "every 25ms"; "PUE ... 1.1"; "lower bounds" | MATCH | none |
| 188 | GPT-3: 330 W per V100 (OpenAI-measured), PUE 1.10 (OpenAI-told), 10,000 V100, 14.8 days ([1323]) | C13A-56 | verbatim lines 863 to 878 | MATCH | none |
| 189 | DeepSeek-V3: 2.788M H800 hours; USD 5.576M at USD 2; excludes research and ablations ([1311]) | C13A-33 | Table 1 and line 213 | MATCH | none |
| 190 | gpt-oss-120b 2.1M H100-hours ([1348]) | C13B-28 | "2.1 million H100-hours" | MATCH | none |
| 191 | Mistral Large 2: 20.4 kt CO2e over 18 months of use, with embodied impacts ([1349]) | C13B-32 | "20,4 ktCO2e", "after 18 months of usage" | MATCH | none |
| 195 | Annex XI s.1 point 2 (d), (e) quoted; energy may be estimated from computational resources ([1350]) | C13B-33, -34 | fetch_eu_law text agrees; point (d) continues "and other relevant details related to the training" (quotation ends at "details") | MATCH | none |
| 195 | Article 53(1)(a) on request to AI Office and authorities; only public item is 53(1)(d) summary ([1350]) | C13B-33 | Art 53(1)(a) "upon request"; (d) "make publicly available" | MATCH | none |
| 195 | Model Documentation Form: training time ranges and wall-clock/hardware days; computation order of magnitude or two significant figures; energy in MWh to two significant figures; "N/A" ([1353]) | C13B-36, -37 | form lines 573 to 645 | MATCH | none |
| 195 | Methodology field written for absence of a delegated act under Art 53(5); on request under Art 78; Code voluntary ([1352]) | C13B-38 | form: "In the absence of a delegated act ... Article 53(5)"; 1352: Article 78 confidentiality, only on request; 1371: "voluntary tool" | MATCH | none |
| 199 | Google ML 10% to 15% of energy, three fifths inference ([1324]) | C13A-55 | verbatim, blog of 15 February 2022 | MATCH | none |
| 199 | Meta power capacity 10:20:70 ([1325]) | C13A-57 | Fig. 3 caption | MATCH | none |
| 199 | NVIDIA and Amazon 2019 claims, 80% to 90% inference ([1323]) | C13A-56 | "NVIDIA estimated that 80–90% ... Amazon 90%" | MATCH | none |
| 199 | Chinchilla: energy cost "is amortized through its usage for inference and fine-tuning" ([1302]) | C13A-58 | verbatim | MATCH | none |
| 201 | Epoch: OpenAI 2024 about USD 5bn R&D, USD 2bn inference (press sources 1.8bn); GPT-4.5 USD 386M (170 to 890M); "not ... completely reliable" ([1326]) | C13A-59 | page figures agree; "should not be considered completely reliable" | MATCH | none |
| 201 | Final runs 9.6% (OpenAI), 22.6% (MiniMax), 12.3% (Z.ai) ([1327]) | C13A-60 | verbatim | MATCH | none |
| 207 | Regulation 2024/1689 consolidated 27 July 2026; Art 51(2) presumption above 10^25 ([1367]) | 13C-01 | fetch_eu_law: consolidated 02024R1689-20260727; Art 51(2) text | MATCH | none |
| 207 | Art 51(3) delegated act quote "in light of evolving technological developments, such as algorithmic improvements or increased hardware efficiency" | 13C-02 | verbatim | MATCH | none |
| 207 | Art 52(1): notify without delay and within two weeks; duty can arise before training ends ([1368]) | 13C-05 | Art 52(1) text; guidelines paras 29 to 30 (recital 112 "upfront allocation of compute") | MATCH | none |
| 209 | Guidelines C(2025) 7719 of 19 November 2025 ([1368]) | 13C-05 | "Brussels, 19.11.2025, C(2025) 7719 final" | MATCH | none |
| 209 | Indicative criterion 10^23 FLOP with language, text-to-image or text-to-video; not a legal threshold ([1368]) | 13C-11 | paras around line 230 to 360 | MATCH | none |
| 209 | Cumulative compute covers pre-training, synthetic data (discarded included), fine-tuning, weight merging; exclusions; 30% error margin; two methods; precision-independent ([1368]) | 13C-12 to -15 | paras 116 to 122 verbatim; 6PD para 129 | MATCH | none |
| 209 | Examples: 370,000 H100-hours at 989 TFLOP/s, 50% = 6.6e23; 3.8B on 3.3T = 7.5e22 ([1368]) | 13C-16 | Annex A.3 Model H and Model A | MATCH | none |
| 209 | Downstream modifier: one third of original; one third of 10^25 (3.3e24) if systemic risk, one third of 10^23 otherwise ([1368]) | 13C-17 | paras 59 to 62 | MATCH | none |
| 211 | Regulation (EU) 2026/1744 published 24 July 2026, in force three days later ([1366]) | 13C-03 | OJ date 24.7.2026; recital 46: force on the third day following publication | MATCH | none |
| 211 | Omnibus Article 1 amends neither Arts 51 to 55 and 101 nor Annexes XI to XIII ([1366]) | 13C-04 | Article 1 points 1 to 43: none touches Arts 51 to 55, 101 or Annexes XI to XIII (Art 111(2) and (4), Annexes I, VIII, XIV amended) | MATCH | none |
| 211 | Art 111(3): GPAI models placed on market before 2 August 2025 comply by 2 August 2027 ([1367]) | 13C-06 | verbatim; paragraph carries no amendment marker | MATCH | none |
| 211 | No delegated act amending 10^25; guidelines say "currently" 10^25 ([1368]) | 13C-07 | guidelines "currently 10^25 FLOP"; delegated act absence cannot be verified | UNVERIFIABLE | keep hedge (already written "I found none") |
| 211 | Art 52(6): Commission publishes a list of systemic-risk models; none found; signatory list is different ([1371]) | 13C-10 | Art 52(6) text agrees; absence not testable; 1371 is the signatories page | UNVERIFIABLE | keep hedge |
| 211 | EO 14110 set interim reporting at 10^26 operations; rescinded 20 January 2025 ([1390], [1391]) | 13C-47, -48 | EO s.4.2(b)(i) "greater than 10^26"; rescission list of 20 January 2025 names EO 14110 | MATCH | none |
| 213-219 | 10^25 FLOP table: A100 312 TFLOP/s ([1387]); H100 989 ([1368]); GH200 990 ([1389]); chip-hours; Leonardo 67 d, Berzelius 1,233 d, 16,384 H100 17.9 d, 512 H100 571 d, JUPITER 12.2 d, Arrhenius 191 d | 13C-40 to -42 | A100 BF16 "312 TFLOPS" (June 2021 PDF); recomputed 29.7, 22.3, 17.8M; 67.2, 1,233, 17.9, 571, 12.2, 191 | MATCH | none |
| 221 | 3.2 times fewer chip-hours; Llama 3 3.8x; DeepSeek-V3 a third | 13C-40 | 989/312 = 3.17; 3.8; 0.329 | MATCH | none |
| 221 | Epoch files: about 25 models at or above 10^25, 4 at or above 10^26; files differ (23 to 26) ([1361]) | C13B-51 | recount: large-scale 25, notable 26, all 28; frontier flag 23; 10^26: 4 in each | MATCH | add "all-models file gives 28" |
| 231 | Meta 12 March 2024: two clusters of 24,576 H100, RoCE and InfiniBand, 400 Gbps; up to 16K for Llama 3; target 350,000 H100 ([1363]) | C13B-45 | blog of 12 March 2024 agrees (16K from 1312) | MATCH | none |
| 233 | Amazon Rainier: "nearly half a million Trainium2 chips"; Anthropic expected over a million by end of year ([1364]) | C13B-46 | verbatim; page also says "now on more than 1 million" in lead | MATCH | none |
| 234 | Microsoft Fairwater: flat network over hundreds of thousands of GPUs, 72-GPU racks, "10X the performance of the world's fastest supercomputer today" ([1365]) | C13B-47 | verbatim | MATCH | none |
| 235 | Epoch 4 Dec 2026: Colossus 2 about 1,246 MW, New Carlisle 1,037, Abilene 824; end states 2,263 MW (2028) and 2,064 MW (2029); within 1.4 in about 80% ([1360]) | C13B-48, -49 | page updated 4 December 2026; verbatim figures | MATCH | none |
| 237 | Epoch and EPRI: 2.2x a year, above 100 MW, 4 to 16 GW in 2030, not certain ([1362]) | C13B-50 | verbatim | MATCH | none |
| 237 | "Epoch notes that facilities run many workloads in parallel" ([1360]) | C13B-49 | not found on the cited pages | UNVERIFIABLE | cite page or drop |
| 241 | JUPITER 1.000 exaflop/s FP64; GH200 BF16 14.8x FP64 tensor (990 vs 67) ([1383], [1389]); TOP500 voluntary | 13C-21, -42 | 1383: "exactly 1.000 Exaflop/s", No. 5; datasheet 990 and 67; HPL FP64 and "voluntary" not on 1383 | UNVERIFIABLE (the FP64 and voluntary statements); 14.8 MATCH | cite HPL documentation or mark as general knowledge |
| 245 | JUPITER Booster: about 24,000 GH200; No. 5, 1,000.00; operating; cornerstone of JUPITER AI Factory ([1376]) | 13C-22, -24 | 1376 "approximately 24,000 NVIDIA GH200"; "cornerstone of the JUPITER AI Factory"; TOP500 No. 5, 1,000.00 | MATCH | none |
| 246 | LUMI: MI250X; No. 11, 379.70; LUMI-G unavailable for new Large Scale | 13C-25 | TOP500 No. 11, 379.70; 1381 update line | MATCH | none |
| 247 | Leonardo: 13,824 A100; No. 13, 241.20; Booster unavailable | 13C-26 | TOP500 No. 13, 241.20; 1375 13,824 GPUs; 1381 | MATCH | none |
| 248 | MareNostrum 5 ACC: H100 64 GB; No. 18, 175.30; 4,644,864 GPU-hours; GB200 partition described | 13C-27 | TOP500 No. 18, 175.30; 1375 "NGT ACC ... NVIDIA GB200"; 1381 | MATCH | none |
| 249 | Arrhenius: 1,528 GH200; No. 45, 66.82; inaugurated 8 September 2026; shared in proportion to investment ([1377]) | 13C-28 | TOP500 No. 45, 66.82; 1375 "1528 ... Superchips"; 1377 dates and sharing | MATCH | none |
| 250 | Berzelius: 752 A100 and 128 H200 (94 x 8, 16 x 8); "Not among the ranks read"; allocated through SUPR to Swedish academic researchers ([1385]) | 13C-38, -44 | 1385: 94 DGX-A100 and 16 DGX-H200 nodes; SUPR; Swedish academic researchers. TOP500: Nos. 277, 316, 362 | MISMATCH | give Berzelius3 No. 277 (6.42 PFLOP/s), Berzelius No. 316, Berzelius2 No. 362 |
| 251 | Sweden AI Factory: contract with Bull 21 April 2026, EUR 29.76M; installation "will start in 2026"; not operating ([1378]) | 13C-29 | verbatim; page names it Mimer AIF (renamed per 1377); NAISS with RISE | MATCH | none |
| 252 | Alice Recoque: AMD "MI430x", announced; not in ranks 1 to 300 | 13C-30 | 1375 "will be located ... MI430X"; not in TOP500 ranks 1 to 500 | MATCH | none |
| 254 | Statuses are EuroHPC's (E4) ([1375]); ranks and Rmax TOP500 ([1384]); MeluXina, Karolina, Vega, Deucalion A100; Discoverer 32 H200 | 13C-23 to -28 | 1375 pages agree; DAEDALUS (GH200) also on 1375 | MATCH | optional: mention DAEDALUS |
| 254 | Eni HPC7 (MI300A, No. 6), Alps (GH200, No. 10), Isambard-AI phase 2 (GH200, No. 15), Nebius ISEG2 (H200, No. 17), DeepL Mercury (No. 106) | 13C-46 | TOP500 pages 1 and 2: Nos. 6, 10, 15, 17, 106 agree | MATCH | none |
| 256 | 19 AI Factories and 13 antennas, free support for SMEs and start-ups ([1379]) | 13C-31 | 1379 verbatim | MATCH | none |
| 256 | "most older systems integrate AI Factories with 'AI-optimised' resources still to be added" ([1379]) | 13C-31 | wording is in 1376 (November 2025), not in 1379 | MISMATCH | cite 1376 and date it, or drop |
| 256 | Access modes: Playground 1 to 3 months; Fast Lane up to 50,000 GPU-hours, at most 3 months, 4 working days; Large Scale above 50,000, 3, 6 or 12 months, peer review, 10 working days, about twice a month; free for AI SMEs, pay-per-use for other industry; AI for Science mode free ([1380], [1381], [1382]) | 13C-32 | Fast Lane and Large Scale on 1381 and 1382; Playground terms are on the linked Playground call page (1 to 3 months, 2 working days), not on 1380 to 1382 | MATCH | add the Playground page as a source |
| 256 | On 4 December 2026 Leonardo Booster and LUMI-G unavailable (Large Scale); MareNostrum 5 ACC, JUPITER Booster, Arrhenius GPU, MeluXina GPU unavailable (Fast Lane); 4,644,864 and 339,000 GPU-hours; ratio 13.7 months | 13C-33 | pages verbatim; page itself states "minimum duration ... 12 months" | MATCH | add that the page says 12 |
| 258 | Largest allocation 6.6e24 FLOP at MFU 0.4 on H100 (66%), needs MFU 0.60; 50,000 GPU-hours 7.1e22 (0.7%) | 13C-45 | recomputed 6.62e24; 0.605; 7.12e22 | MATCH | none |
| 260 | Council Regulation (EU) 2026/150 defines AI gigafactory as large-scale facility for the complete lifecycle of very large AI models ([1372]) | 13C-34 | Art 2 definition: "complete lifecycle, from development to large-scale inference, of very large AI models" | MATCH | none |
| 260 | Union contributes up to 17% of CAPEX; "the consortium carries the rest and all operating costs" ([1372]) | 13C-34 | Article text: up to 17% of CAPEX; Participating States "shall at least match"; "remaining investment and the OPEX ... covered by the AI gigafactory Consortium" | MISMATCH | add the States' matching contribution |
| 260 | Recital 6: "at least, three to four times the number of the most advanced AI processors currently available in the most powerful AI factories" | 13C-35 | verbatim | MATCH | none |
| 260 | Call opened 30 July 2026; deadlines 30 December 2026 (Lot 2) and 4 February 2027 (Lot 1), extended in November; open on 4 December ([1373]) | 13C-35, -36 | call page: publication 30 July 2026; deadline notices 5.11 and 25.11.2026; status Open | MATCH | none |
| 260 | Up to seven gigafactories in at least seven Member States, selection early 2027, operations within 18 months, more than EUR 20bn private, bulk of public funds from next MFF ([1374]) | 13C-37 | verbatim | MATCH | none |
| 260 | Series cross-references: *AI Platform and Security* Ch 13, *AI Export Control* Ch 8, *AI Solver* Ch 24 ([3], [15], [16]) | n/a | Ch 13 "Infrastructure sovereignty" (agrees); Ch 24 "Europe's research base" (agrees); Ch 8 is "Services and remote access", Ch 4 is "When compute is elsewhere" | UNVERIFIABLE (Ch 8 topic) | check Chapter 4 vs 8 (see summary) |
| 351 | Compute used outside the Union subject to export-control review (*AI Export Control* Ch 8) ([15]) | n/a | Ch 8 says Regulation (EU) 2021/821 does not treat renting out compute as an export; sanctions prohibit HPC services to Russia and Belarus | UNVERIFIABLE | check wording against the volume |
| 363-443 | Sources list: 81 entries | n/a | all numbers exist in bibliography_13.md (78) or docs/29_references.md (3, 15, 16); author, year and title agree | MATCH | none |

Row count note: the table has 146 data rows; some rows bundle several sentences of one cell range (the sizing table, the energy table, the Young/Daly table, the 10^25 FLOP table), each recomputed cell by cell.
