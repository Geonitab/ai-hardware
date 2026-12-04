# Training hardware: what building a model demands {#training-hardware}

Training is the workload class **W1 Train**. It asks all five layers for everything at once: arithmetic from **L1 Silicon**, room for the model and its optimiser state in **L2 Memory**, traffic every step across **L3 Interconnect**, and, at the largest scale, a building and power (**L4 Facility**, **L5 Energy**) that may limit how many chips can run together. A *run* here is one full pre-training or large fine-tuning job; an MLPerf entry is a *benchmark result*. The chapter applies the **token ledger** to training (the record is Chapter 15) and grades every quantitative claim **E1** to **E5**. It tests **T0**, whether the **binding constraint** moves from arithmetic to memory, fabric, building and power; **T1**, whether fit beats rank; and **T3**, whether buildings are slower than chips. It touches **T5** through the question of who supplies the clusters on which European models are trained.

*Research question: What does a training run demand of compute, memory and fabric, how much of that does a large run use and lose, what can be compared and at what grade, and what do the size and the energy of a run mean for a European organisation that must decide whether to train, where and under which obligations?*

*Answer in brief: A run's demands can be computed in advance: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter. Large runs report 38% to 56% model FLOPs utilisation and are interrupted every few hours at 16,000 GPUs; the sources do not say which layer accounts for the lost share. MLPerf Training, the audited comparison this chapter found, times slices and almost never measures energy, so training energy has no common boundary. For a mixture of experts the AI Act guidelines leave the compute method open. 10^25 FLOP is about 12 days of all of JUPITER Booster under assumptions no allocation grants, and months to years on mid-range machines. Training is a small share of lifetime compute for organisations that do not release models; for developers the evidence is mixed. T0 is open, T1 is open and T3 has no evidence here either way.*

