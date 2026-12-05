# Fact-check, Chapter 14 (round 2), 2026-12-04

Scope: `docs/14_inference_hardware.md` at HEAD against `git diff 31eae10`, the ledger `research/claims_14.md` and `research/bibliography_14.md`. Pages re-opened this session: arXiv PDFs (DistServe 2401.09670, Splitwise 2311.18677, WaferLLM 2502.04563) with pdftotext; NVIDIA H200, LPX, Groq 3 LPX blog; Google Ironwood blog and TPU7x docs; Tom's Hardware; Lenovo LP2463; EP Legislative Observatory; Cerebras, Qualcomm, Intel, Nebius (SEC exhibit); MLPerf `inference_rules.adoc` (raw master); AI Act text from the Publications Office Cellar (Annex XI). The `bookengine` command is not installed in this sandbox, so `fetch_eu_law` could not be run; Annex XI was read from the Cellar XHTML instead. The chapter was not edited; `docs/29_references.md` was not touched.

## 1. Round-1 items

| Claim | Location | Verdict | Evidence |
|---|---|---|---|
| Mooncake ratio "about 720" vs 8,590/182 | Long-context section; ledger C14A-27 and header note | CORRECTED | Chapter gives only the two averages; ledger now says the paper prints 720, its own averages give about 47, do not use the ratio. |
| Splitwise/DistServe both name TTFT and TPOT | Two phases, para 1; C14B-37 | CORRECTED | Chapter: "The DistServe abstract names ... Splitwise uses TTFT and time between tokens" cited to 1405. Splitwise body uses TBT (confirmed in round 1). Ledger row corrected. |
| Ironwood GA "announced" | TPU row | CORRECTED | Blog (2025-11-06): "Ironwood ... will be generally available in the coming weeks". Chapter quotes this and says no GA notice was found. Docs page names tpu7x-standard-4t VM type, no GA label: matches "lists TPU7x as a machine type". |
| Nebius "plans" to offer LPX | TPU/SRAM row; future-statements paragraph | CORRECTED | Plans attributed to NVIDIA's release; Nebius letter cited as "adopted, no date". SEC exhibit: "first AI cloud to adopt NVIDIA Groq 3 LPX", no date. |
| Tom's "SRAM capacity main limitation" | Third reading | CORRECTED | Chapter now: "at trillion-parameter mixture-of-experts scale memory capacity becomes the main constraint" [1425]; article text matches ("becomes the main constraint"). C14B-10 notes the phrase is not in the article (quote column still shows the old paraphrase, marked paraphrase). |
| Xeon 6 row SKUs, "about 30", energy basis | CPU row; counter-position | CORRECTED (one residue) | Chapter names 6960P/6972P, 6732P about 4.8 s at 128 users, "toward single digits", "page lists TDP values and does not state how energy was derived". Lenovo text confirms all of it ("approaching 30 tokens/s/user with sub-200ms TTFT"; "1.9-2.0 second range"; "roughly 4.8 seconds"). Residue: the counter-position says "close to 30" and the ledger claim text C14B-45 still says "about 30" (the quote column says "approaching"). Prefer "approaching 30". |
| OEIL "latest step" | Sovereignty paragraph | CORRECTED | Chapter: "latest Parliament document recorded ... committee draft report of 17 November 2026"; page shows PE797.430 17/11/2026, status "Awaiting committee decision". |
| 10,996 tokens/s, speaker title, citation | Second reading | CORRECTED | Cited [1425]; "an NVIDIA presenter". Tom's: "Igor Arsovski, Nvidia's VP of hardware, flagged on stage as 'self-reported'"; so the title is now verified too (the chapter need not omit it). |
| Where the Gemma 4 run was served | Second reading; counter-position | CORRECTED | Chapter now states both: NVIDIA "in its own data centers" ([1423] text confirmed) and Tom's "private, pre-release Gemma 4 31B endpoint served through Google Cloud" (confirmed). |
| Sarathi 3.7x "up to" | Techniques table | CORRECTED | Table reads "up to 3.7 times". |
| Annex XI energy wording | "What binds" | NOW VERIFIED | Cellar text, Annex XI Section 1, point 2(e): "known or estimated energy consumption of the model ... where unknown, may be based on ... computational resources". Chapter's "no defined boundary, no per-token figure" holds. |
| SN50 announcement date; AI200 page | Table | CORRECTED | Chapter: "announcement date and shipment were not confirmed"; "the AI200 page was not re-verified". AI250 re-confirmed: "With 768 GB per card", "133 TB/s of effective memory bandwidth per card", status "Active", no date. |

## 2. Changed sentences, new numbers and grade changes