![Diagram of a training run's demands: model size and token count set compute and memory, and each parallelism family places its traffic on the scale-up or the scale-out fabric](images/diagram_13_training_demands.png)

*Figure 13.1: From model size and token count to compute, memory and fabric demand. Expert parallelism is drawn on the scale-up fabric, its preferred place; DeepSeek-V3 spans eight nodes with it, as the text notes.*

The chapter covers pre-training and large-scale fine-tuning of language models and leaves collectives (Chapter 11), inference (Chapter 14), the ledger record (Chapter 15), power and cooling (Chapter 16) and the AI Act duties (Chapter 22) to their chapters. Statuses are as of 4 December 2026. For MLPerf and the TOP500, E1 here means a result published under a stated method and audited or listed by the body that runs the benchmark; the submitter is a vendor or an operator, so neither meets the independence that T1's falsifier asks for.

## The argument in eight propositions

1. A run's compute, memory and traffic can be sized in advance, which fixes the class of cluster needed.
2. Large runs report 38% to 56% of peak arithmetic as model FLOPs utilisation (hardware FLOPs utilisation up to 58%). The sources do not say which layer accounts for the rest, and the reports are not like for like.
3. At 16,000 GPUs failure is a design input; effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less (E5), which operators meet by writing first to host memory.
4. MLPerf Training is the audited comparison this chapter found; it times slices, mixes silicon with software year and rarely measures energy.
5. Training energy is not published in comparable form; any figure is an estimate whose boundary must be stated.
6. "Training is a small share of lifetime compute" holds for the fleets measured and for organisations that do not release models; for developers of new models the evidence is mixed.
7. The AI Act counts cumulative training compute by a stated method that the guidelines do not settle for a mixture of experts; 10^25 FLOP is about 12 days of all of JUPITER Booster under stated assumptions.
8. European public systems have been used for mid-size runs (10^22 to 10^24 FLOP); no source examined documents a 10^25 run on one, and the AI Gigafactories are a call, not capacity.

## What a run demands: compute, memory and traffic

Kaplan et al. estimate the non-embedding training compute of a dense transformer as C ≈ 6N FLOP per training token, two for the forward pass and about four for the backward pass ([1301, Kaplan et al., 2020](29_references.md#source-1301)). Hoffmann et al. adopt 6ND for N parameters and D tokens and found it within 0.99 to 1.10 of their exact count for models of 73 million to 6.8 billion parameters ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). It reproduces Meta's figure for Llama 3 405B: 6 × 405 × 10^9 × 15.6 × 10^12 = 3.79 × 10^25 FLOP against 3.8 × 10^25 stated ([1312, Llama Team, 2024](29_references.md#source-1312)); the check is the book's arithmetic (E5). The rule omits embeddings and context-dependent terms, which Kaplan et al. flag for very long contexts, and was checked only on dense models.

For a mixture of experts, compute follows the activated parameters ([1310, Fedus et al., 2022](29_references.md#source-1310)). DeepSeek-V3 has 671 billion parameters of which 37 billion are activated per token, trained on 14.8 trillion tokens ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). 6ND on the activated parameters gives 3.29 × 10^24 FLOP; on the total parameters it gives 5.96 × 10^25, 18 times more and above 10^25. Both are derivations (E5): no source read states either as the rule for sparse models. Which one the AI Act's guidelines call for is the question of the thresholds section below.

For mixed-precision training with Adam, model state takes 2Ψ bytes for 16-bit parameters, 2Ψ for gradients and 12Ψ for optimiser states (a 32-bit parameter copy, momentum and variance), so 16Ψ bytes for Ψ parameters, before activations ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)). That is a recipe, not a law; DeepSeek-V3 keeps the Adam moments in BF16 ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)).

**A worked sizing.** Take a dense model of 70 billion parameters on 1.4 trillion tokens, the shape of Chinchilla (20 tokens per parameter) ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The utilisation of 0.4 is an assumption, near the 38% to 43% Llama 3 reports ([1312, Llama Team, 2024](29_references.md#source-1312)); 989 TFLOP/s is the dense BF16 peak that the Commission's guidelines use for the H100 ([1368, European Commission, 2025](29_references.md#source-1368)).

| Quantity | Arithmetic | Result | Grade |
|---|---|---|---|
| Training compute | 6 × 70 × 10^9 × 1.4 × 10^12 | 5.88 × 10^23 FLOP | E5 |
| Model state | 16 B × 70 × 10^9 | 1.12 TB; at least 14 accelerators of 80 GB with no headroom, more in practice, before activations | E5 |
| Accelerator-hours | 5.88 × 10^23 / (989 × 10^12 × 0.4 × 3,600) | 4.13 × 10^5 H100-hours | E5 |
| Wall clock, 1,024 GPUs | 4.13 × 10^5 / 1,024 / 24 | 16.8 days | E5 |
| Wall clock, 4,096 GPUs | 4.13 × 10^5 / 4,096 / 24 | 4.2 days | E5 |

The wall-clock rows assume linear scaling and no failures, which the next sections qualify. The script is in Appendix A, section A.13.1.

Parallelism spreads compute and state over chips, and each family puts a different load on the fabric. Chapter 11 owns collectives and topologies; the table gives each family's demand only.

| Family | What is split | Traffic | Where it wants to run | Source |
|---|---|---|---|---|
| Data, with ZeRO | The batch; replicas of the model | Gradient reduction of 2Ψ elements per device per step in the baseline and in ZeRO stages 1 and 2 (optimiser states, then gradients, partitioned); 3Ψ in stage 3, which also partitions parameters | Scale-out | ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)) |
| Tensor | Each layer | Two all-reduces per layer forward and two backward | Inside the scale-up domain; the source's rule is a degree up to the GPUs per server, and a 72-GPU rack enlarges the domain (the book's reading) | ([1305, Narayanan et al., 2021](29_references.md#source-1305)) |
| Pipeline | Layers into stages | Activations between consecutive stages; bubble time of (p−1)/m of ideal compute time | Across servers | ([1305, Narayanan et al., 2021](29_references.md#source-1305)), ([1307, Huang et al., 2019](29_references.md#source-1307)) |
| Expert | Experts over devices | All-to-all dispatch and combine; cost grows with the square root of the device count in GShard | The densest fabric available; DeepSeek-V3 spans eight nodes | ([1309, Lepikhin et al., 2020](29_references.md#source-1309)), ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) |
| Sequence or context (Ulysses design) | The sequence dimension | Two all-to-alls around attention; constant volume if sequence length and devices grow together | Scale-up; the head count bounds the degree of this design (the book's inference) | ([1330, Jacobs et al., 2023](29_references.md#source-1330)) |

With p pipeline stages and m micro-batches the bubble time is (p−1)/m of the ideal compute time, for a non-interleaved schedule with equal stage times; the idle share of the step is (p−1)/(m+p−1) ([1305, Narayanan et al., 2021](29_references.md#source-1305)). For 16 stages that is 19.0% at 64 micro-batches and 5.5% at 256 (assumed counts, the book's arithmetic, E5); interleaving divides the bubble by the number of chunks.

Real runs combine the families. Llama 3 405B used tensor 8, pipeline 16, context 1 and data 128 on 16,384 GPUs at 8,192 tokens, and context 16 and data 8 at 131,072 ([1312, Llama Team, 2024](29_references.md#source-1312)). DeepSeek-V3 used 16-way pipeline, ZeRO-1 data parallelism and 64-way expert parallelism over eight nodes with no tensor parallelism, dispatching each token to at most four nodes, and notes NVLink at 160 GB/s against 50 GB/s of InfiniBand ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). The expert traffic of that run therefore crosses the scale-out network. The sources support a weaker statement than a clean split: tensor traffic is the heaviest per layer and is placed inside the scale-up domain, expert traffic is placed on the densest fabric the layout allows, and the size of the scale-up domain shapes the layouts a cluster can run.

## Utilisation: what large runs reach and why reports do not compare

Model FLOPs utilisation (MFU, defined in Chapter 2) is observed model FLOP/s over theoretical peak; hardware FLOPs utilisation (HFU) also counts recomputed activations ([1313, Chowdhery et al., 2022](29_references.md#source-1313)). Every row below is developer-reported (E4) unless marked.

| Run | Year | Hardware and scale | Reported | Limitation |
|---|---|---|---|---|
| PaLM 540B | 2022 | 6,144 TPU v4 | MFU 46.2%, HFU 57.8% ([1313, Chowdhery et al., 2022](29_references.md#source-1313)) | Comparison rows for other models are PaLM's recomputations |
| Megatron-LM, 1T | 2021 | 3,072 A100 | 502 PFLOP/s, 52% of peak per GPU, a throughput share and not a stated MFU ([1305, Narayanan et al., 2021](29_references.md#source-1305)) | NVIDIA's own system; a time estimate, not a completed run |
| Megatron-LM, sequence parallelism | 2022 | A100; 2,240 GPUs for 530B | MFU 41.5% to 56.3%; 54.2% at 2,240 GPUs; HFU up to 57.0% ([1304, Korthikanti et al., 2022](29_references.md#source-1304)) | Vendor-run |
| OPT-175B | 2022 | 992 A100 | 147 TFLOP/s per GPU, 47% of 312 (E5, the book's derivation) ([1314, Zhang et al., 2022](29_references.md#source-1314)) | No MFU stated |
| BLOOM 176B | 2022 | 384 A100 | 156 TFLOP/s, about half of peak ([1315, BigScience Workshop, 2022](29_references.md#source-1315)) | Fastest configuration, not the run average |
| MegaScale, 175B | 2024 | 12,288 Ampere GPUs | MFU 55.2%, down from 59.1% as GPUs grow at fixed batch ([1319, Jiang et al., 2024](29_references.md#source-1319)) | Production MFU not reported |
| Llama 3 405B | 2024 | 8,192 and 16,384 H100 | BF16 MFU 43%, 41% and 38% at 131,072 tokens; 430, 400 and 380 TFLOP/s ([1312, Llama Team, 2024](29_references.md#source-1312)) | Peak value not stated; the TFLOP/s are 43.5%, 40.4% and 38.4% of 989, so the 41% does not follow from 989 |
| Olmo 3 | 2025 | H100 | About 43% (7B) and 41% (32B) ([1316, Olmo Team, 2025](29_references.md#source-1316)) | Denominator not quoted |
| DeepSeek-V3 | 2024 | 2,048 H800, FP8 | No MFU; 343 TFLOP/s per GPU averaged over the 2.664 million pre-training GPU-hours (E5; 328 on the 2.788 million total) ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) | Not an MFU: FP8 and BF16 mixed, H800 peak not read |
| Llama 4 Behemoth | 2025 | 32K GPUs, FP8 | 390 TFLOP/s per GPU ([1328, Meta, 2025](29_references.md#source-1328)) | No GPU model, peak or MFU; "still training" in April 2025, later status not verified |

The highest stated MFU is 56.3% (Korthikanti et al., A100), then 55.2% (MegaScale); the lowest are the large open reports on H100 at 38% to 43%. The 57.0% and 57.8% figures are HFU. The sources examined contain no measurement of an LLM training run's MFU by a party independent of its developer.

Five things keep the numbers apart. The formula differs (PaLM's 46.2% is 45.7% without attention FLOPs ([1313, Chowdhery et al., 2022](29_references.md#source-1313)), and several reports do not state theirs). The denominator differs: a reseller's copy of NVIDIA's September 2022 H100 datasheet shows 2,000 TFLOP/s "with sparsity" and says the figure is half without ([1388, NVIDIA, 2022](29_references.md#source-1388)), so a utilisation against the sparse figure is half of one against the dense. The precision differs: the GH200 datasheet gives 1,979 TFLOP/s dense for FP8 against 990 for BF16 ([1389, NVIDIA, 2025](29_references.md#source-1389)), so the same FLOP/s is half the MFU against an FP8 peak, and DeepSeek-V3 and Llama 4 train in FP8. The scope differs: a best configuration or a whole run. The scale differs: Llama 3's MFU fell from 43% to 41% when the batch per data-parallel group had to shrink to hold 16 million tokens per batch ([1312, Llama Team, 2024](29_references.md#source-1312)). An MFU says how well one configuration used its chips; it does not rank the chips.

Dividing 3.8 × 10^25 FLOP by the 30.84 million H100 GPU-hours on Meta's model card ([1342, Meta](29_references.md#source-1342)) gives 342 TFLOP/s per GPU over the run (E5), 34.6% of 989 and below the paper's 380 to 430 and below the 38% floor of the stated range. The sources do not explain the gap; lost time is one reading, the book's inference. For T0 this limits what can be said. A run at 40% of peak shows that peak arithmetic is not what runs achieve. It does not show which layer limits them: achievable matrix throughput sits below peak (power-capped clocks, kernels bound by memory in **L2 Memory**, non-matrix operations), and no source decomposes the remaining 60% into those, communication, pipeline idle time, imbalance and restarts. A decomposition of step time into compute, memory, collective and idle time would settle it, and none was found.

## Failures and checkpoints at scale

In a 54-day snapshot of Llama 3 405B pre-training on 16K H100, Meta recorded 466 job interruptions, 47 planned and 419 unexpected; about 78% of the unexpected ones were attributed to confirmed or suspected hardware, manual intervention was needed three times, and effective training time stayed above 90% (E4) ([1312, Llama Team, 2024](29_references.md#source-1312)). That is 7.8 unexpected interruptions a day, one every 3.1 hours, or one per roughly 50,000 GPU-hours (E5, assuming all 16,384 GPUs ran throughout). The paper's root-cause table needs a correction: the printed 30.1% for faulty GPU should be 35.3% (148 of 419), and the printed GPU share of 58.7% follows the printed percentages; from the counts the six GPU-named categories (148, 72, 19, 17, 6, 6) total 268, or 64.0%. Other operators report in other units: OPT-175B on 992 A100 had at least 35 manual restarts in about two months ([1314, Zhang et al., 2022](29_references.md#source-1314)); BLOOM on 384 A100 saw one to two GPU failures a week, absorbed by four spare nodes ([1315, BigScience Workshop, 2022](29_references.md#source-1315)); MegaScale restarted more than 100 times on more than 10,000 GPUs ([1319, Jiang et al., 2024](29_references.md#source-1319)). Meta's cluster study puts the node failure rate at 6.50 per 1,000 node-days on a 16K-GPU A100 cluster and projects a mean time to failure of 1.8 hours for a 16,384-GPU job and 0.23 hours for 131,072 GPUs (E2; an extrapolation from a failure model) ([1322, Kokolis et al., 2025](29_references.md#source-1322)). Its rate implies 13.3 node failures a day on 2,048 nodes, 1.7 times the Llama 3 interruption rate; node failures against job interruptions, A100 against H100 and different periods mean the two are not merged. Silent data corruption, a wrong result without an error, is 6 of the 419; the wider evidence is on CPUs ([1317, Dixit et al., 2021](29_references.md#source-1317)), ([1318, Hochschild et al., 2021](29_references.md#source-1318)). Chapter 23 owns reliability in operation.

**Checkpoint arithmetic.** A checkpoint of a 405-billion-parameter dense model holding the 32-bit parameter copy and the two Adam moments (12 bytes per parameter) is 4.86 TB; with the full 16 bytes 6.48 TB, or 297 to 396 MB per GPU over 16,384 GPUs, inside the 1 MB to 4 GB per GPU that Llama 3 reports. Its storage was a 240 PB file system with 2 TB/s sustained and 7 TB/s peak, and checkpoint writes were bursty ([1312, Llama Team, 2024](29_references.md#source-1312)). At 2 TB/s, which no single job gets on a shared system, 4.86 TB takes 2.4 s; at 100 GB/s, 49 s; at 10 GB/s, 486 s (E5).

For write cost δ, mean time to failure M and restart time R, Kokolis et al. use checkpoint intervals they name after Young and Daly ([1322, Kokolis et al., 2025](29_references.md#source-1322)); the primary papers were not read. The first-order rule gives an interval τ = √(2δM) and a lost fraction of about δ/τ + τ/(2M), plus R/M. It holds when δ and τ are small against M. The table therefore also gives the exact value for exponential failures, effective time = τ / (M e^(R/M) (e^((τ+δ)/M) − 1)), at the best interval (E5; the book's derivation, with a 5-minute restart assumed).

| Case | First-order interval | First-order effective time | Exact best interval | Exact effective time |
|---|---|---|---|---|
| M = 1.8 h, write 300 s | 33 min | 0.65 | 30 min | 0.69 |
| M = 2.5 h, write 10 s | 7 min | 0.92 | 7 min | 0.92 |
| M = 3.1 h (Llama 3 observed), write 300 s | 43 min | 0.74 | 40 min | 0.76 |
| M = 3.1 h, write 60 s | 19 min | 0.87 | 19 min | 0.88 |
| M = 3.1 h, write 30 s | 14 min | 0.90 | 13 min | 0.90 |
| M = 3.1 h, write 10 s | 8 min | 0.93 | 8 min | 0.93 |

The second row agrees with Kokolis et al., who find that an effective training time ratio of 0.9 at about 12,000 GPUs needs a write overhead of about 10 seconds (an analytical model on A100 clusters). The Llama 3 rows are derived (E5): at the observed rate, effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less, if Meta's metric is defined like this model's. Writing 4.86 TB in 30 seconds needs about 160 GB/s for one job, 8% of the 2 TB/s that Llama 3's whole file system sustained, and the operators wrote first to memory: MegaScale writes each worker's state to host memory, resumes training and moves it to storage in the background ([1319, Jiang et al., 2024](29_references.md#source-1319)); Google replaced periodic writes to persistent storage with redundant in-memory copies and raised the goodput of its largest Gemini job from 85% to 97% ([1321, Gemini Team, 2023](29_references.md#source-1321)); PyTorch's distributed checkpointing offers an asynchronous save ([1329, PyTorch, 2026](29_references.md#source-1329)). The requirement is a write time to host memory with a drain rate to storage that keeps up, and software that overlaps them; peak storage bandwidth is a sizing item, not the specification.

Llama 3 also reports instant power swings of tens of megawatts when all GPUs wait for a checkpoint or restart together, a developer statement without data (E4) ([1312, Llama Team, 2024](29_references.md#source-1312)). For scale, 16,384 GPUs at the DGX H100 node maximum of 1.275 kW draw about 21 MW (E5), so a swing of tens of megawatts is of the order of the whole IT load of the job. No source examined measures a training load profile; Chapter 16 takes up the grid side.

## MLPerf Training: the audited comparison and its limits

MLPerf Training measures wall-clock time to a stated quality target; the Closed division requires the reference model and the Available category admits only components that can be bought or rented ([1336, MLCommons](29_references.md#source-1336)). Results are E1 in the sense stated above. The v5.0 round of 4 June 2025 introduced Llama 3.1 405B pre-training ([1334, MLCommons, 2025](29_references.md#source-1334)); v6.0 of 16 June 2026 had 24 submitters and 95 systems ([1333, MLCommons, 2026](29_references.md#source-1333)); v6.1 of 16 November 2026 had 153 systems and 250 results, with the largest Closed systems at 10,240 GPUs and 8,192 TPU7x chips, and retired the 405B benchmark because large dense models "are no longer representative of large-scale pretraining" ([1331, MLCommons, 2026](29_references.md#source-1331)), ([1332, MLCommons, 2026](29_references.md#source-1332)). The last dense-model results are those of v6.0. The search covered MLPerf Training only; other audited comparisons, such as an operator's peer-reviewed utilisation study, were not searched.

The limits are specific.

- **A slice, not a run.** The 405B benchmark resumes from the fully trained Hugging Face checkpoint and stops at a validation log perplexity of 5.6; the median of three runs counts ([1338, Liu et al., 2025](29_references.md#source-1338)), ([1337, MLCommons](29_references.md#source-1337)).
- **Who runs it.** Reading the dashboard's submitter field, entries come mostly from vendors and cloud partners on their own systems at sizes they choose (the book's reading of [1335, MLCommons, 2026](29_references.md#source-1335)). The Llama 3.1 405B rows of v5.0, v5.1 and v6.0 are all NVIDIA-based; no AMD or Google result exists for it, and none for DeepSeek-V3 on AMD. Absence is not evidence of a gap.
- **Precision.** The rules require the lowest precision used to be logged only from v6.1 ([1337, MLCommons](29_references.md#source-1337)); the v5.0 rows carry no precision field, and none is claimed for them.
- **Software year.** On the same 512-GPU GB200 configuration the time fell from 121.76 minutes in v5.0 to 84.94 in v5.1, 30.2% less, with newer software and no hardware change. Two v5.0 submitters on the same hardware differ by 0.55% (121.76 and 121.09) ([1335, MLCommons, 2026](29_references.md#source-1335)).
- **Energy.** MLPerf Power is optional. The dashboard holds five energy-measured Closed training rows since v5.0, none for Llama 3.1 405B or DeepSeek-V3 ([1335, MLCommons, 2026](29_references.md#source-1335)); its boundary is the system under test, and PUE is excluded by design ([1340, Tschand et al., 2025](29_references.md#source-1340)).

| Accelerator | Round | Submitter | Minutes to target | Note |
|---|---|---|---|---|
| H100 SXM5 80 GB | v5.0 | NVIDIA | 269.12 | NeMo 25.01; 64 nodes of 8 |
| H200 SXM 141 GB | v5.1 | Nebius | 237.61 | NeMo 25.01; cloud |
| GB200 | v5.0 | NVIDIA | 121.76 | NeMo 25.04; 128 nodes of 4 |
| GB200 | v5.0 | CoreWeave, IBM, NVIDIA | 121.09 | Cloud |
| GB200 | v5.1 | NVIDIA | 84.94 | NeMo 25.09 |
| GB300 | v5.1 | NVIDIA | 64.61 | |
| GB300 | v6.0 | NVIDIA | 58.34 | nvfp4 recorded |

Source for all rows: ([1335, MLCommons, 2026](29_references.md#source-1335)); Llama 3.1 405B, 512 accelerators, E1 (audited, vendor-run). The closest same-round, same-size pair is H100 and GB200 in v5.0: 269.12 against 121.76 minutes, a ratio of 2.21 (derived from E1 times). It compares two NVIDIA submissions with different NeMo releases (25.01 and 25.04), so it is not shown to be a silicon effect. If software alone had cut the time as much between these two as between v5.0 and v5.1 on GB200 (a factor of 1.43), the silicon-only ratio would be 1.54; the silicon share therefore lies between about 1.5 and 2.2 (E5, the book's inference). Across rounds the ratios (2.80 for H200 over GB200, 3.68 over GB300, 4.61 for H100 in v5.0 over GB300 in v6.0) mix silicon, software, precision and submitter and stop meaning one thing.

Two comparisons across chip families exist, both on other benchmarks. On DeepSeek-V3 in v6.1, 8,192 GB300 took 1.53 minutes and 8,192 TPU7x 1.70, 11% apart, both vendor-run, Google on a single interconnect slice, with no energy or cost. On the 8B benchmark at eight accelerators, vendor-tuned, the AMD MI355X took 86.84 to 92.83 minutes in v6.0 against 82.21 to 85.37 for B200, 5.6% to 8.7% longer. In v6.1 it took 72.94 to 78.34 minutes, inside the 69.68 to 78.25 range of eight B300, so that gap had closed; the 8-accelerator GB300 rows (52.40 to 63.68) and Rubin rows (36.24 to 38.22) stayed faster. A 128-accelerator MI355X entry took 14.07 minutes (Crusoe, cloud, over Ethernet) ([1335, MLCommons, 2026](29_references.md#source-1335)). This is audited evidence on one small, vendor-tuned benchmark without energy; it does not test fit across W1 at scale.

## Training energy: a worked example and what is published

### Worked example: the energy and time of a stated run on two generations

The run is the Llama 3.1 405B slice of MLPerf Training on 512 accelerators, H100 against GB200, both in v5.0. The times are E1. No audited energy exists for this benchmark, so the energy is built from vendor ratings (E3): an estimate (E5), not a measurement, for a slice and not a full run. The ratings are rated ceilings or nominal design figures, not guaranteed bounds. The H100 input is 10.2 kW maximum for a DGX H100 node of eight GPUs, 1.275 kW per GPU, excluding switches and cooling ([1356, NVIDIA](29_references.md#source-1356)); the submission's node is assumed to be of that class. The GB200 input is about 120 kW nominal for an NVL72 rack of 72 GPUs, 1.667 kW per GPU, including NVLink switch trays and Grace CPUs but not the cooling plant or scale-out network ([1359, NVIDIA](29_references.md#source-1359)); NVIDIA later gives 125 kW provisioned, and 90 kW with a software power limit, vendor-reported for an inference workload ([1392, NVIDIA, 2026](29_references.md#source-1392)). The measured anchor is a GPT-3 run in v4.0 on 512 H100 that drew about 973 W per GPU at the AC system boundary ([1335, MLCommons, 2026](29_references.md#source-1335)): E1 for its own run, E5 as applied here, because the benchmark, round and software year differ.

```python
"""Energy bracket for the MLPerf Training Llama 3.1 405B slice on 512 accelerators.
Time: derived from E1 (MLPerf Training, Closed, Available; source 1335). Power: E3 ratings
(1356, 1359, 1392) or one E1 measurement of another run (1335). Results: E5, estimates.
They are not measurements and not a full training run."""

N = 512  # accelerators in each submission
MINUTES = {"H100 v5.0": 269.12, "GB200 v5.0": 121.76}
KW = {  # kW per accelerator and where the boundary lies
    "H100 node maximum": (10.2 / 8, "DGX H100 node maximum: no switches"),
    "H100 measured, other run": (0.973, "system under test, GPT-3 v4.0, 512 H100"),
    "GB200 rack provisioned": (125 / 72, "NVL72 rack provisioned: includes NVLink trays, Grace"),
    "GB200 rack nominal": (120 / 72, "NVL72 rack nominal design figure"),
    "GB200 rack limited": (90 / 72, "NVL72 with software power limit (vendor-reported)"),
}
PAIRS = [("H100 node maximum", "GB200 rack provisioned"),  # ratings against ratings
         ("H100 measured, other run", "GB200 rack nominal")]  # measured against nominal

def kwh(label):
    run = label.split()[0] + " v5.0"
    return N * KW[label][0] * MINUTES[run] / 60

for label, (kw, boundary) in KW.items():
    print(f"{label:26s} {N * kw:6.1f} kW {kwh(label):6.0f} kWh  [{boundary}]")
print(f"time ratio H100/GB200, same round: {MINUTES['H100 v5.0'] / MINUTES['GB200 v5.0']:.2f}")
for a, b in PAIRS:
    print(f"energy ratio {a} / {b}: {kwh(a) / kwh(b):.2f}")
print(f"sensitivity, GB200 limited to 90 kW: {kwh('H100 node maximum') / kwh('GB200 rack limited'):.2f}"
      f" and {kwh('H100 measured, other run') / kwh('GB200 rack limited'):.2f}")
print(f"eight whole racks at 125 kW: {8 * 125 * MINUTES['GB200 v5.0'] / 60:.0f} kWh")
```

| Boundary pair | H100 side | GB200 side | Energy ratio | Direction of bias |
|---|---|---|---|---|
| Ratings against ratings | DGX H100 node maximum, 652.8 kW, 2,928 kWh | NVL72 rack provisioned at 125 kW, 888.9 kW, 1,804 kWh | 1.62 | Each side is a ceiling that overstates draw by an unknown amount. The rack figure includes 72-GPU switch fabric and Grace CPUs that the node figure excludes, which lowers the ratio |
| Measured against nominal | 973 W per GPU from another run, 498.2 kW, 2,234 kWh | NVL72 nominal at 120 kW, 853.3 kW, 1,732 kWh | 1.29 | The H100 figure is an AC wall measurement of an older benchmark; the GB200 figure is a design figure. Direction unknown |

The time is 2.21 times shorter on the newer part; the energy ratio is between about 1.3 and 1.6 for the two like-for-like pairs (E5), because a GB200 draws more per accelerator at the rack boundary (1.667 kW, or 1.736 kW provisioned) than the DGX H100 does at the node boundary (1.275 kW). At the 90 kW limit the GB200 slice would take 1,299 kWh and the ratios would be 2.25 and 1.72. The submission is recorded as 128 nodes of four GPUs, described as eight NVL72 racks; eight racks hold 576 GPU positions and the run used 512, so the per-GPU attribution is used, and eight whole racks at 125 kW would be 2,029 kWh. The H100 at its 700 W board power (1,608 kWh, accelerator only) is not set against a GB200 rack, because the boundaries differ.

Not comparable: facility overhead, absent from both; the software; the unrecorded precision; the submitter, in both cases the vendor; the task, since a slice that stops at a perplexity target is not the time or energy to train a model; and the scale. The H100 slice used 2,296 GPU-hours, 0.0074% of the 30.84 million that Meta reports for the whole 405B run on that GPU type ([1342, Meta](29_references.md#source-1342)), about eight minutes of the full 16,384-GPU cluster (E5). The longer script, with the v5.1 and v6.0 rows, is in Appendix A, section A.13.3.

### Training energy as published

No published figure covers the energy of Llama 3.1 405B. Meta's model card gives 30.84 million H100 GPU-hours for it and 8,930 t CO2eq location-based, on a basis of peak power capacity per GPU adjusted for power usage efficiency, with no PUE, grid factor or MWh (E4) ([1342, Meta](29_references.md#source-1342)). The book's arithmetic gives 21.6 GWh at 700 W per GPU, 30.0 GWh at the 973 W anchor and 39.3 GWh at the node maximum, all before facility overhead (E5); Appendix A, section A.13.3, derives the training terms of the ledger from them as a pre-view of Chapter 15. As a cross-check, the 1,287 MWh that Patterson et al. estimate for GPT-3, including a PUE of 1.10 ([1323, Patterson et al., 2021](29_references.md#source-1323)), scaled by the FLOP ratio (121) and by the FLOP/s per watt of an H100 over a V100 (7.7 at 400 TFLOP/s, 6.5 at the run average of 342) gives 20 to 24 GWh including PUE, against 21.6 before it: the same order (E5).

| Report | What is published | Boundary | Grade |
|---|---|---|---|
| Llama 3.1 card ([1342, Meta](29_references.md#source-1342)) | 30.84M GPU-hours (405B); emissions; no MWh | Peak GPU capacity adjusted for PUE | E4 |
| Llama 4 card ([1343, Meta](29_references.md#source-1343)) | 7.38M GPU-hours (Scout 5.0M, Maverick 2.38M); 1,999 t CO2eq | Same wording | E4 |
| BLOOM ([1344, Luccioni, et al., 2022](29_references.md#source-1344)) | 433,196 kWh = 1,082,990 GPU-hours × 400 W; idle adds 256,646 kWh | GPU TDP only; no PUE; CPUs excluded | E5 |
| OLMo 7B ([1346, Groeneveld, et al., 2024](29_references.md#source-1346)) | 239 MWh | Node power measured every 25 ms, times nodes, times PUE 1.1; a lower bound | E4 |
| GPT-3 ([1323, Patterson et al., 2021](29_references.md#source-1323)) | 1,287 MWh | 330 W per V100 (OpenAI-measured) × PUE 1.10 (OpenAI-told), 10,000 V100 for 14.8 days; outside estimate | E5 |
| DeepSeek-V3 ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) | 2.788M H800 GPU-hours; USD 5.576M at an assumed USD 2 per GPU-hour | No energy; excludes research and ablations | E4 |
| gpt-oss-120b ([1348, OpenAI, 2025](29_references.md#source-1348)) | 2.1M H100-hours | No energy or FLOP | E4 |
| Mistral Large 2 ([1349, Mistral AI, 2025](29_references.md#source-1349)) | 20.4 kt CO2e over 18 months of use, with embodied impacts | Life cycle; not training energy | E4 |

The units differ (GPU-hours, MWh, tonnes of CO2e, dollars) and so do the boundaries: peak capacity with a PUE factor, TDP alone, measured node power with an assumed PUE, accelerator power with a stated PUE. The MWh figures are not comparable.

The AI Act does not fix the boundary. Annex XI, Section 1, point 2 requires providers of general-purpose AI models to document "(d) the computational resources used to train the model (e.g. number of floating point operations), training time, and other relevant details" and "(e) known or estimated energy consumption of the model", and allows energy to be estimated from the computational resources where it is unknown ([1350, European Union, 2024](29_references.md#source-1350)). Article 53(1)(a) makes this documentation available to the AI Office and national competent authorities upon request; the only public item is the summary of training content under Article 53(1)(d). The Code of Practice's Model Documentation Form asks for energy in MWh to two significant figures with a methodology, allows "N/A" where a compute or hardware provider has not supplied the information, and is written for the absence of a delegated act under Article 53(5) ([1353, European Commission, 2025](29_references.md#source-1353)); no such act was found. Until a method or standard sets the boundary, energy figures from different developers are a list of methods, not a ranking.

## The counter-position: training is a small share of lifetime compute

The counter-position is best stated per served token. A model's training cost is fixed once and every token it serves divides it, so for a model in broad use inference hardware comes to dominate spend and the buyer's attention belongs to Chapter 14. The Chinchilla authors argue that a large model's energy cost "is amortized through its usage for inference and fine-tuning" ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). Measured shares support it for the fleets they cover. Google reported that machine learning was 10% to 15% of its total energy in each of the three years before February 2022, split three fifths inference and two fifths training ([1324, Patterson, 2022](29_references.md#source-1324)). Meta's AI power capacity divided roughly 10:20:70 across experimentation, training and inference ([1325, Wu et al., 2022](29_references.md#source-1325)). Patterson et al. repeat, second-hand (E5), 2019 claims by NVIDIA and Amazon that 80% to 90% of machine learning workload is inference ([1323, Patterson et al., 2021](29_references.md#source-1323)).

The evidence depends on three choices: the definition (the final run, or all research and experimental runs), the unit (energy, capacity, FLOP or money) and the year. The fleet figures predate large language model serving at scale and concern recommendation, search and translation; the Google blog states no boundary, and Meta's figure is capacity, not energy. Against the counter-position for a developer, Epoch estimates that OpenAI's 2024 cloud compute cost about USD 5 billion for research and development against about USD 2 billion for inference, with the final GPT-4.5 run at about USD 386 million ([1326, You, 2025](29_references.md#source-1326)). That derives from press reports that Epoch says "should not be considered completely reliable", measures rental cost, not energy, and covers one firm in one year (E5). Epoch also finds final training runs were 9.6% of research and development compute spending at OpenAI in 2024, 22.6% at MiniMax and 12.3% at Z.ai ([1327, Denain & Wu, 2026](29_references.md#source-1327)); that compares the final run with research, not training with inference. Two sources that might give a recent split, an Epoch note on OpenAI's 2025 compute and the International Energy Agency's report, could not be opened or confirmed in this session.

The answer is scoped. For an organisation that does not release a model the counter-position holds: its training demand is the fine-tuning of Mode 4 and is small beside serving. For a developer of new models the evidence is mixed, fleet shares from before the serving boom on one side and one E5 estimate for one lab in 2024 on the other, and no measurement of the ratio for a recent frontier model was found. The chapter's result for proposition 6 is "mixed, not measured for recent frontier models".

## Thresholds: what the AI Act counts and what 10^25 FLOP takes

This section describes implications and is not legal advice; Chapter 22 owns the duties. The text is Regulation (EU) 2024/1689 (the AI Act) in the consolidated version of 27 July 2026, read through the Publications Office's Cellar service ([1367, European Union, 2026](29_references.md#source-1367)). Article 51(2) presumes a general-purpose AI model to have high impact capabilities when the cumulative computation used for its training, measured in floating point operations, is greater than 10^25; Article 51(3) empowers the Commission to amend that threshold by delegated act. Under Article 52(1) the provider notifies the Commission without delay and within two weeks after the requirement is met or it becomes known that it will be met, so the duty can arise before training ends; the guidelines say compute is planned and allocated in advance. Article 52(2) lets the provider present, with the notification, sufficiently substantiated arguments that the model does not present systemic risk, so the presumption is rebuttable.

The Commission's guidelines C(2025) 7719 of 19 November 2025 supply the counting rules ([1368, European Commission, 2025](29_references.md#source-1368)). An indicative criterion for a general-purpose AI model is training compute above 10^23 FLOP with the ability to generate language, text-to-image or text-to-video; it is indicative, not a legal threshold and not a threshold for any duty. Cumulative training compute covers pre-training, synthetic data generation (discarded samples included), fine-tuning and weight merging; evaluation, red teaming, distillation parents, reward models and the recomputation of activations need not be counted. Any method is accepted within an overall error margin of 30%; two are named, hardware-based, C = N × L × H × U (units, seconds, peak FLOP/s, utilisation), and architecture-based. All operations count equally whatever the precision. A downstream modifier becomes a provider only if the modification changes generality, capabilities or systemic risk, for which the indicative criterion is modification compute above one third of the original's, or, if that is unknown, one third of 10^25 (3.3 × 10^24) with systemic risk and one third of 10^23 (3.3 × 10^22) otherwise.

**Dense and sparse models.** The architecture-based approach defines compute as the number of full passes times the operations per full pass (paragraph 128). Paragraph 129 gives C ≈ 6·P·D "for some dense large language models based on the transformer architecture", where P is "the total number of model parameters"; footnote 14 qualifies "large" for the context term, and the guidelines contain no treatment of a mixture of experts. For a dense model total and activated parameters coincide. For DeepSeek-V3, read literally, P gives 5.96 × 10^25 FLOP, above the presumption; counted as operations per pass on the activated parameters it is 3.29 × 10^24, a third of it. The estimate depends on that reading, which the guidelines do not settle (E5); the hardware-based method counts the hardware used and does not depend on it.

On status, Regulation (EU) 2026/1744 (the Digital Omnibus on AI) amends neither Articles 51 to 55 and 101 nor Annexes XI to XIII ([1366, European Union, 2026](29_references.md#source-1366)), and Article 111(3) stands: providers of general-purpose AI models placed on the market before 2 August 2025 must comply by 2 August 2027 (*expected*, a decided instrument). No delegated act amending the 10^25 figure and no list under Article 52(6) was found; the Code of Practice signatory list is a different list ([1371, European Commission, 2026](29_references.md#source-1371)). Any revision date is *speculation*. For comparison, the United States' Executive Order 14110 set interim reporting conditions at 10^26 operations and is listed as rescinded on 20 January 2025; no current US threshold is stated here ([1390, Biden, 2023](29_references.md#source-1390)), ([1391, Trump, 2025](29_references.md#source-1391)).

The table gives what 10^25 FLOP takes on stated chips: chip-hours are 10^25 / (peak × MFU × 3,600) (E5), at the dense BF16 peak, with the machine used whole by one job and no failures, which no allocation permits. It omits AMD and Google parts because no AMD or TPU datasheet is in this chapter's sources.

| Chip and dense BF16 peak | Chip-hours at MFU 0.3, 0.4, 0.5 | Days at MFU 0.4 on a stated machine |
|---|---|---|
| A100, 312 TFLOP/s ([1387, NVIDIA, 2021](29_references.md#source-1387)) | 29.7M, 22.3M, 17.8M | Leonardo, 13,824 A100: 67 days. Berzelius Ampere, 752 A100: 1,233 days (3.4 years) |
| H100, 989 TFLOP/s ([1368, European Commission, 2025](29_references.md#source-1368)) | 9.4M, 7.0M, 5.6M | 16,384 H100, the Llama 3 scale: 17.9 days. 512 H100, the MLPerf size: 571 days (1.6 years) |
| GH200, 990 TFLOP/s ([1389, NVIDIA, 2025](29_references.md#source-1389)) | 9.4M, 7.0M, 5.6M | JUPITER Booster, about 24,000: 12.2 days. Arrhenius, 1,528: 191 days (0.52 year) |

The 12.2 days assume that one job holds the whole of JUPITER Booster, the highest-ranked European system on the November 2026 TOP500 (No. 5), at an assumed MFU of 0.4 (never evidenced for GH200 at that scale; the MFU evidence is A100, H100 and TPU v4), with no failures, at the dense BF16 peak. It is a bound that no allocation grants, not a capability claim. At equal utilisation the H100 needs 3.2 times fewer chip-hours than the A100. Llama 3 405B, at 3.8 × 10^25 FLOP, is 3.8 times the presumption, and DeepSeek-V3 is a third of it on activated parameters and 6 times it on total parameters (E5). Epoch's published files list models with a stated training compute in a single column: at least 10^25 FLOP for 25 models in its large-scale file, 26 in the notable file and 28 in the all-models file (two of the 28 are versions of GPT-4), and 4 at or above 10^26 in each; the filter is in Appendix A, section A.13.6 (E5) ([1361, Epoch AI, 2026](29_references.md#source-1361)). How many were notified under Article 52(1) is not public.

## Who in Europe can train what, and how large the clusters are

### The largest clusters, as reported

The reports on cluster size differ in grade, scope and tense, and the sizes of single runs are mostly not public.

| Report | Statement | Grade and limit |
|---|---|---|
| Meta, 12 March 2024 ([1363, Lee, et al., 2024](29_references.md#source-1363)) | Two clusters of 24,576 H100 (RoCE and InfiniBand, 400 Gbps endpoints) used for Llama 3, which trained on up to 16K GPUs; a target of 350,000 H100 by end of 2024 | E4. The 350,000 was a target |
| MLPerf Training v6.1 ([1332, MLCommons, 2026](29_references.md#source-1332)) | Largest Closed systems 10,240 GPUs and 8,192 TPU7x | E1. What submitters chose to enter |
| Amazon, Project Rainier ([1364, Amazon, 2025](29_references.md#source-1364)) | "Nearly half a million Trainium2 chips" in use; Anthropic expected on more than a million by end of 2025 across training and inference | E4. "One of the world's largest" is marketing wording; the million spans sites and purposes |
| Microsoft, Fairwater ([1365, Guthrie, 2025](29_references.md#source-1365)) | A flat network over hundreds of thousands of GPUs, 72-GPU racks; "will deliver 10X the performance of the world's fastest supercomputer today" | E4. Announced, future tense; no benchmark, precision, MW or date |
| Epoch AI, 4 December 2026 ([1360, Epoch AI, 2026](29_references.md#source-1360)) | Estimated IT power, excluding cooling: Colossus 2 about 1,246 MW, New Carlisle about 1,037 MW, Stargate Abilene about 824 MW; planned end states of 2,263 MW (2028) and 2,064 MW (2029) | E5. By Epoch's account within a factor of 1.4 of the truth in about 80% of cases; capacity of a facility, not a run |

A cluster is not a run: Meta trained on up to 16K of 24,576 GPUs, and a facility can host several workloads. Vendor wording cannot be tested, and Epoch's estimates move between updates. Epoch and EPRI report that the power of the largest frontier training runs has grown about 2.2 times a year and now exceeds 100 MW (boundary not stated), and forecast 4 to 16 GW in 2030, which the authors call not certain because supply is not modelled ([1362, You & Owen, 2025](29_references.md#source-1362)); an extrapolation without a supply model, labelled *speculation*. For T0 only the unit matters: the largest training facilities are reported in megawatts, at grade E5, with no run-level power measurement. Chapter 16 owns the figures.

### European systems, AI Factories and Gigafactories

HPL, the TOP500's benchmark, is a double-precision (FP64) benchmark (the book's statement of general knowledge). JUPITER's 1.000 exaflop/s is therefore not AI throughput: the GH200's dense BF16 peak is 14.8 times its FP64 tensor peak (990 against 67 TFLOP/s) ([1383, TOP500, 2026](29_references.md#source-1383)), ([1389, NVIDIA, 2025](29_references.md#source-1389)). The AI Act counts FLOP whatever the precision, so the low-precision peak is the relevant figure. TOP500 entries are submitted by operators and the list is not an inventory.

| System | Operator and site | Accelerators | TOP500, November 2026 (HPL, FP64) | Status and access |
|---|---|---|---|---|
| JUPITER Booster | Jülich, Germany | About 24,000 GH200 (EuroHPC statement) | No. 5, 1,000.00 PFLOP/s | Operating; cornerstone of the JUPITER AI Factory ([1376, EuroHPC JU, 2025](29_references.md#source-1376)) |
| LUMI | CSC, Finland | AMD MI250X | No. 11, 379.70 | LUMI-G unavailable for new Large Scale allocations |
| Leonardo | CINECA, Italy | 13,824 A100 | No. 13, 241.20 | Booster unavailable for new Large Scale allocations |
| MareNostrum 5 ACC | BSC, Spain | H100 64 GB | No. 18, 175.30 | Largest stated allocation 4,644,864 GPU-hours; a GB200-based partition is described, not shown installed |
| Arrhenius | NAISS, Linköping | 1,528 GH200 | No. 45, 66.82 | Inaugurated 8 September 2026; shared by EuroHPC and NAISS in proportion to investment ([1377, EuroHPC JU, 2026](29_references.md#source-1377)) |
| Berzelius | NSC, Linköping | 752 A100 and 128 H200 (94 × 8, 16 × 8) | Berzelius3 (H200) No. 277; Berzelius (A100) No. 316; Berzelius2 (A100) No. 362 | Installed spring 2021, expanded 2023 and 2025; allocated by NSC through SUPR to Swedish academic researchers ([1385, NSC, 2026](29_references.md#source-1385)) |
| Sweden AI Factory | NAISS and RISE | Not specified | Not listed | Contract with Bull signed 21 April 2026, EUR 29.76 million; installation "will start in 2026"; not shown operating ([1378, EuroHPC JU, 2026](29_references.md#source-1378)) |
| Alice Recoque | TGCC, France | AMD "MI430x", announced | Not in ranks 1 to 300 | Announced |

Accelerators and status are EuroHPC's statements (E4) ([1375, EuroHPC JU, 2026](29_references.md#source-1375)); ranks and Rmax are TOP500 entries (E1 as defined above) ([1384, TOP500, 2026](29_references.md#source-1384)); LUMI's chip count was not found. The smaller EuroHPC systems are mostly of the A100 generation (MeluXina, Karolina, Vega, Deucalion), with Discoverer on H200 and Daedalus on GH200. Other European accelerator systems on the list are not EuroHPC's, among them Eni HPC7 (MI300A, No. 6), Alps in Switzerland (GH200, No. 10), Isambard-AI phase 2 in the United Kingdom (GH200, No. 15) and Nebius ISEG2 in the Netherlands (H200, No. 17). No source examined states the training capacity of the European regions of the large clouds or of a European commercial lab, so this chapter does not say how much commercial capacity exists in the Union. Every accelerator in the systems read is by NVIDIA or AMD; that is an observation about these sources, not a market share, and it bears on T5 as a dependency, not yet as an effect on delivery or cost.

**What has been trained.** The sources examined do not list the models trained on EuroHPC systems, their FLOP or GPU-hours, and no notification under Article 52(1) is public. Two precedents exist. BLOOM, 176 billion parameters, trained on 384 A100 on Jean Zay, a French national supercomputer, for about 118 days and 1,082,990 GPU-hours in 2022 ([1344, Luccioni, et al., 2022](29_references.md#source-1344)), ([1315, BigScience Workshop, 2022](29_references.md#source-1315)); at its fastest-configuration 156 TFLOP/s that is up to about 6.1 × 10^23 FLOP (E5, an upper-side figure). The Knut and Alice Wallenberg Foundation states that Berzelius has been used to train the Swedish language model GPT-SW3, with no FLOP given (E4) ([1393, Knut and Alice Wallenberg Foundation, 2024](29_references.md#source-1393)). "Mid-size" here means 10^22 to 10^24 FLOP (the book's definition), where BLOOM falls. No source examined documents a European public-system run at 10^25.

**AI Factories.** EuroHPC states that 19 AI Factories and 13 antennas offer free, customised support to small and medium-sized enterprises and start-ups ([1379, EuroHPC JU, 2026](29_references.md#source-1379)), and in November 2025 that most older systems integrate AI Factories with "additional AI-optimised computing resources" to be added soon ([1376, EuroHPC JU, 2025](29_references.md#source-1376)). Fast Lane gives up to 50,000 GPU-hours for at most three months, access within four working days; Large Scale gives more than 50,000 GPU-hours for three, six or twelve months, peer reviewed, approval within ten working days. They are free for AI SMEs and pay-per-use for other industrial users; a separate mode for science and collaborative EU projects is free for eligible users ([1380, EuroHPC JU, 2026](29_references.md#source-1380)), ([1381, EuroHPC JU, 2026](29_references.md#source-1381)), ([1382, EuroHPC JU, 2026](29_references.md#source-1382)). These are the programme's own terms (E4). On 4 December 2026 the call pages marked Leonardo Booster and LUMI-G unavailable for new Large Scale allocations because of exceptionally high demand, and in Fast Lane MareNostrum 5 ACC, JUPITER Booster, Arrhenius GPU and MeluXina GPU. The Large Scale page gives 4,644,864 GPU-hours as the largest allocation per proposal on MareNostrum 5 ACC and 339,000 GPU-hours available a month, 13.7 months by arithmetic, while the page itself states a minimum project duration of 12 months.

That allocation delivers 6.6 × 10^24 FLOP in BF16 at MFU 0.4 on H100-class chips, 66% of the presumption, and would need an MFU of 0.60 to reach 10^25; at the FP8 dense peak of 1,979 TFLOP/s (GH200 datasheet, taken here as the H100's) the same hours and MFU give 1.3 × 10^25, though no source shows an MFU of 0.4 against an FP8 peak. A Fast Lane request of 50,000 GPU-hours delivers 7.1 × 10^22 in BF16, 0.7% of the presumption (E5). The limits of other systems were not read, so "no allocation reaches 10^25" is shown only for the largest allocation stated for MareNostrum 5 ACC, in BF16.

**AI Gigafactories.** Council Regulation (EU) 2026/150 amends the EuroHPC regulation to define an AI gigafactory as a large-scale facility for the complete lifecycle of very large AI models. The Union contributes up to 17% of the capital expenditure of the computing infrastructure, Participating States shall at least match that contribution, and the consortium covers the remaining investment and the operating expenditure ([1372, Council of the European Union, 2026](29_references.md#source-1372)). Recital 6 states the scale as "at least, three to four times the number of the most advanced AI processors currently available in the most powerful AI factories", without quantifying it. The call opened on 30 July 2026, with deadlines of 30 December 2026 (Lot 2) and 4 February 2027 (Lot 1) ([1373, EuroHPC JU, 2026](29_references.md#source-1373)). EuroHPC JU states a timetable of up to seven gigafactories, selection in early 2027 and operations within 18 months of selection (*expected*, a programme statement, not a decided instrument), with public funds mostly from the next Multiannual Financial Framework, which the sources do not show as decided (*speculation*) ([1374, EuroHPC JU, 2026](29_references.md#source-1374)). The definition and the 17% are decided; the rest is announced. None is selected or operating. The series treats sovereignty in *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)), compute held elsewhere in *AI Export Control*, Chapter 4 ([15, Nordqvist, 2026](29_references.md#source-15)), and the research base in *AI Solver*, Chapter 24 ([16, Nordqvist, 2026](29_references.md#source-16)).

## What this means for a buyer

These are the book's conclusions from the evidence above.

1. **Size before shopping.** Compute (6ND), model state (about 16 bytes per parameter) and the parallelism layout fix the accelerator-hours, the memory and the class of fabric. Question a quote that was not preceded by this sizing.
2. **Buy sustained utilisation, not peak.** Ask for MFU at the stated scale with its formula, denominator and precision, and plan at about 0.4; a figure above 0.5 is developer- or vendor-reported (E4) until you measure it.
3. **Put recovery in the specification.** Ask for the first-stage checkpoint write time at your state size, the drain rate to storage and the spare-node policy, with their assumptions. At the Llama 3 failure rate about 30 seconds of blocking cost keeps effective time at 90% in this chapter's model (E5).
4. **Use MLPerf for what it is.** It is audited time to a quality target for a slice, submitted by vendors and operators. Do not compare across rounds, and write measured energy at a stated boundary into the contract, since the benchmark rarely supplies it.
5. **Treat the thresholds as a planning input.** The 10^23 FLOP criterion helps decide whether a model is a general-purpose AI model; it is not a threshold for any duty, and duties under Article 53 attach to providers of such models, which a run alone does not make. The presumption at 10^25 triggers notification under Article 52(1), which the provider may accompany with arguments under Article 52(2); Article 53(2) exempts providers of some free and open-source models from points (a) and (b) of Article 53(1), but not models with systemic risk. This is Union law as of 4 December 2026; Chapter 22 owns the duties.
6. **Size the estate from your own plan.** If you do not release a model, training is a small part of your demand and the spend falls on inference (Chapter 14). If you develop models, lifetime-share statistics do not decide the estate, because the evidence for developers is mixed; the plan does.

## Planning a run in practice

### Practical guide: checking whether a planned run needs a notification and which European allocation fits

**Purpose.** Before a run is planned in hardware, estimate its cumulative compute as the Commission's guidelines count it, compare it with the thresholds, and match the accelerator-hours to an access mode.

**Roles.** The training lead owns the plan; the hardware architect owns the estimates and peak figures; the AI Act compliance lead decides whether the organisation is a provider of a general-purpose AI model and owns any notification clock; the research-computing liaison or procurement lead owns the allocation request.

**Steps.**

1. Ask the compliance lead whether the organisation will be a provider of a general-purpose AI model for this run, by training from scratch or by a modification large enough to count (Chapter 22).
2. Estimate cumulative compute twice: architecture-based, 6 × parameters × tokens, and hardware-based, units × seconds × dense peak FLOP/s × planned utilisation. For a mixture of experts compute 6 × activated and 6 × total parameters × tokens; if they fall on different sides of 10^25, as for DeepSeek-V3, treat the run as potentially across the line and put the reading to the compliance lead. Include synthetic data generation, fine-tuning and weight merging; exclude evaluation, red teaming, reward models, distillation parents and activation recomputation.
3. If the two methods differ by more than 30%, an input is wrong. Compare the larger with 10^25 and, for a modification, one third of the original's compute (3.3 × 10^22 if unknown); treat an estimate from 7.7 × 10^24 (10^25 / 1.3) as potentially across the line.
4. If it crosses or may cross 10^25, name the owner of the two-week notification under Article 52(1) and start the clock from the compute plan, not from the end of training.
5. Convert to accelerator-hours, C / (peak × utilisation × 3,600), add a restart overhead of about 10% at large scale, and pick the mode: up to 50,000 GPU-hours, Fast Lane or local capacity; above it, Large Scale. Check the live availability notice and your organisation type against each call's eligibility, not established here for a regional authority. Commit the record below, and re-estimate when parameters or tokens change or planned GPU-hours grow by a quarter.

```yaml
# HWD-NR-1301: planned training run, compute plan and notification check.
# ILLUSTRATIVE (Nordvik Region). Run figures are assumptions; thresholds are cited.
id: HWD-NR-1301
status: illustrative
run:
  purpose: fine-tune an existing small dense language model (W1 Train, small)
  parameters: 7.0e+9          # assumption; dense, so total and activated parameters coincide
  tokens: 2.0e+9              # assumption
  accelerator: H100-80GB
  gpu_hours_planned: 64      # assumption: 8 GPUs for 8 hours; the compute implies 59
  mfu_planned: 0.40          # assumption; Llama 3 reports 0.38 to 0.43 (1312)
estimates:                   # FLOP, cumulative training compute
  architecture_based: 8.4e+19   # 6 x parameters x tokens (1368, paragraphs 127 to 129)
  hardware_based: 9.1e+19       # GPU hours x 3600 x 9.89e14 x 0.40 (1368, paragraphs 123 to 126)
  margin_accepted: 0.30        # guidelines: overall error margin of 30% (1368)
  methods_agree: true          # |9.1e+19 - 8.4e+19| / 8.4e+19 = 0.083, divided by the architecture value
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (1368); indicative, not a duty threshold
  systemic_risk_presumption: 1.0e+25           # AI Act Article 51(2) (1367)
  action_band_lower: 7.7e+24                   # book default: 1e25 / 1.3
  modification_fraction_of_original: 0.3333   # guidelines (1368)
  modification_fallback_if_original_unknown: 3.3e+22
result:
  ratio_to_indicative_criterion: 0.0008       # 8.4e+19 / 1e23
  ratio_to_modification_fallback: 0.0025      # 8.4e+19 / 3.3e+22
  notification_needed: false
  basis: compute far below every threshold; roles and duties go to Chapter 22
allocation:
  mode: local_or_fast_lane      # 64 GPU hours is far below the Fast Lane limit of 50,000
  note: local or rented GPUs; no Large Scale allocation needed
review:
  owner: AI Act compliance lead      # role, not a person
  re_estimate_when: [parameters change, tokens change, gpu_hours_planned grows by 25%]
  next_review: 2027-03-31
```

**Definition of done.** The record is in version control; both estimates agree within 30%; the compliance lead has signed the role decision; the allocation mode and hours are chosen and availability checked on a stated date; where the estimate is at or above 7.7 × 10^24, a named owner holds the notification date; and the Model Documentation Form's compute and energy fields can be filled from the record. A checker that recomputes the estimates is in Appendix A, section A.13.4.

### Across the usage modes

The table is the book's reading of how each mode reaches training hardware.

| Mode | Demand placed on training hardware | Where it is met |
|---|---|---|
| **Mode 0 Ambient AI** | No direct demand; the provider's training is priced into usage | Through the provider's price and availability |
| **Mode 1 Conversational assistants** | No direct demand | As Mode 0 |
| **Mode 2 Embedded workplace assistants** | No direct demand | As Mode 0 |
| **Mode 3 Agentic work tools** | No direct demand; adaptation by the tool's provider | As Mode 0 |
| **Mode 4 Built AI applications** | Fine-tuning of small models and embedding models (W1 small, W4); about 8.4 × 10^19 FLOP, or 59 H100-hours of compute at MFU 0.4 planned as 64, for 7 billion parameters on 2 billion tokens (illustrative, E5) | Rented or local GPUs; an allocation for heavier work |
| **Mode 5 Autonomous production agents** | As Mode 4, repeated if the organisation chooses to re-adapt a model as its operating data change | As Mode 4; the frequency is a decision, not a demand the mode sets |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions of this chapter, not facts of the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region fine-tunes small models occasionally and uses a national or EuroHPC allocation for its heaviest work. The record above, HWD-NR-1301, is a fine-tuning run of an assumed 7-billion-parameter dense model on 2 billion tokens: 8.4 × 10^19 FLOP, 0.08% of the 10^23 indicative criterion and 0.25% of the 3.3 × 10^22 modification fallback, so the question closes on the arithmetic. The harder question is the heavy work: above 50,000 GPU-hours it is a Large Scale request with peer review and a lead time. The sources do not settle the route for a regional authority: Berzelius is allocated to Swedish academic researchers, and the EuroHPC modes distinguish SMEs, other industrial users and eligible public users. A regional university may be the route; the allocation owner settles it before a plan assumes a system.

Hansa Mutual has a research cluster for training and fine-tuning (W1) and catastrophe-model workloads. The profile gives no size, so take the MLPerf example's: at 512 H100-class accelerators 10^25 FLOP would take about 571 days at MFU 0.4, so a cluster of that order is a fine-tuning and research resource, not a platform for crossing the presumption. The record adds where the run executes, because the series treats compute held outside the Union as a separate question (*AI Export Control*, Chapter 4), and whether remote access to compute is itself an export is that volume's question (Chapter 8) ([15, Nordqvist, 2026](29_references.md#source-15)). The duties that follow a notification are in Chapter 22.

## Summary

A training run's demands can be computed before any purchase: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter, laid out over parallelism families that each load the fabric differently. Large runs report 38% to 56% model FLOPs utilisation (hardware FLOPs utilisation up to 58%) in developer-run reports that differ in formula, denominator and precision. At 16,000 GPUs a run is interrupted every few hours; at the observed rate, effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less (E5), which operators meet by writing first to host memory. MLPerf Training, the audited comparison this chapter found, is limited by its slices, the mixing of software year with silicon, precision unrecorded before v6.1 and a near absence of energy. The worked example gives a time ratio of 2.21 between H100 and GB200 at 512 accelerators (derived from E1 times, two NeMo releases) and an energy ratio of about 1.3 to 1.6 depending on the boundary (E5). Published training energy has no common boundary.

For the thesis, T0 is open. The one supported observation is narrow: runs reach 38% to 56% of peak, so peak arithmetic alone is not what they achieve. Which layer limits them is not shown, because no source decomposes step time across **L1 Silicon**, **L2 Memory** and **L3 Interconnect**; that the **binding constraint** is now **L4 Facility** and **L5 Energy** rests on E5 facility estimates, vendor announcements and one developer statement on power swings. A decomposition of step time and run-level power data would change the verdict. T1 is open: the MI355X sits inside the B300 range on the 8B benchmark in v6.1, the one same-size comparison across families at scale (TPU7x and GB300 at 8,192 chips, 11% apart) is vendor-run with no energy or cost, and neither MLPerf nor the TOP500 is independent of its submitter, so fit has not been tested for **W1 Train** by independent measurement. T3 has no evidence here either way: its falsifier needs facility delivery data that no source examined supplies, and the one observation is that machines outlive a chip generation, as the A100 Berzelius installed in 2021 remains in service. T5 is consistent and untested: every accelerator in the European systems read is from NVIDIA or AMD, but no effect on delivery or cost was measured.

For a European organisation the result is narrow. The 10^25 FLOP presumption of Article 51(2) is counted by a stated method that the guidelines leave open for a mixture of experts: DeepSeek-V3 is 3.3 × 10^24 on activated parameters and 6.0 × 10^25 on total parameters. 10^25 FLOP is about 12 days of all of JUPITER Booster under assumptions no allocation grants, and months to years on mid-range machines; the largest allocation stated for MareNostrum 5 ACC reaches 66% of it in BF16. European public systems have trained mid-size models, BLOOM at about 6 × 10^23 FLOP among them; no source examined documents a run at 10^25, and the AI Gigafactories are a call with none selected. For organisations that do not release a model, training is a small share of demand; for developers the evidence is mixed. Chapter 14 turns to the other side of the token ledger, inference, where the unit is the generated token.

## Sources

1. **Kaplan et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361. ([1301, Kaplan et al., 2020](29_references.md#source-1301))
2. **Hoffmann et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556. ([1302, Hoffmann et al., 2022](29_references.md#source-1302))
3. **Rajbhandari et al. (2020).** *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models.* arXiv:1910.02054. ([1303, Rajbhandari et al., 2020](29_references.md#source-1303))
4. **Korthikanti et al. (2022).** *Reducing Activation Recomputation in Large Transformer Models.* NVIDIA. ([1304, Korthikanti et al., 2022](29_references.md#source-1304))
5. **Narayanan et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* arXiv:2104.04473. ([1305, Narayanan et al., 2021](29_references.md#source-1305))
6. **Huang et al. (2019).** *GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism.* Google. ([1307, Huang et al., 2019](29_references.md#source-1307))
7. **Lepikhin et al. (2020).** *GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding.* Google. ([1309, Lepikhin et al., 2020](29_references.md#source-1309))
8. **Fedus et al. (2022).** *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity.* Journal of Machine Learning Research 23. ([1310, Fedus et al., 2022](29_references.md#source-1310))
9. **DeepSeek-AI (2024).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437. ([1311, DeepSeek-AI, 2024](29_references.md#source-1311))
10. **Llama Team (2024).** *The Llama 3 Herd of Models.* AI @ Meta. ([1312, Llama Team, 2024](29_references.md#source-1312))
11. **Chowdhery et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* Google. ([1313, Chowdhery et al., 2022](29_references.md#source-1313))
12. **Zhang et al. (2022).** *OPT: Open Pre-trained Transformer Language Models.* Meta AI. ([1314, Zhang et al., 2022](29_references.md#source-1314))
13. **BigScience Workshop (2022).** *BLOOM: A 176B-Parameter Open-Access Multilingual Language Model.* ([1315, BigScience Workshop, 2022](29_references.md#source-1315))
14. **Olmo Team (2025).** *Olmo 3.* Allen Institute for AI. ([1316, Olmo Team, 2025](29_references.md#source-1316))
15. **Dixit et al. (2021).** *Silent Data Corruptions at Scale.* Facebook. ([1317, Dixit et al., 2021](29_references.md#source-1317))
16. **Hochschild et al. (2021).** *Cores that don't count.* HotOS '21, ACM. ([1318, Hochschild et al., 2021](29_references.md#source-1318))
17. **Jiang et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs.* ByteDance and Peking University. ([1319, Jiang et al., 2024](29_references.md#source-1319))
18. **Wang et al. (2023).** *Gemini: Fast Failure Recovery in Distributed Training with In-Memory Checkpoints.* SOSP '23. ([1320, Wang et al., 2023](29_references.md#source-1320))
19. **Gemini Team (2023).** *Gemini: A Family of Highly Capable Multimodal Models.* Google. ([1321, Gemini Team, 2023](29_references.md#source-1321))
20. **Kokolis et al. (2025).** *Revisiting Reliability in Large-Scale Machine Learning Research Clusters.* FAIR at Meta; IEEE HPCA 2025. ([1322, Kokolis et al., 2025](29_references.md#source-1322))
21. **Patterson et al. (2021).** *Carbon Emissions and Large Neural Network Training.* Google and UC Berkeley. ([1323, Patterson et al., 2021](29_references.md#source-1323))
22. **Patterson (2022).** *Good News About the Carbon Footprint of Machine Learning Training.* Google Research blog. ([1324, Patterson, 2022](29_references.md#source-1324))
23. **Wu et al. (2022).** *Sustainable AI: Environmental Implications, Challenges and Opportunities.* Facebook AI. ([1325, Wu et al., 2022](29_references.md#source-1325))
24. **You (2025).** *Most of OpenAI's 2024 compute went to experiments.* Epoch AI. ([1326, You, 2025](29_references.md#source-1326))
25. **Denain & Wu (2026).** *Final training runs account for a minority of R&D compute spending.* Epoch AI. ([1327, Denain & Wu, 2026](29_references.md#source-1327))
26. **Meta (2025).** *The Llama 4 herd.* Meta AI blog. ([1328, Meta, 2025](29_references.md#source-1328))
27. **PyTorch (2026).** *torch.distributed.checkpoint, PyTorch 2.15 documentation.* ([1329, PyTorch, 2026](29_references.md#source-1329))
28. **Jacobs et al. (2023).** *DeepSpeed Ulysses.* Microsoft. ([1330, Jacobs et al., 2023](29_references.md#source-1330))
29. **MLCommons (2026).** *MLPerf Training v6.1 results (press release, 16 November 2026).* ([1331, MLCommons, 2026](29_references.md#source-1331))
30. **MLCommons (2026).** *MLPerf Training v6.1: Bigger Clusters, Broader Hardware, and the Rise of Software-Driven Gains.* ([1332, MLCommons, 2026](29_references.md#source-1332))
31. **MLCommons (2026).** *MLPerf Training v6.0 results (press release, 16 June 2026).* ([1333, MLCommons, 2026](29_references.md#source-1333))
32. **MLCommons (2025).** *MLPerf Training v5.0 results (press release, 4 June 2025).* ([1334, MLCommons, 2025](29_references.md#source-1334))
33. **MLCommons (2026).** *MLPerf Training results dashboard (rounds v3.0 to v6.1).* ([1335, MLCommons, 2026](29_references.md#source-1335))
34. **MLCommons.** *MLPerf Training Benchmark.* ([1336, MLCommons](29_references.md#source-1336))
35. **MLCommons.** *MLPerf Training Rules.* ([1337, MLCommons](29_references.md#source-1337))
36. **Liu et al. (2025).** *MLCommons MLPerf Training Expands with Llama 3.1 405B.* ([1338, Liu et al., 2025](29_references.md#source-1338))
37. **Tschand et al. (2025).** *MLPerf Power.* HPCA 2025. ([1340, Tschand et al., 2025](29_references.md#source-1340))
38. **Meta.** *Llama 3.1 model card.* ([1342, Meta](29_references.md#source-1342))
39. **Meta.** *Llama 4 model card.* ([1343, Meta](29_references.md#source-1343))
40. **Luccioni et al. (2022).** *Estimating the Carbon Footprint of BLOOM, a 176B Parameter Language Model.* ([1344, Luccioni, et al., 2022](29_references.md#source-1344))
41. **Groeneveld et al. (2024).** *OLMo: Accelerating the Science of Language Models.* ([1346, Groeneveld, et al., 2024](29_references.md#source-1346))
42. **OpenAI (2025).** *gpt-oss-120b and gpt-oss-20b Model Card.* ([1348, OpenAI, 2025](29_references.md#source-1348))
43. **Mistral AI (2025).** *Our contribution to a global environmental standard for AI.* ([1349, Mistral AI, 2025](29_references.md#source-1349))
44. **European Union (2024).** *Regulation (EU) 2024/1689 (AI Act), Articles 51 and 53, Annex XI (consolidated version of 27 July 2026).* ([1350, European Union, 2024](29_references.md#source-1350))
45. **European Commission (2025).** *Model Documentation Form of the General-Purpose AI Code of Practice.* ([1353, European Commission, 2025](29_references.md#source-1353))
46. **European Commission (2025).** *Commission Guidelines on the scope of the obligations for providers of general-purpose AI models, C(2025) 7719 final.* ([1368, European Commission, 2025](29_references.md#source-1368))
47. **NVIDIA.** *Introduction to NVIDIA DGX H100/H200 Systems.* ([1356, NVIDIA](29_references.md#source-1356))
48. **NVIDIA.** *NVIDIA DGX GB200 User Guide: Hardware.* ([1359, NVIDIA](29_references.md#source-1359))
49. **NVIDIA (2026).** *Maximizing AI Factory Performance per Watt with NVIDIA DSX MaxLPS.* ([1392, NVIDIA, 2026](29_references.md#source-1392))
50. **Epoch AI (2026).** *Largest AI data centers ranked by power capacity.* ([1360, Epoch AI, 2026](29_references.md#source-1360))
51. **Epoch AI (2026).** *Data on AI models.* ([1361, Epoch AI, 2026](29_references.md#source-1361))
52. **You & Owen (2025).** *How much power will frontier AI training demand in 2030?* Epoch AI. ([1362, You & Owen, 2025](29_references.md#source-1362))
53. **Lee et al. (2024).** *Building Meta's GenAI Infrastructure.* ([1363, Lee, et al., 2024](29_references.md#source-1363))
54. **Amazon (2025).** *AWS activates Project Rainier.* ([1364, Amazon, 2025](29_references.md#source-1364))
55. **Guthrie (2025).** *Inside the world's most powerful AI datacenter.* Microsoft. ([1365, Guthrie, 2025](29_references.md#source-1365))
56. **European Union (2026).** *Regulation (EU) 2026/1744 (Digital Omnibus on AI).* ([1366, European Union, 2026](29_references.md#source-1366))
57. **European Union (2026).** *Regulation (EU) 2024/1689, consolidated version of 27 July 2026.* ([1367, European Union, 2026](29_references.md#source-1367))
58. **European Commission (2026).** *Signatories of the code of practice.* ([1371, European Commission, 2026](29_references.md#source-1371))
59. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 amending Regulation (EU) 2021/1173.* ([1372, Council of the European Union, 2026](29_references.md#source-1372))
60. **EuroHPC JU (2026).** *Call for tenders for AI Gigafactory Consortia.* ([1373, EuroHPC JU, 2026](29_references.md#source-1373))
61. **EuroHPC JU (2026).** *EuroHPC Joint Undertaking launches AI Gigafactories call.* ([1374, EuroHPC JU, 2026](29_references.md#source-1374))
62. **EuroHPC JU (2026).** *Our Supercomputers.* ([1375, EuroHPC JU, 2026](29_references.md#source-1375))
63. **EuroHPC JU (2025).** *JUPITER officially propels Europe into the exascale era.* ([1376, EuroHPC JU, 2025](29_references.md#source-1376))
64. **EuroHPC JU (2026).** *EuroHPC JU inaugurates Arrhenius.* ([1377, EuroHPC JU, 2026](29_references.md#source-1377))
65. **EuroHPC JU (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* ([1378, EuroHPC JU, 2026](29_references.md#source-1378))
66. **EuroHPC JU (2026).** *AI Factories.* ([1379, EuroHPC JU, 2026](29_references.md#source-1379))
67. **EuroHPC JU (2026).** *AI Factories Access Modes.* ([1380, EuroHPC JU, 2026](29_references.md#source-1380))
68. **EuroHPC JU (2026).** *Large Scale Access to AI factories.* ([1381, EuroHPC JU, 2026](29_references.md#source-1381))
69. **EuroHPC JU (2026).** *Fast Lane Access to AI factories.* ([1382, EuroHPC JU, 2026](29_references.md#source-1382))
70. **TOP500 (2026).** *TOP500 release, November 2026.* ([1383, TOP500, 2026](29_references.md#source-1383))
71. **TOP500 (2026).** *TOP500 List, November 2026.* ([1384, TOP500, 2026](29_references.md#source-1384))
72. **NSC (2026).** *Berzelius.* National Supercomputer Centre, Linköping University. ([1385, NSC, 2026](29_references.md#source-1385))
73. **Knut and Alice Wallenberg Foundation (2024).** *Supercomputer Berzelius to be upgraded to double capacity.* ([1393, Knut and Alice Wallenberg Foundation, 2024](29_references.md#source-1393))
74. **NVIDIA (2021).** *NVIDIA A100 Tensor Core GPU datasheet.* ([1387, NVIDIA, 2021](29_references.md#source-1387))
75. **NVIDIA (2022).** *NVIDIA H100 Tensor Core GPU datasheet (reseller copy).* ([1388, NVIDIA, 2022](29_references.md#source-1388))
76. **NVIDIA (2025).** *NVIDIA GH200 Grace Hopper Superchip datasheet.* ([1389, NVIDIA, 2025](29_references.md#source-1389))
77. **Biden (2023).** *Executive Order 14110.* Federal Register. ([1390, Biden, 2023](29_references.md#source-1390))
78. **Trump (2025).** *Initial Rescissions of Harmful Executive Orders and Actions.* The White House. ([1391, Trump, 2025](29_references.md#source-1391))
79. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3. ([3, Nordqvist, 2026](29_references.md#source-3))
80. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15. ([15, Nordqvist, 2026](29_references.md#source-15))
81. **Nordqvist, G. (2026).** *AI Solver.* The Transformed Architecture, Book 16. ([16, Nordqvist, 2026](29_references.md#source-16))