| Claim | Location | Verdict | Evidence |
|---|---|---|---|
| DistServe 1.6 to 7.4x over DeepSpeed-MII, "whose scheduling uses chunked prefill"; baselines author-run | Disaggregation, para 1 | OK | PDF: "Compared to DeepSpeed-MII, DistServe can sustain 1.6x-7.4x higher request rate"; "DeepSpeed-MII supports chunked-prefill". The range is the chatbot task over OPT-13B to 175B (MII cannot serve OPT-175B, per the PDF), so the 175B end is not included in it. |
| Splitwise: iso-cost design 1.4x throughput of H100 baseline on A100 nodes, 25% more power, twice the space | Disaggregation, para 2 | OK | PDF Fig. 18b text: "Splitwise-AA ... 1.4x more throughput than Baseline-H100, running at 25% more power, and 2x the space". Abstract 1.4x at 20% lower cost / 2.35x same power and cost unchanged. |
| H200 compute check: 1,979 TFLOPS dense FP8, about 412 FLOP/byte, crossover near batch 200, above the capacity limit of 26 | Worked example 2 | OK with note | Arithmetic right (1,979/4.8 = 412; 412/2 = 206). The NVIDIA page prints FP8 3,958 TFLOPS with footnote "2 With sparsity" and BF16 1,979 (also "with sparsity"); the dense FP8 figure 1,979 is the book's halving (Chapter 15's ledger says so for H100). The chapter says "(E3, peak, the same NVIDIA page)": add "dense is half of the printed 3,958". |
| DistServe/Dynamo/Splitwise "expected only as NVIDIA's statement" for 30x Dynamo | Disaggregation | OK | Blog marks "Projected performance subject to change" (round 1). |
| Reported factors "from 1.8 to 36.9 times" | Techniques para | OK | 1.8x (DeepSeek-V3 MTP TPS, round 1) to 36.9x (Orca). No 20 per cent figure remains in the text. |
| MLPerf table; TPOT "average interval between all the tokens" | Latency tiers | OK | `inference_rules.adoc` lines 266 to 271: all ten pairs agree; footnote text matches. |
| "The rule text on the percentile ... was not read" | Latency tiers, point 2 | OK but weak | The rules read this session state a 99% tail percentile for Server/Interactive (table, "Tail Latency 99%*", with an early-stopping penalty). The chapter's disclaimer is cautious, not wrong, but a comparison with Sarathi-Serve's P99 could now be made. |
| MLPerf v6.0: 24 organisations, no accelerators or thresholds named; table from master, not v6.0 tag | Latency tiers | OK | Page of 1 April 2026 (round 1); "no rules version stated" is true. |
| LPX rack 128 GB SRAM beside 12 TB DDR5 | Third reading | OK | LPX page: "128 GB of SRAM ... and 12 TB of DDR5 memory". |
| NVIDIA hands the KV cache over from Vera Rubin once per turn | Third reading | OK | Blog 1423: "Vera Rubin NVL72 handles prefill and hands off the KV cache once per turn. Groq 3 LPX uses this KV cache ... to perform the entire decode step". "The ledger does not say where it is held during decode" is a fair scope statement (the blog also lists an attention-FFN variant where Vera Rubin holds the KV cache). |
| Gemma 4 31B: charts dated 20 August 2026; graded E4 (was E1*) | Table; second reading; summary | OK | Grade change consistent in chapter and C14B-08; no E1* remains in the chapter. Quote and numbers verified in round 1. |
| WaferLLM moved to its own row; "E4 until venue and hardware access are checked"; WSE-2; 10 to 20x | Table, new row | OK | PDF: "Leveraging a wafer-scale accelerator (Cerebras WSE2) ... WaferLLM achieves 10-20x speedups" over A100 clusters. Grade E4 in chapter and C14B-50. Quote column remains paraphrase. |
| Roofline survey lowered to E5 for this use; "an unreviewed preprint" | Two phases | OK | Consistent with C14A-45 (E5 for this use). Round-1 content verified. |
| Usami: "abstract-level check", no grade for numbers | Table GPU row; third reading | OK | Consistent with ledger. Authors (SFSU, Argonne, Berkeley Lab) per round 1; arXiv metadata shows Usami, Vishwanath, Bethel. |
| Usami "first-generation GroqRack" | Third reading | OK | Ledger and round 1. |
| Mooncake pools "the CPU memory and SSDs" | Disaggregation | OK (unchanged substance) | Round 1. |
| Hansa Mutual under DORA; export control for cross-border compute | Hansa Mutual paragraph | OK | `docs/EXAMPLE_ORGANISATIONS.md` line 55: "DORA as an insurer ... export control for cross-border compute". |
| Art 26(6), Art 111(2), Art 53(1)(a), GDPR 46 wording trimmed | "What binds" | OK | Shortened wording keeps the round-1 verified meaning ("other law provides"; authorities on request). |
| Mimer, LUMI-AI, JUPITER, Gigafactories trimmed | Public compute | OK | Remaining statements are subsets of round-1 verified ones; "free access" and "up to seven" removed. |
| Intel Crescent Island: 160 GB LPDDR5X, sampling expected H2 2026, "wrote in October 2025", no confirmation as of 2026-12-04 | Table | OK | Release of 14 October 2025: "expected in the second half of 2026". "No confirmation found" is the researcher's search result, not checkable here. |
| Tier names Live, Completion, Deadline; YAML and glossary renaming | Tiers; profile; modes table | OK | Editorial (the book's own vocabulary), no sourcing issue. |

## 3. Bibliography (`research/bibliography_14.md`, 59 entries, unchanged since round 1)

All URLs resolved (HTTP 200) except: 1436 and 1437 (eur-lex returns 202 with a loader; text verified through Cellar), 1432, 1451 and 1449 (403 to curl; Intel and the SEC exhibit read via WebFetch, MLPerf rules read via raw.githubusercontent.com). arXiv and USENIX entries: authors, year and title match the pages (arXiv Llama 3 byline lists Grattafiori et al.; "Llama Team, AI @ Meta" is the paper's collective author form; acceptable).

| Entry | Verdict | Evidence |
|---|---|---|
| 1424 Tom's Hardware, "Nvidia's $20 billion Groq deal produces its first chip" | MISMATCH (title) | Page headline: "How Nvidia's $20 billion Groq 3 LPU deal reshapes the Nvidia Vera Rubin Platform: Samsung 4nm process serves as bedrock for SRAM-based AI accelerator chip" (published 2026-03-19). The bibliography title is the URL slug. |
| 1425 Tom's Hardware, "(August 2026)" | MINOR | Headline begins "Hot Chips 2026: Nvidia presents Groq 3 LPX architecture and unveils its first third-party inference benchmark"; published 2026-08-26 (add the date and prefix). |
| 1428 Cerebras, "Disaggregated Inference" | MISMATCH (title, author) | H1 "The GPU Is Being Split in Half", 26 March 2026, author Sarah Chieng; "Disaggregated Inference" is the URL slug. The date matches. |
| 1452 AMD ROCm URL `gpu-arch-specs.html` | MINOR | Redirects to `gpu-specs.html` (title "AMD GPU specifications"); resolves, but the canonical URL differs. |
| 1437 AI Act "consolidated version of 27 July 2026" with the OJ `eli/.../oj` URL | MINOR | The ELI URL is the original act; the consolidated text is a separate CELEX (02024R1689-20260727). Round 1 read the consolidated text through the tool. |
| 1417 Ironwood blog, title and date | OK | H1 "Announcing Ironwood TPUs General Availability and new Axion VMs to power the age of inference"; datePublished 2025-11-06. |
| 1425/1423/1421/1426/1418/1419/1420/1415/1416/1422 NVIDIA and Google pages | OK | Titles and years match the page titles (1416 live page, no date). |
| 1401 to 1414, 1433, 1434, 1459 (papers) | OK | Titles, authors, years match arXiv/USENIX metadata. |
| 1427, 1429 to 1431, 1435, 1438 to 1448, 1450, 1451, 1453 to 1458 | OK | Titles resolve and match (1430 title is flagged in the bibliography itself: page title "OpenAI partners with Cerebras"; the bibliography title "Cerebras partnership" is the slug, MINOR). |

## Remaining items for the author

1. Bibliography titles 1424, 1428, 1430 (and 1425 date) to be corrected by the editor of `bibliography_14.md`.
2. H200 FP8 dense = half of printed 3,958 (state it).
3. "approaching 30" for the Xeon counter-position and C14B-45 claim text.
4. Optional: the rules give 99% for Server/Interactive; "not read" can be replaced by the statement.
5. Not re-opened: Epoch, Artificial Analysis methodology, Orca/Mooncake figure detail, Usami numbers (abstract only).

## Tally

Round-1 items: 12 of 12 corrected in chapter and ledger (one residue: Xeon "about 30" in ledger claim text and "close to 30"). New or changed sentences checked: 22 OK (2 with note), 0 mismatches in the chapter. Bibliography: 59 entries, 5 issues (1424 and 1428 title mismatch; 1425, 1452, 1437 minor; 1430 minor). Quotes still marked paraphrase: C14B-09, C14B-10, C14B-50 (the first two now match the article text; WaferLLM abstract confirmed).
