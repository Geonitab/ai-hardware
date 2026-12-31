# Training hardware: what building a model demands {#training-hardware}

Training is the workload class **W1 Train**. It asks all five layers for everything at once: arithmetic from **L1 Silicon**, room for the model and its optimiser state in **L2 Memory**, traffic every step across **L3 Interconnect**, and, at the largest scale, a building and power (**L4 Facility**, **L5 Energy**) that may limit how many chips can run together. A *run* is a full pre-training or large fine-tuning job; an MLPerf entry is a *benchmark result*. Every quantitative claim is graded **E1** to **E5**. It bears on **T0**, whether the **binding constraint** moves from arithmetic to memory, fabric, building and power, and **T1**, whether fit beats rank (Chapters 4 to 8, 12 and 14 test T1; this chapter supplies one input). It reports what it found on **T3**, whose premises Chapters 16 and 17 test: buildings are slower than the vendor cadence of chips, because grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (*expected*, from vendor cadence) and buyers keep accelerators for about five to six years (accounting life); the site and the power are decided before the chip. It touches **T5** through the question of who supplies the clusters on which European models are trained.

*Research question: What can be computed in advance about a training run, and what of the observed use and loss can be compared, and at what grade?* A second question, for the European reader, is taken up under its own heading: what the size and the energy of a run mean for an organisation that must decide whether to train, where and under which obligations.

*Answer in brief: A run's demands can be computed in advance: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter. Completed runs report 38% to about 47% model FLOPs utilisation and vendor-run benchmarks up to 56%; large runs are interrupted every few hours at 16,000 GPUs; the sources do not say which layer accounts for the lost share. MLPerf Training, the audited comparison this chapter found, times slices and almost never measures energy. Where fleets were measured, inference was the larger share and training 20% to 40%, before large language model serving; for developers the evidence is mixed. This chapter supplies no test of T0; T1 is open; T3 has no evidence here either way.*

![Diagram of a training run's demands: model size and token count set compute and memory, and each parallelism family places its traffic on the scale-up fabric, the scale-out fabric or both](images/diagram_13_training_demands.png)

*Figure 13.1: From model size and token count to compute, memory and fabric demand. Expert parallelism is drawn on both fabrics: the scale-up fabric is its preferred place, and the scale-out fabric carries it once it spans nodes, as in the DeepSeek-V3 run that the text describes. Illustrative. Source: the book's own arrangement of sources cited in the text.*

The chapter covers pre-training and large-scale fine-tuning of language models; collectives (Chapter 11), inference (Chapter 14), the ledger record (Chapter 15), power (Chapter 16) and the AI Act duties (Chapter 22) belong to their chapters. Statuses are as of 4 December 2026. For MLPerf and the TOP500, E1 here means a result published under a stated method and audited or listed by the body that runs the benchmark; the submitter is a vendor or an operator, so neither meets the independence that T1's falsifier asks for.

## The argument in eight propositions

1. A run's compute, memory and traffic can be sized in advance, which fixes the class of cluster needed.
2. Completed runs report 38% to about 47% of peak arithmetic as model FLOPs utilisation, and vendor-run benchmarks up to 56%; the sources do not say which layer accounts for the rest, and the reports are not like for like.
3. At 16,000 GPUs failure is a design input; effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less (E5; 5-minute restart, mean time between failures of 3.1 hours, exponential failures), met by writing first to host memory.
4. MLPerf Training is the audited comparison this chapter found; it times slices, mixes silicon with software year and rarely measures energy.
5. Training energy is not published in comparable form; any figure is an estimate whose boundary must be stated.
6. "Training is a small share of lifetime compute" is not what the two fleets measured show (training 20% to 40%, before large language model serving); for non-developers it is the book's reasoning, and for developers the evidence is mixed.
7. The AI Act counts cumulative training compute by a method the guidelines do not settle for a mixture of experts; 10^25 FLOP is about 12 days of all of JUPITER Booster under stated assumptions.
8. European public systems have been used for mid-size runs (10^22 to 10^24 FLOP); no source examined documents a 10^25 run on one, and the AI Gigafactories are a call, not capacity.

## What a run demands: compute, memory and traffic

Kaplan et al. estimate the non-embedding training compute of a dense transformer as C ≈ 6N FLOP per training token, two for the forward pass and about four for the backward pass ([18, Kaplan et al., 2020](29_references.md#source-18)). Hoffmann et al. adopt 6ND for N parameters and D tokens and found it within 0.99 to 1.10 of their exact count up to 6.8 billion parameters ([19, Hoffmann et al., 2022](29_references.md#source-19)). It reproduces Meta's figure for Llama 3 405B: 6 × 405 × 10^9 × 15.6 × 10^12 = 3.79 × 10^25 FLOP against 3.8 × 10^25 stated ([15, Llama Team, 2024](29_references.md#source-15)) (E5). The rule omits embeddings and context-dependent terms and was checked only on dense models.

For a mixture of experts, compute follows the activated parameters ([692, Fedus et al., 2022](29_references.md#source-692)). DeepSeek-V3 has 671 billion parameters of which 37 billion are activated per token, trained on 14.8 trillion tokens ([22, DeepSeek-AI, 2024](29_references.md#source-22)). 6ND on the activated parameters gives 3.29 × 10^24 FLOP; on the total parameters it gives 5.96 × 10^25, 18 times more and above 10^25. Both are derivations (E5); no source read states either as the rule for sparse models.

For mixed-precision training with Adam, model state takes 2Ψ bytes for 16-bit parameters, 2Ψ for gradients and 12Ψ for optimiser states (a 32-bit parameter copy, momentum and variance), so 16Ψ bytes for Ψ parameters, before activations ([688, Rajbhandari et al., 2020](29_references.md#source-688)). A recipe, not a law: DeepSeek-V3 keeps the Adam moments in BF16 ([22, DeepSeek-AI, 2024](29_references.md#source-22)).

**A worked sizing.** Take a dense model of 70 billion parameters on 1.4 trillion tokens, the shape of Chinchilla (20 tokens per parameter) ([19, Hoffmann et al., 2022](29_references.md#source-19)). The utilisation of 0.4 is an assumption, near the 38% to 43% Llama 3 reports ([15, Llama Team, 2024](29_references.md#source-15)); 989 TFLOP/s is the dense BF16 peak that the Commission's guidelines use for the H100 ([726, European Commission, 2025](29_references.md#source-726)).

| Quantity | Arithmetic | Result | Grade |
|---|---|---|---|
| Training compute | 6 × 70 × 10^9 × 1.4 × 10^12 | 5.88 × 10^23 FLOP | E5 |
| Model state | 16 B × 70 × 10^9 | 1.12 TB; at least 14 accelerators of 80 GB with no headroom, more in practice, before activations | E5 |
| Accelerator-hours | 5.88 × 10^23 / (989 × 10^12 × 0.4 × 3,600) | 4.13 × 10^5 H100-hours | E5 |
| Wall clock, 1,024 GPUs | 4.13 × 10^5 / 1,024 / 24 | 16.8 days | E5 |
| Wall clock, 4,096 GPUs | 4.13 × 10^5 / 4,096 / 24 | 4.2 days | E5 |

*Table 13.1: A worked sizing of a 70-billion-parameter dense model on 1.4 trillion tokens. Illustrative; derived (E5). Source: the book's arithmetic from Kaplan et al. (2020), Rajbhandari et al. (2020) and the Commission's guidelines.*

The wall-clock rows assume linear scaling and no failures (Appendix A, section A.13.1).

Parallelism spreads compute and state over chips, and each family puts a different load on the fabric. Chapter 11 owns collectives and topologies; the table gives each family's demand only.

| Family | What is split | Traffic | Preferred placement | Source |
|---|---|---|---|---|
| Data, with ZeRO | The batch; replicas of the model | Gradient reduction of 2Ψ elements per device per step in the baseline and in ZeRO stages 1 and 2 (optimiser states, then gradients, partitioned); 3Ψ in stage 3, which also partitions parameters | Scale-out | ([688, Rajbhandari et al., 2020](29_references.md#source-688)) |
| Tensor | Each layer | Two all-reduces per layer forward and two backward | Inside the scale-up domain; the source's rule is a degree up to the GPUs per server, and a 72-GPU rack enlarges the domain (the book's reading) | ([210, Narayanan et al., 2021](29_references.md#source-210)) |
| Pipeline | Layers into stages | Activations between consecutive stages; bubble time of (p−1)/m of ideal compute time | Across servers | ([210, Narayanan et al., 2021](29_references.md#source-210)), ([690, Huang et al., 2019](29_references.md#source-690)) |
| Expert | Experts over devices | All-to-all dispatch and combine; cost grows with the square root of the device count in GShard | The densest fabric available; DeepSeek-V3 spans eight nodes | ([691, Lepikhin et al., 2020](29_references.md#source-691)), ([22, DeepSeek-AI, 2024](29_references.md#source-22)) |
| Sequence or context (Ulysses design) | The sequence dimension | Two all-to-alls around attention; constant volume if sequence length and devices grow together | Scale-up; the head count bounds the degree of this design (the book's inference) | ([706, Jacobs et al., 2023](29_references.md#source-706)) |

*Table 13.2: What each parallelism family splits and what it sends over the fabric. Source: as cited in each row.*

With p pipeline stages and m micro-batches the bubble time is (p−1)/m of the ideal compute time, for a non-interleaved schedule with equal stage times; the idle share of the step is (p−1)/(m+p−1) ([210, Narayanan et al., 2021](29_references.md#source-210)). For 16 stages that is 19.0% at 64 micro-batches and 5.5% at 256 (assumed counts, the book's arithmetic, E5); interleaving divides the bubble by the number of chunks.

Real runs combine the families. Llama 3 405B used tensor 8, pipeline 16, context 1 and data 128 on 16,384 GPUs at 8,192 tokens, and context 16 and data 8 at 131,072 ([15, Llama Team, 2024](29_references.md#source-15)). DeepSeek-V3 used 16-way pipeline, ZeRO-1 data parallelism and 64-way expert parallelism over eight nodes with no tensor parallelism, with NVLink at 160 GB/s against 50 GB/s of InfiniBand ([22, DeepSeek-AI, 2024](29_references.md#source-22)); its expert traffic crosses the scale-out network. The sources support a weaker statement than a clean split: tensor traffic inside the scale-up domain, expert traffic on the densest fabric the layout allows.

## Utilisation: what large runs reach and why reports do not compare

Model FLOPs utilisation (MFU, defined in Chapter 2) is observed model FLOP/s over theoretical peak; hardware FLOPs utilisation (HFU) also counts recomputed activations ([17, Chowdhery et al., 2022](29_references.md#source-17)). Every row below is developer-reported (E4) unless marked.

| Run | Year | Hardware and scale | Reported | Limitation |
|---|---|---|---|---|
| PaLM 540B | 2022 | 6,144 TPU v4 | MFU 46.2%, HFU 57.8% ([17, Chowdhery et al., 2022](29_references.md#source-17)) | Comparison rows for other models are PaLM's recomputations |
| Megatron-LM, 1T | 2021 | 3,072 A100 | 502 PFLOP/s, 52% of peak per GPU, a throughput share and not a stated MFU ([210, Narayanan et al., 2021](29_references.md#source-210)) | NVIDIA's own system; a time estimate, not a completed run |
| Megatron-LM, sequence parallelism | 2022 | A100; 2,240 GPUs for 530B | MFU 41.5% to 56.3%; 54.2% at 2,240 GPUs; HFU up to 57.0% ([689, Korthikanti et al., 2022](29_references.md#source-689)) | Vendor-run |
| OPT-175B | 2022 | 992 A100 | 147 TFLOP/s per GPU, 47% of 312 (E5, the book's derivation) ([693, Zhang et al., 2022](29_references.md#source-693)) | No MFU stated |
| BLOOM 176B | 2022 | 384 A100 | 156 TFLOP/s, about half of peak ([694, BigScience Workshop, 2022](29_references.md#source-694)) | Fastest configuration, not the run average |
| MegaScale, 175B | 2024 | 12,288 Ampere GPUs | MFU 55.2%, down from 59.1% as GPUs grow at fixed batch ([600, Jiang et al., 2024](29_references.md#source-600)) | Production MFU not reported |
| Llama 3 405B | 2024 | 8,192 and 16,384 H100 | BF16 MFU 43%, 41% and 38% at 131,072 tokens; 430, 400 and 380 TFLOP/s ([15, Llama Team, 2024](29_references.md#source-15)) | Peak value not stated; the TFLOP/s are 43.5%, 40.4% and 38.4% of 989, so the 41% does not follow from 989 |
| Olmo 3 | 2025 | H100 | About 43% (7B) and 41% (32B) ([695, Olmo Team, 2025](29_references.md#source-695)) | Denominator not quoted |
| DeepSeek-V3 | 2024 | 2,048 H800, FP8 | No MFU; 343 TFLOP/s per GPU averaged over the 2.664 million pre-training GPU-hours (E5; 327 on the 2.788 million total) ([22, DeepSeek-AI, 2024](29_references.md#source-22)) | Not an MFU: FP8 and BF16 mixed, H800 peak not read |
| Llama 4 Behemoth | 2025 | 32K GPUs, FP8 | 390 TFLOP/s per GPU ([704, Meta, 2025](29_references.md#source-704)) | No GPU model, peak or MFU; "still training" in April 2025, later status not verified |

*Table 13.3: Reported utilisation of large training runs. Developer-reported (E4) unless marked. Source: as cited in each row.*

The highest MFU stated in the table for a paper's largest configuration is 56.3% (Korthikanti et al., A100), then 55.2% (MegaScale, which reports 59.1% to 65.3% at smaller scales); the lowest are the large open reports on H100 at 38% to 43%. The 57.0% and 57.8% are HFU. No source examined measures an LLM run's MFU independently of its developer. The 38% to 56% is the range of the rows in this table at each paper's largest configuration; for completed runs it is 38% to about 47% (PaLM, Llama 3, Olmo 3, OPT), and the higher values are vendor-run throughput benchmarks, a time estimate and MegaScale. Chapter 2's 21.3% to 46.2% is a narrower set: the models of the PaLM table (GPT-3, Gopher, Megatron-Turing NLG, PaLM) with Llama 3. The ranges differ because the sets differ, not because a source disagrees.

Four things keep the numbers apart. The formula differs (PaLM's 46.2% is 45.7% without attention FLOPs). The denominator differs: a reseller's copy of NVIDIA's September 2022 H100 datasheet shows 2,000 TFLOP/s "with sparsity" and says the figure is half without ([738, NVIDIA, 2022](29_references.md#source-738)). The precision differs: the GH200 datasheet gives 1,979 TFLOP/s dense for FP8 against 990 for BF16 ([519, NVIDIA Corporation, 2025](29_references.md#source-519)), so the same FLOP/s is half the MFU against an FP8 peak, and DeepSeek-V3 and Llama 4 train in FP8. An MFU does not rank chips.

Dividing 3.8 × 10^25 FLOP by the 30.84 million H100 GPU-hours on Meta's model card ([710, Meta, n.d.](29_references.md#source-710)) gives 342 TFLOP/s per GPU over the run (E5), 34.6% of 989, below the paper's 380 to 430. Effective time of 90% would explain the low end (380 × 0.9 = 342) but not the high end, and the model card's hours may include other stages; the residual is unverified. For T0 this limits what can be said. Between PaLM (46%, TPU v4) and Llama 3 (38% to 43%, H100) reported MFU fell as peak per chip grew, but formula, precision and denominator differ, so the pair is not a trend. A run at 40% of peak shows that peak arithmetic is not what runs achieve; it does not show which layer limits them, because achievable matrix throughput sits below peak (power-capped clocks, kernels bound by **L2 Memory**, non-matrix operations) and no source decomposes the remaining 60% into those, communication, pipeline idle time, imbalance and restarts.

## Failures and checkpoints at scale

In a 54-day snapshot of Llama 3 405B pre-training on 16K H100, Meta recorded 466 job interruptions, 47 planned and 419 unexpected; about 78% of the unexpected ones were attributed to confirmed or suspected hardware, manual intervention was needed three times, and effective training time stayed above 90% (E4) ([15, Llama Team, 2024](29_references.md#source-15)). That is 7.8 unexpected interruptions a day, one every 3.1 hours, or one per roughly 50,000 GPU-hours (E5, assuming all 16,384 GPUs ran throughout). MegaScale restarted more than 100 times on more than 10,000 GPUs ([600, Jiang et al., 2024](29_references.md#source-600)). Meta's cluster study projects a mean time to failure of 1.8 hours for a 16,384-GPU job and 0.23 hours for 131,072 GPUs (E2; an extrapolation from a failure model on A100 clusters) ([699, Kokolis et al., 2025](29_references.md#source-699)). Silent data corruption is 6 of the 419; wider evidence is on CPUs ([696, Dixit et al., 2021](29_references.md#source-696)), ([697, Hochschild et al., 2021](29_references.md#source-697)); Chapter 23 owns reliability.

**Checkpoint arithmetic.** A checkpoint of a 405-billion-parameter dense model holding the 32-bit parameter copy and the two Adam moments (12 bytes per parameter) is 4.86 TB; with the full 16 bytes 6.48 TB, or 297 to 396 MB per GPU over 16,384 GPUs, inside the 1 MB to 4 GB per GPU that Llama 3 reports; its file system sustained 2 TB/s, and checkpoint writes were bursty ([15, Llama Team, 2024](29_references.md#source-15)). At 2 TB/s, which no single job gets on a shared system, 4.86 TB takes 2.4 s; at 100 GB/s, 49 s; at 10 GB/s, 486 s (E5).

For write cost δ, mean time to failure M and restart time R, Kokolis et al. use checkpoint intervals they name after Young and Daly ([699, Kokolis et al., 2025](29_references.md#source-699)); the primary papers were not read. The first-order rule gives an interval τ = √(2δM) and a lost fraction of about δ/τ + τ/(2M), plus R/M. It holds when δ and τ are small against M. The table therefore also gives the exact value for exponential failures, effective time = τ / (M e^(R/M) (e^((τ+δ)/M) − 1)), at the best interval (E5; the book's derivation, with a 5-minute restart assumed).

| Case | First-order interval | First-order effective time | Exact best interval | Exact effective time |
|---|---|---|---|---|
| M = 1.8 h, write 300 s | 33 min | 0.65 | 30 min | 0.69 |
| M = 2.5 h, write 10 s | 7 min | 0.92 | 7 min | 0.92 |
| M = 3.1 h (Llama 3 observed), write 300 s | 43 min | 0.74 | 40 min | 0.76 |
| M = 3.1 h, write 60 s | 19 min | 0.87 | 19 min | 0.88 |
| M = 3.1 h, write 30 s | 14 min | 0.90 | 13 min | 0.90 |
| M = 3.1 h, write 10 s | 8 min | 0.93 | 8 min | 0.93 |

*Table 13.4: Checkpoint interval and effective time under first-order and exact failure models. Illustrative; derived (E5). Source: the book's derivation, with the failure model of Kokolis et al. (2025).*

The second row agrees with Kokolis et al., who find that an effective training time ratio of 0.9 at about 12,000 GPUs needs a write overhead of about 10 seconds (an analytical model on A100 clusters). At the observed Llama 3 rate (E5), effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less, if Meta's metric is defined like this model's. Writing 4.86 TB in 30 seconds needs about 160 GB/s, 8% of the 2 TB/s that Llama 3's whole file system sustained, and the operators wrote first to memory: MegaScale writes each worker's state to host memory, resumes training and moves it to storage in the background ([600, Jiang et al., 2024](29_references.md#source-600)); the research system Gemini, not Google's model, likewise checkpoints to the memory of the host machines ([698, Wang et al., 2023](29_references.md#source-698)); Google replaced periodic writes to storage with in-memory copies and raised the goodput of its largest Gemini job from 85% to 97% ([372, Gemini Team, 2023](29_references.md#source-372)); PyTorch offers an asynchronous save ([705, PyTorch, 2026](29_references.md#source-705)). The requirement is a write time to host memory with a drain rate to storage that keeps up, and software that overlaps them; peak storage bandwidth is a sizing item, not the specification.

Llama 3 also reports instant power swings of tens of megawatts when all GPUs wait for a checkpoint or restart together, a developer statement without data (E4) ([15, Llama Team, 2024](29_references.md#source-15)). 16,384 GPUs at the DGX H100 node maximum of 1.275 kW draw about 21 MW (E5), so a swing of tens of megawatts is of the order of the whole IT load. No source examined measures a training load profile; Chapter 16 takes up the grid side.

## MLPerf Training: the audited comparison and its limits

MLPerf Training measures wall-clock time to a stated quality target; the Closed division requires the reference model and the Available category admits only components that can be bought or rented ([33, MLCommons, 2026](29_references.md#source-33)). Results are E1 in the sense stated above. The v5.0 round of 4 June 2025 introduced Llama 3.1 405B pre-training ([230, MLCommons, 2025](29_references.md#source-230)); v6.0 followed on 16 June 2026 ([180, MLCommons, 2026](29_references.md#source-180)); v6.1 of 16 November 2026 had 153 systems and 250 results, with the largest Closed systems at 10,240 GPUs and 8,192 TPU7x chips, and retired the 405B benchmark because large dense models "are no longer representative of large-scale pretraining" ([35, MLCommons, 2026](29_references.md#source-35)), ([707, MLCommons, 2026](29_references.md#source-707)). The last dense-model results are those of v6.0. Only MLPerf Training was searched.

The limits are specific.

- **A slice, not a run.** The 405B benchmark resumes from a trained checkpoint and stops at a log perplexity of 5.6; the median of three runs counts ([709, Liu et al., 2025](29_references.md#source-709)), ([30, MLCommons, 2026](29_references.md#source-30)).
- **Who runs it.** Entries come mostly from vendors and cloud partners on their own systems at sizes they choose (the book's reading of the submitter field) ([708, MLCommons, 2026](29_references.md#source-708)). All Llama 3.1 405B rows are NVIDIA-based; no AMD or Google result exists for it, nor for DeepSeek-V3 on AMD.
- **Precision.** The rules require the lowest precision used to be logged only from v6.1 ([30, MLCommons, 2026](29_references.md#source-30)); the v5.0 rows carry no precision field, and none is claimed for them.
- **Software year.** On the same 512-GPU GB200 configuration the time fell from 121.76 minutes in v5.0 to 84.94 in v5.1, 30.2% less, with newer software and no hardware change.  Two v5.0 submitters on the same hardware differ by 0.55% ([708, MLCommons, 2026](29_references.md#source-708)).
- **Energy.** MLPerf Power is optional: five energy-measured Closed training rows since v5.0, none for Llama 3.1 405B or DeepSeek-V3 ([708, MLCommons, 2026](29_references.md#source-708)). Its boundary is the system under test, without PUE ([28, Tschand et al., 2025](29_references.md#source-28)).

| Accelerator | Round | Submitter | Minutes to target | Note |
|---|---|---|---|---|
| H100 SXM5 80 GB | v5.0 | NVIDIA | 269.12 | NeMo 25.01; 64 nodes of 8 |
| H200 SXM 141 GB | v5.1 | Nebius | 237.61 | NeMo 25.01; cloud |
| GB200 | v5.0 | NVIDIA | 121.76 | NeMo 25.04; 128 nodes of 4 |
| GB200 | v5.0 | CoreWeave, IBM, NVIDIA | 121.09 | Cloud |
| GB200 | v5.1 | NVIDIA | 84.94 | NeMo 25.09 |
| GB300 | v5.1 | NVIDIA | 64.61 | |
| GB300 | v6.0 | NVIDIA | 58.34 | nvfp4 recorded |

*Table 13.5: Minutes to target for Llama 3.1 405B pre-training slice on 512 accelerators, MLPerf Training. Source: MLCommons (2026), results dashboard ([708, MLCommons, 2026](29_references.md#source-708)); E1 (audited, vendor-run).*

The closest same-round, same-size pair is H100 and GB200 in v5.0, 269.12 against 121.76 minutes, a ratio of 2.21 (derived from E1 times). Both are NVIDIA submissions with different NeMo releases (25.01 and 25.04), so it is not shown to be a silicon effect. If software alone had cut the time as much as between v5.0 and v5.1 on GB200 (a factor of 1.43), the silicon-only ratio would be 1.54; the silicon share lies between about 1.5 and 2.2 (E5, the book's inference). Ratios across rounds (H200 over GB200 in v5.1, 2.80; H200 over GB300 in v5.1, 3.68; H100 v5.0 over GB300 v6.0, 4.61) mix silicon, software, precision and submitter.

Two comparisons across chip families exist, both on other benchmarks. On DeepSeek-V3 in v6.1, 8,192 GB300 took 1.53 minutes and 8,192 TPU7x 1.70, 11% apart, both vendor-run, Google on a single interconnect slice, with no energy or cost. On the 8B benchmark at eight accelerators, vendor-tuned, the AMD MI355X took 86.84 to 92.83 minutes in v6.0 against 82.21 to 85.37 for B200, 5.6% to 8.7% longer; in v6.1 it took 72.94 to 78.34, against 69.68 to 78.25 for eight B300, so that gap had closed, while the 8-accelerator GB300 rows (52.40 to 63.68) and Rubin rows (36.24 to 38.22) stayed faster (NVIDIA states that Vera Rubin NVL72 has shipped; no delivery count is public). A 128-accelerator MI355X entry took 14.07 minutes (Crusoe, cloud, over Ethernet) ([708, MLCommons, 2026](29_references.md#source-708)). This is audited evidence on one small, vendor-tuned benchmark; it does not test fit across W1 at scale.

## Training energy: a worked example and what is published

### Worked example: the energy and time of a stated run on two generations

The run is the Llama 3.1 405B slice of MLPerf Training on 512 accelerators, H100 against GB200, both in v5.0. The times are E1. No audited energy exists for this benchmark, so the energy is built from vendor ratings (E3): an estimate (E5), not a measurement, for a slice and not a full run. The ratings are ceilings or nominal design figures, not guaranteed bounds. The H100 input is 10.2 kW maximum for a DGX H100 node of eight GPUs, 1.275 kW per GPU, with host CPUs, memory and fans but without scale-out switches or cooling ([718, NVIDIA, n.d.](29_references.md#source-718)); the submission's node is assumed to be of that class. The GB200 input is about 120 kW nominal for an NVL72 rack of 72 GPUs, 1.667 kW per GPU, including NVLink switch trays and Grace CPUs but not the cooling plant or scale-out network ([149, NVIDIA Corporation, 2026](29_references.md#source-149)); NVIDIA later gives 125 kW provisioned, and 90 kW with a software power limit, vendor-reported for an inference workload ([741, NVIDIA, 2026](29_references.md#source-741)); provisioned is not drawn power, and Chapter 16 governs the rack-power figures of this book. The measured anchor is a GPT-3 run in v4.0 on 512 H100 that drew about 973 W per GPU at the AC system boundary ([708, MLCommons, 2026](29_references.md#source-708)): E1 for its own run, E5 as applied here, because the benchmark, round and software year differ.

```python
"""Energy bracket for the MLPerf Training Llama 3.1 405B slice on 512 accelerators.
Time: derived from E1 (MLPerf Training, Closed, Available; source 708). Power: E3 ratings
(718, 149, 741) or one E1 measurement of another run (708). Results: E5, estimates.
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
| Ratings against ratings | DGX H100 node maximum, 652.8 kW, 2,928 kWh | NVL72 rack provisioned at 125 kW, 888.9 kW, 1,804 kWh | 1.62 | Each side is a ceiling that overstates draw by an unknown amount. The rack figure includes the NVLink switch trays, which the node figure matches only inside the node; both include host CPUs, so the boundaries differ in the switch fabric and the direction is unknown |
| Measured against nominal | 973 W per GPU from another run, 498.2 kW, 2,234 kWh | NVL72 nominal at 120 kW, 853.3 kW, 1,732 kWh | 1.29 | The H100 figure is an AC wall measurement of an older benchmark; the GB200 figure is a design figure. Direction unknown |

*Table 13.6: Energy ratio of the H100 and GB200 slices under two boundary pairs. Illustrative; derived (E5). Source: the book's arithmetic from NVIDIA ratings and MLCommons results.*

The time is 2.21 times shorter on the newer part; the energy ratio is between about 1.3 and 1.6 for the two boundary pairs, which are not like for like (E5), because a GB200 draws more per accelerator at the rack boundary (1.667 kW, or 1.736 kW provisioned) than the DGX H100 does at the node boundary (1.275 kW). At the 90 kW limit the GB200 slice would take 1,299 kWh and the ratios would be 2.25 and 1.72. The run used 512 of the 576 positions in eight racks, so per-GPU attribution is used; eight whole racks at 125 kW would be 2,029 kWh.

Not comparable: facility overhead, absent from both; the software; the unrecorded precision; the vendor as submitter; and the task, since a slice is not the energy to train a model. The H100 slice used 2,296 GPU-hours, 0.0074% of the 30.84 million that Meta reports for the whole 405B run on that GPU type ([710, Meta, n.d.](29_references.md#source-710)), about eight minutes of the full 16,384-GPU cluster (E5). 

### Training energy as published

No published figure covers the energy of Llama 3.1 405B. Meta's model card gives 30.84 million H100 GPU-hours for it and 8,930 t CO2eq location-based, on a basis of the peak power rating per GPU adjusted for power usage efficiency, with no PUE, grid factor or MWh (E4) ([710, Meta, n.d.](29_references.md#source-710)). The book's arithmetic gives 21.6 GWh at 700 W per GPU, 30.0 GWh at the 973 W anchor and 39.3 GWh at the node maximum, before facility overhead (E5); Appendix A, section A.13.3, derives the ledger terms. As a cross-check, Patterson et al.'s 1,287 MWh for GPT-3 ([53, Patterson et al., 2021](29_references.md#source-53)) scaled by the FLOP ratio (121) and the FLOP/s per watt of an H100 over a V100 gives 20 to 24 GWh with PUE, against 21.6 before it: the same order (E5).

| Report | What is published | Boundary | Grade |
|---|---|---|---|
| Llama 3.1 card ([710, Meta, n.d.](29_references.md#source-710)) | 30.84M GPU-hours (405B); emissions; no MWh | Peak GPU power rating adjusted for PUE | E4 |
| Llama 4 card ([711, Meta, n.d.](29_references.md#source-711)) | 7.38M GPU-hours (Scout 5.0M, Maverick 2.38M); 1,999 t CO2eq | Same wording | E4 |
| BLOOM ([712, Luccioni et al., 2022](29_references.md#source-712)) | 433,196 kWh = 1,082,990 GPU-hours × 400 W; idle adds 256,646 kWh | GPU TDP only; no PUE; CPUs excluded | E5 |
| OLMo 7B ([713, Groeneveld et al., 2024](29_references.md#source-713)) | 239 MWh | Node power measured every 25 ms, times nodes, times PUE 1.1; a lower bound | E4 |
| GPT-3 ([53, Patterson et al., 2021](29_references.md#source-53)) | 1,287 MWh | 330 W per V100 (OpenAI-measured) × PUE 1.10 (OpenAI-told), 10,000 V100 for 14.8 days; outside estimate | E5 |
| DeepSeek-V3 ([22, DeepSeek-AI, 2024](29_references.md#source-22)) | 2.788M H800 GPU-hours; USD 5.576M at an assumed USD 2 per GPU-hour | No energy; excludes research and ablations | E4 |
| gpt-oss-120b ([714, OpenAI, 2025](29_references.md#source-714)) | 2.1M H100-hours | No energy or FLOP | E4 |
| Mistral Large 2 ([715, Mistral AI, 2025](29_references.md#source-715)) | 20.4 kt CO2e over 18 months of use, with embodied impacts | Life cycle; not training energy | E4 |

*Table 13.7: Published training-energy and compute reports and their boundaries. Source: as cited in each row.*

The boundaries differ, so the MWh figures are not comparable.

The AI Act does not fix the boundary. Annex XI, Section 1, point 2 requires providers of general-purpose AI models to document "(d) the computational resources used to train the model (e.g. number of floating point operations), training time, and other relevant details" and "(e) known or estimated energy consumption of the model", and allows energy to be estimated from the computational resources ([390, European Union, 2024](29_references.md#source-390)). Under Article 53(1)(a) this goes to the AI Office and national authorities upon request; the Model Documentation Form asks for energy in MWh to two significant figures with a methodology, because no delegated act under Article 53(5) fixes one ([717, European Commission, 2025](29_references.md#source-717)); none was found. Until a method or standard sets the boundary, energy figures from different developers are a list of methods, not a ranking.

## The counter-position: training is a small share of lifetime compute

The counter-position is best stated per served token. A model's training cost is fixed once and every token it serves divides it, so for a model in broad use inference hardware comes to dominate spend and the buyer's attention belongs to Chapter 14. The Chinchilla authors argue that a large model's energy cost "is amortized through its usage for inference and fine-tuning" ([19, Hoffmann et al., 2022](29_references.md#source-19)). The measured shares support the first half only. Google reported that machine learning was 10% to 15% of its energy in each of the three years before February 2022, three fifths inference and two fifths training (40%) ([700, Patterson, 2022](29_references.md#source-700)). Meta's AI power capacity split roughly 10:20:70 across experimentation, training and inference (training 20%) ([701, Wu et al., 2022](29_references.md#source-701)). Patterson et al. repeat, second-hand (E5), 2019 claims by NVIDIA and Amazon that 80% to 90% of machine learning workload is inference ([53, Patterson et al., 2021](29_references.md#source-53)).

The evidence depends on the definition, the unit (energy, power capacity, FLOP or money) and the year. The fleet figures predate large language model serving at scale and concern recommendation, search and translation; Google states no boundary, and Meta's figure is power capacity, not energy. Against the counter-position for a developer, Epoch estimates that OpenAI's 2024 cloud compute cost about USD 5 billion for research and development against about USD 2 billion for inference, with the final GPT-4.5 run at about USD 386 million ([702, You, 2025](29_references.md#source-702)). It derives from press reports that Epoch says "should not be considered completely reliable", measures rental cost, not energy, and covers one firm in one year (E5). Final training runs were 9.6% of research and development compute spending at OpenAI in 2024, 22.6% at MiniMax and 12.3% at Z.ai ([703, Denain & Wu, 2026](29_references.md#source-703)); that compares the final run with research, not training with inference.

The answer is scoped. For an organisation that does not release a model, the book reasons, without a measurement, that its training demand is the fine-tuning of Mode 4, small beside serving on the assumption of HWD-NR-1301. For a developer the evidence is mixed, fleet shares from before the serving boom on one side and one E5 estimate for one lab in 2024 on the other, and no measurement for a recent frontier model was found: "mixed, not measured for recent frontier models".

## Thresholds: what the AI Act counts and what 10^25 FLOP takes

This section is not legal advice; Chapter 22 owns the duties. The text is Regulation (EU) 2024/1689 (the AI Act) in the consolidated version of 27 July 2026, read through the Publications Office's Cellar service ([725, European Union, 2026](29_references.md#source-725)). Article 51(2) presumes a general-purpose AI model to have high impact capabilities when the cumulative computation used for its training, measured in floating point operations, is greater than 10^25; Article 51(3) empowers the Commission to amend that threshold by delegated act. Under Article 52(1) the provider notifies the Commission without delay and within two weeks after the requirement is met or it becomes known that it will be met, so the duty can arise before training ends. Article 52(2) lets the provider present, with the notification, sufficiently substantiated arguments that the model does not present systemic risk, so the presumption is rebuttable.

The Commission's guidelines C(2025) 7719 of 19 November 2025 supply the counting rules ([726, European Commission, 2025](29_references.md#source-726)). The indicative criterion for a general-purpose AI model is training compute above 10^23 FLOP with the ability to generate language, text-to-image or text-to-video; it is indicative, not a legal threshold and not a threshold for any duty. Cumulative training compute covers pre-training, synthetic data generation (discarded samples included), fine-tuning and weight merging, not evaluation, red teaming, distillation parents, reward models or recomputed activations. Any method is accepted within an overall error margin of 30%; two are named, hardware-based, C = N × L × H × U (units, seconds, peak FLOP/s, utilisation), and architecture-based. All operations count equally whatever the precision. For a modification the indicative criterion is compute above one third of the original's, or, if unknown, one third of 10^25 (3.3 × 10^24) with systemic risk and one third of 10^23 (3.3 × 10^22) otherwise.

**Dense and sparse models.** The architecture-based approach defines compute as the number of full passes times the operations per full pass (paragraph 128). Paragraph 129 gives C ≈ 6·P·D "for some dense large language models based on the transformer architecture", where P is "the total number of model parameters"; footnote 14 qualifies "large" for the context term, and the guidelines contain no treatment of a mixture of experts. For a dense model total and activated parameters coincide. For DeepSeek-V3, read literally, P gives 5.96 × 10^25 FLOP, above the presumption; counted as operations per pass on the activated parameters it is 3.29 × 10^24, a third of it. The estimate depends on that reading, which the guidelines do not settle (E5); the hardware-based method does not depend on it.

On status, Regulation (EU) 2026/1744 (the Digital Omnibus on AI) amends neither Articles 51 to 55 and 101 nor Annexes XI to XIII ([391, European Union, 2026](29_references.md#source-391)). No delegated act amending the 10^25 figure and no list under Article 52(6) was found; the Code of Practice signatory list is a different list ([727, European Commission, 2026](29_references.md#source-727)). Any revision date is *speculation*. The United States' Executive Order 14110 set interim reporting conditions at 10^26 operations and is listed as rescinded on 20 January 2025; no current US threshold is stated here ([739, Biden, 2023](29_references.md#source-739)), ([740, Trump, 2025](29_references.md#source-740)).

The table gives what 10^25 FLOP takes on stated chips: chip-hours are 10^25 / (peak × MFU × 3,600) (E5), at the dense BF16 peak, with the machine used whole by one job and no failures, which no allocation permits.

| Chip and dense BF16 peak | Chip-hours at MFU 0.3, 0.4, 0.5 | Days at MFU 0.4 on a stated machine |
|---|---|---|
| A100, 312 TFLOP/s ([737, NVIDIA, 2021](29_references.md#source-737)) | 29.7M, 22.3M, 17.8M | Leonardo, 13,824 A100: 67 days. Berzelius Ampere, 752 A100: 1,233 days (3.4 years) |
| H100, 989 TFLOP/s ([726, European Commission, 2025](29_references.md#source-726)) | 9.4M, 7.0M, 5.6M | 16,384 H100, the Llama 3 scale: 17.9 days. 512 H100, the MLPerf size: 571 days (1.6 years) |
| GH200, 990 TFLOP/s ([519, NVIDIA Corporation, 2025](29_references.md#source-519)) | 9.4M, 7.0M, 5.6M | JUPITER Booster, about 24,000: 12.2 days. Arrhenius, 1,528: 191 days (0.52 year) |

*Table 13.8: What 10^25 FLOP takes on stated chips. Illustrative; derived (E5). Source: the book's arithmetic from the datasheets and guidelines cited in the first column.*

The 12.2 days assume that one job holds the whole of JUPITER Booster (No. 5 on the November 2026 TOP500), at an assumed MFU of 0.4 (the MFU evidence is A100, H100 and TPU v4, not GH200), with no failures, at the dense BF16 peak: a bound that no allocation grants, not a capability claim. Llama 3 405B, at 3.8 × 10^25 FLOP, is 3.8 times the presumption, and DeepSeek-V3 is a third of it on activated parameters and 6 times it on total parameters (E5). Epoch's files hold 25 models at or above 10^25 FLOP in the large-scale file, 26 in the notable file and 28 in the all-models file, and 4 at or above 10^26 in each (the book's filter, Appendix A, section A.13.6; E5) ([721, Epoch AI, 2026](29_references.md#source-721)). How many were notified under Article 52(1) is not public.

## Who in Europe can train what, and how large the clusters are

### The largest clusters, as reported

Cluster reports differ in grade, scope and tense; single-run sizes are mostly not public.

| Report | Statement | Grade and limit |
|---|---|---|
| Meta, 12 March 2024 ([723, Lee et al., 2024](29_references.md#source-723)) | Two clusters of 24,576 H100 (RoCE and InfiniBand, 400 Gbps endpoints) used for Llama 3, which trained on up to 16K GPUs; a target of 350,000 H100 by end of 2024 | E4. The 350,000 was a target |
| MLPerf Training v6.1 ([707, MLCommons, 2026](29_references.md#source-707)) | Largest Closed systems 10,240 GPUs and 8,192 TPU7x | E1. What submitters chose to enter |
| Amazon, Project Rainier ([238, Amazon, 2025](29_references.md#source-238)) | "Nearly half a million Trainium2 chips" in use; Anthropic expected on more than a million by end of 2025 across training and inference | E4. "One of the world's largest" is marketing wording; the million spans sites and purposes |
| Microsoft, Fairwater ([724, Guthrie, 2025](29_references.md#source-724)) | A flat network over hundreds of thousands of GPUs, 72-GPU racks; "will deliver 10X the performance of the world's fastest supercomputer today" | E4. Announced (*expected*, a vendor statement); no benchmark, precision, MW or date |
| Epoch AI, 4 December 2026 ([720, Epoch AI, 2026](29_references.md#source-720)) | Estimated IT power, excluding cooling: Colossus 2 about 1,246 MW, New Carlisle about 1,037 MW, Stargate Abilene about 824 MW; planned end states of 2,263 MW (2028) and 2,064 MW (2029) | E5. By Epoch's account within a factor of 1.4 of the truth in about 80% of cases; capacity of a facility, not a run |

*Table 13.9: Reported sizes of the largest clusters. Source: as cited in each row.*

A cluster is not a run: Meta trained on up to 16K of 24,576 GPUs, and vendor wording and Epoch's estimates cannot be tested or move between updates. Epoch reports that the power of the largest frontier training runs has grown about 2.2 times a year to above 100 MW (boundary not stated), and forecast 4 to 16 GW in 2030, not certain because supply is not modelled ([722, You & Owen, 2025](29_references.md#source-722)); an extrapolation, labelled *speculation*. For T0 only the unit matters: facilities are reported in megawatts at grade E5, with no run-level power measurement.

### European systems, AI Factories and Gigafactories

HPL, the TOP500's benchmark, is a double-precision (FP64) benchmark (the book's statement). JUPITER's 1.000 exaflop/s is therefore not AI throughput: the GH200's dense BF16 peak is 14.8 times its FP64 tensor peak (990 against 67 TFLOP/s) ([200, TOP500.org, 2026](29_references.md#source-200)), ([519, NVIDIA Corporation, 2025](29_references.md#source-519)). The AI Act counts FLOP whatever the precision, so the low-precision peak is the relevant figure. TOP500 entries are submitted by operators and the list is not an inventory.

| System | Operator and site | Accelerators | TOP500, November 2026 (HPL, FP64) | Status and access |
|---|---|---|---|---|
| JUPITER Booster | Jülich, Germany | About 24,000 GH200 (EuroHPC statement) | No. 5, 1,000.00 PFLOP/s | Operating; cornerstone of the JUPITER AI Factory ([730, EuroHPC JU, 2025](29_references.md#source-730)) |
| LUMI | CSC, Finland | AMD MI250X | No. 11, 379.70 | LUMI-G unavailable for new Large Scale allocations |
| Leonardo | CINECA, Italy | 13,824 A100 | No. 13, 241.20 | Booster unavailable for new Large Scale allocations |
| MareNostrum 5 ACC | BSC, Spain | H100 64 GB | No. 18, 175.30 | Largest stated allocation 4,644,864 GPU-hours; a GB200-based partition is described, not shown installed |
| Arrhenius | NAISS, Linköping | 1,528 GH200 | No. 45, 66.82 | Inaugurated 8 September 2026; shared by EuroHPC and NAISS in proportion to investment ([731, EuroHPC JU, 2026](29_references.md#source-731)) |
| Berzelius | NSC, Linköping | 752 A100 and 128 H200 (94 × 8, 16 × 8) | Berzelius3 (H200) No. 277; Berzelius (A100) No. 316; Berzelius2 (A100) No. 362 | Installed spring 2021, expanded 2023 and 2025; allocated by NSC through SUPR to Swedish academic researchers ([736, NSC, 2026](29_references.md#source-736)) |
| Sweden AI Factory | NAISS and RISE | Not specified | Not listed | Contract with Bull signed 21 April 2026, EUR 29.76 million; installation "will start in 2026" (*expected*, a programme statement; start not verified on 5 December 2026); not shown operating ([205, EuroHPC JU, 2026](29_references.md#source-205)) |
| Alice Recoque | TGCC, France | AMD "MI430x", announced | Not in ranks 1 to 300 | Announced |

*Table 13.10: Large European systems, TOP500 of November 2026. Source: EuroHPC JU, TOP500.org and NSC, as cited in the text.*

Accelerators and status are EuroHPC's statements (E4) ([683, EuroHPC JU, 2026](29_references.md#source-683)); ranks and Rmax are TOP500 entries (E1 as defined above) ([199, TOP500.org, 2026](29_references.md#source-199)); LUMI-G has 11,912 MI250X GPUs by its operator's account (Chapter 12). The smaller EuroHPC systems are mostly A100 (MeluXina, Karolina, Vega, Deucalion), with Discoverer on H200 and Daedalus on GH200. No source examined states the training compute of the European regions of the large clouds or of a European commercial lab, so this chapter does not say how much commercial compute exists in the Union. Every accelerator in the systems read is by NVIDIA or AMD; that is an observation about these sources, not a market share, and it bears on T5 as a dependency, not yet as an effect on delivery or cost.

**What has been trained.** The sources examined do not list the models trained on EuroHPC systems, their FLOP or GPU-hours, and no Article 52(1) notification is public. Two precedents exist. Berzelius trained GPT-SW3, with no FLOP given (E4) ([742, Knut and Alice Wallenberg Foundation, 2024](29_references.md#source-742)). BLOOM (176 billion parameters) trained on 384 A100 on Jean Zay, a French national supercomputer, for about 118 days and 1,082,990 GPU-hours in 2022 ([712, Luccioni et al., 2022](29_references.md#source-712)), ([694, BigScience Workshop, 2022](29_references.md#source-694)); at its fastest-configuration 156 TFLOP/s that is up to about 6.1 × 10^23 FLOP (E5). "Mid-size" here means 10^22 to 10^24 FLOP (the book's definition), where BLOOM falls. No source examined documents a European public-system run at 10^25.

**AI Factories.** EuroHPC states that 19 AI Factories and 13 antennas offer free, customised support to SMEs and start-ups ([732, EuroHPC JU, 2026](29_references.md#source-732)), and in November 2025 that older systems integrate AI Factories with "additional AI-optimised computing resources" to be added soon ([730, EuroHPC JU, 2025](29_references.md#source-730)). Fast Lane gives up to 50,000 GPU-hours for at most three months; Large Scale gives more than 50,000 GPU-hours for three, six or twelve months, peer reviewed. They are free for AI SMEs and pay-per-use for other industrial users; a separate science mode is free for eligible users ([733, EuroHPC JU, 2026](29_references.md#source-733)), ([734, EuroHPC JU, 2026](29_references.md#source-734)), ([735, EuroHPC JU, 2026](29_references.md#source-735)). These are the programme's own terms (E4). On 4 December 2026 the call pages marked Leonardo Booster and LUMI-G unavailable for new Large Scale allocations, and in Fast Lane MareNostrum 5 ACC, JUPITER Booster, Arrhenius GPU and MeluXina GPU, because of exceptionally high demand; by 30 December the Large Scale page marked all its systems unavailable for new allocations. The Large Scale page gives 4,644,864 GPU-hours as the largest allocation per proposal on MareNostrum 5 ACC and 339,000 GPU-hours available a month, 13.7 months by arithmetic, while the page itself states a minimum project duration of 12 months.

That allocation delivers 6.6 × 10^24 FLOP in BF16 at MFU 0.4 on H100-class chips, 66% of the presumption (10^25 needs MFU 0.60); at the FP8 dense peak of 1,979 TFLOP/s (GH200 datasheet, taken here as the H100's) the same hours and MFU give 1.3 × 10^25, though no source shows an MFU of 0.4 against an FP8 peak. A Fast Lane request of 50,000 GPU-hours delivers 7.1 × 10^22 in BF16, 0.7% of the presumption (E5). "No allocation reaches 10^25" is shown only for the largest MareNostrum 5 ACC allocation, in BF16.

**AI Gigafactories.** Council Regulation (EU) 2026/150 amends the EuroHPC regulation to define an AI gigafactory as a large-scale facility for the complete lifecycle of very large AI models. The Union contributes up to 17% of the capital expenditure of the computing infrastructure, Participating States shall at least match that contribution, and the consortium covers the remaining investment and the operating expenditure ([113, Council of the European Union, 2026](29_references.md#source-113)). Recital 6 sets the scale at three to four times the processors of the most powerful AI factories, unquantified. The call opened on 30 July 2026, with deadlines of 30 December 2026 (Lot 2) and 4 February 2027 (Lot 1) ([728, EuroHPC JU, 2026](29_references.md#source-728)). EuroHPC JU states up to seven gigafactories, selection in early 2027 and operations within 18 months (*expected*, a programme statement, not a decided instrument), with public funds mostly from the next Multiannual Financial Framework, not shown as decided (*speculation*) ([729, EuroHPC JU, 2026](29_references.md#source-729)). None is selected or operating. The series treats sovereignty in *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)), compute held elsewhere in *AI Export Control*, Chapter 4 ([8, Nordqvist, 2026](29_references.md#source-8)), and the research base in *AI Solver*, Chapter 24 ([9, Nordqvist, 2026](29_references.md#source-9)).

## What this means for a buyer

These are the book's conclusions.

1. **Size before shopping.** Compute (6ND), model state (about 16 bytes per parameter) and the parallelism layout fix the accelerator-hours, the memory and the class of fabric. 
2. **Buy sustained utilisation, not peak.** Ask for MFU at the stated scale with formula, denominator and precision, and plan at about 0.4; a figure above 0.5 is developer- or vendor-reported (E4) until you measure it.
3. **Put recovery in the specification.** Ask for the first-stage checkpoint write time at your state size, the drain rate to storage and the spare-node policy, with assumptions. At the Llama 3 failure rate (3.1 hours, 5-minute restart, exponential failures) about 30 seconds of blocking cost keeps effective time at 90% in this chapter's model (E5); Meta already exceeded 90% at an undisclosed cost.
4. **Use MLPerf for what it is.** It is audited time to a quality target for a slice, submitted by vendors. Do not compare across rounds, and write measured energy at a stated boundary into the contract.
5. **Treat the thresholds as a planning input.** The 10^23 FLOP criterion helps decide whether a model is a general-purpose AI model; it is not a threshold for any duty, and Article 53 duties attach to providers of such models, which a run alone does not make. The presumption at 10^25 triggers notification under Article 52(1), which the provider may accompany with arguments under Article 52(2); Article 53(2) exempts providers of some free and open-source models from points (a) and (b) of Article 53(1), but not models with systemic risk. Chapter 22 owns the duties.
6. **Size the estate from your own plan.** If you do not release a model, training is a small part of your demand and the spend falls on inference (Chapter 14). If you develop models, lifetime-share statistics do not decide the estate; the plan does.

## Planning a run in practice

### Practical guide: checking whether a planned run needs a notification and which European allocation fits

**Purpose.** Before a run is planned in hardware, estimate its cumulative compute as the Commission's guidelines count it, compare it with the thresholds, and match the accelerator-hours to an access mode.

**Roles.** The training lead owns the plan; the hardware architect the estimates; the AI Act compliance lead determines whether the organisation is a provider of a general-purpose AI model and owns any notification clock; the research-computing or procurement lead owns the allocation request.

**Steps.**

1. Ask the compliance lead whether the organisation will be a provider of a general-purpose AI model for this run, by training from scratch or by a modification large enough to count (Chapter 22).
2. Estimate cumulative compute twice: architecture-based, 6 × parameters × tokens, and hardware-based, units × seconds × dense peak FLOP/s × planned utilisation. For a mixture of experts compute 6 × activated and 6 × total parameters × tokens; if they fall on different sides of 10^25, as for DeepSeek-V3, treat the run as potentially across the line (the literal text of paragraph 129 favours total parameters, so a provider relying on activated parameters keeps its reasoning for the AI Office) and put the reading to the compliance lead.
3. If the methods differ by more than 30%, an input is wrong (the book's check, borrowing the guidelines' margin). Compare the larger with 10^25 (for a modification, one third of the original's compute, 3.3 × 10^22 if unknown); treat 7.7 × 10^24 (10^25 / 1.3) and above as potentially across the line.
4. If it crosses or may cross 10^25, name the owner of the two-week notification under Article 52(1) and start the clock from the compute plan, not from the end of training.
5. Convert to accelerator-hours, C / (peak × utilisation × 3,600), add a restart overhead of about 10% at large scale, and pick the mode: up to 50,000 GPU-hours, Fast Lane or local GPUs; above it, Large Scale. Check the live availability notice and each call's eligibility for your organisation type. Commit the record below and re-estimate when parameters, tokens or planned GPU-hours change by a quarter.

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
  mfu_planned: 0.40          # assumption; Llama 3 reports 0.38 to 0.43 (15)
estimates:                   # FLOP, cumulative training compute
  architecture_based: 8.4e+19   # 6 x parameters x tokens (726, paragraphs 127 to 129)
  hardware_based: 9.1e+19       # GPU hours x 3600 x 9.89e14 x 0.40 (726, paragraphs 123 to 126)
  margin_accepted: 0.30        # guidelines: overall error margin of 30% (726)
  methods_agree: true          # |9.1e+19 - 8.4e+19| / 8.4e+19 = 0.08, divided by the architecture value
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (726); indicative, not a duty threshold
  systemic_risk_presumption: 1.0e+25           # AI Act Article 51(2) (725)
  action_band_lower: 7.7e+24                   # book default: 1e25 / 1.3
  modification_fraction_of_original: 0.3333   # guidelines (726)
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

**Definition of done.** The record is in version control; both estimates agree within 30%; the compliance lead has signed the role decision; the allocation mode is chosen and availability checked on a stated date; where the estimate is at or above 7.7 × 10^24, a named owner holds the notification date; and the Model Documentation Form's compute and energy fields can be filled from the record.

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

*Table 13.11: Demand placed on training hardware by usage mode. Illustrative. Source: the book's reading.*

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions of this chapter, not facts of the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region fine-tunes small models occasionally; whether a national or EuroHPC allocation is open to it for heavy work is a question. The demand profile is HWD-NR-2501 (Chapter 25); the record above, HWD-NR-1301, is a training-run plan, not a second demand profile: a fine-tuning run of an assumed 7-billion-parameter dense model on 2 billion tokens: 8.4 × 10^19 FLOP, 0.08% of the 10^23 indicative criterion and 0.25% of the 3.3 × 10^22 modification fallback, so the question closes on the arithmetic. The harder question is the heavy work: above 50,000 GPU-hours it is a Large Scale request with peer review and a lead time, and the sources do not settle the route for a regional authority. The allocation owner settles it before a plan assumes a system.

Hansa Mutual has a research cluster for training and fine-tuning (W1) and catastrophe-model workloads. The profile assumes a research cluster of 512 H100-class accelerators, added by Chapters 13, 22 and 25: at that size 10^25 FLOP would take about 571 days at MFU 0.4, so a cluster of that order is a fine-tuning and research resource, not a platform for crossing the presumption.

## Summary

A training run's demands can be computed before any purchase: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter, over parallelism families that load the fabric differently. Completed runs report 38% to about 47% model FLOPs utilisation, vendor-run benchmarks up to 56%, in reports that differ in formula, denominator and precision. At 16,000 GPUs a run is interrupted every few hours; at the observed rate, effective time above 90% needs a blocking checkpoint cost of about 30 seconds or less (E5), which operators meet by writing first to host memory. The worked example gives a time ratio of 2.21 between H100 and GB200 at 512 accelerators (derived from E1 times, two NeMo releases) and an energy ratio of about 1.3 to 1.6 depending on the boundary, 1.7 to 2.3 if the GB200 rack is limited to 90 kW (E5; a bracket of boundary choices, not an estimate).

T0 is open, and this chapter supplies no test of it: runs reach well under peak, which is close to a truism, and MFU fell from PaLM to Llama 3 only across different hardware, precision and denominators. Which layer limits them is not shown, because no source decomposes step time across **L1 Silicon**, **L2 Memory** and **L3 Interconnect**; that the **binding constraint** is now **L4 Facility** and **L5 Energy** rests on E5 facility estimates, vendor announcements and one developer statement on power swings. T1 is open: the MI355X sits inside the B300 range on the 8B benchmark in v6.1, the one comparison across families at scale (TPU7x and GB300, 11% apart) is vendor-run without energy or cost, and neither MLPerf nor the TOP500 is independent of its submitter. T3 (buildings are slower than the vendor cadence of chips; the site and the power are decided before the chip) has no evidence here either way: its falsifier needs facility delivery data that no source examined supplies, and the one observation, an A100 machine installed in 2021 still in service, bears on how long buyers keep accelerators, not on building times. T5 is consistent and untested: every accelerator in the European systems read is from NVIDIA or AMD, but no effect on delivery or cost was measured.

The 10^25 FLOP presumption of Article 51(2) is counted by a method the guidelines leave open for a mixture of experts: DeepSeek-V3 is 3.3 × 10^24 on activated parameters and 6.0 × 10^25 on total parameters. 10^25 FLOP is about 12 days of all of JUPITER Booster under assumptions no allocation grants,; months to years on mid-range machines; the largest allocation stated for MareNostrum 5 ACC reaches 66% of it in BF16. European public systems have trained mid-size models, BLOOM at about 6 × 10^23 FLOP among them; no source examined documents a run at 10^25, and the AI Gigafactories are a call with none selected. The measured fleets show training at 20% to 40%, before large language model serving; for organisations that do not release a model, a small share is the book's reasoning, not a measurement; for developers the evidence is mixed.

## Sources

1. **Kaplan et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361. ([18, Kaplan et al., 2020](29_references.md#source-18))
2. **Hoffmann et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556. ([19, Hoffmann et al., 2022](29_references.md#source-19))
3. **Rajbhandari et al. (2020).** *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models.* arXiv:1910.02054. ([688, Rajbhandari et al., 2020](29_references.md#source-688))
4. **Korthikanti et al. (2022).** *Reducing Activation Recomputation in Large Transformer Models.* NVIDIA. ([689, Korthikanti et al., 2022](29_references.md#source-689))
5. **Narayanan et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* arXiv:2104.04473. ([210, Narayanan et al., 2021](29_references.md#source-210))
6. **Huang et al. (2019).** *GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism.* Google. ([690, Huang et al., 2019](29_references.md#source-690))
7. **Lepikhin et al. (2020).** *GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding.* Google. ([691, Lepikhin et al., 2020](29_references.md#source-691))
8. **Fedus et al. (2022).** *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity.* Journal of Machine Learning Research 23. ([692, Fedus et al., 2022](29_references.md#source-692))
9. **DeepSeek-AI (2024).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437. ([22, DeepSeek-AI, 2024](29_references.md#source-22))
10. **Llama Team (2024).** *The Llama 3 Herd of Models.* AI @ Meta. ([15, Llama Team, 2024](29_references.md#source-15))
11. **Chowdhery et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* Google. ([17, Chowdhery et al., 2022](29_references.md#source-17))
12. **Zhang et al. (2022).** *OPT: Open Pre-trained Transformer Language Models.* Meta AI. ([693, Zhang et al., 2022](29_references.md#source-693))
13. **BigScience Workshop (2022).** *BLOOM: A 176B-Parameter Open-Access Multilingual Language Model.* ([694, BigScience Workshop, 2022](29_references.md#source-694))
14. **Olmo Team (2025).** *Olmo 3.* Allen Institute for AI. ([695, Olmo Team, 2025](29_references.md#source-695))
15. **Dixit et al. (2021).** *Silent Data Corruptions at Scale.* Facebook. ([696, Dixit et al., 2021](29_references.md#source-696))
16. **Hochschild et al. (2021).** *Cores that don't count.* HotOS '21, ACM. ([697, Hochschild et al., 2021](29_references.md#source-697))
17. **Jiang et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs.* ByteDance and Peking University. ([600, Jiang et al., 2024](29_references.md#source-600))
18. **Wang et al. (2023).** *Gemini: Fast Failure Recovery in Distributed Training with In-Memory Checkpoints.* SOSP '23. ([698, Wang et al., 2023](29_references.md#source-698))
19. **Gemini Team (2023).** *Gemini: A Family of Highly Capable Multimodal Models.* Google. ([372, Gemini Team, 2023](29_references.md#source-372))
20. **Kokolis et al. (2025).** *Revisiting Reliability in Large-Scale Machine Learning Research Clusters.* FAIR at Meta; IEEE HPCA 2025. ([699, Kokolis et al., 2025](29_references.md#source-699))
21. **Patterson et al. (2021).** *Carbon Emissions and Large Neural Network Training.* Google and UC Berkeley. ([53, Patterson et al., 2021](29_references.md#source-53))
22. **Patterson (2022).** *Good News About the Carbon Footprint of Machine Learning Training.* Google Research blog. ([700, Patterson, 2022](29_references.md#source-700))
23. **Wu et al. (2022).** *Sustainable AI: Environmental Implications, Challenges and Opportunities.* Facebook AI. ([701, Wu et al., 2022](29_references.md#source-701))
24. **You (2025).** *Most of OpenAI's 2024 compute went to experiments.* Epoch AI. ([702, You, 2025](29_references.md#source-702))
25. **Denain & Wu (2026).** *Final training runs account for a minority of R&D compute spending.* Epoch AI. ([703, Denain & Wu, 2026](29_references.md#source-703))
26. **Meta (2025).** *The Llama 4 herd.* Meta AI blog. ([704, Meta, 2025](29_references.md#source-704))
27. **PyTorch (2026).** *torch.distributed.checkpoint, PyTorch 2.15 documentation.* ([705, PyTorch, 2026](29_references.md#source-705))
28. **Jacobs et al. (2023).** *DeepSpeed Ulysses.* Microsoft. ([706, Jacobs et al., 2023](29_references.md#source-706))
29. **MLCommons (2026).** *MLPerf Training v6.1 results (press release, 16 November 2026).* ([35, MLCommons, 2026](29_references.md#source-35))
30. **MLCommons (2026).** *MLPerf Training v6.1: Bigger Clusters, Broader Hardware, and the Rise of Software-Driven Gains.* ([707, MLCommons, 2026](29_references.md#source-707))
31. **MLCommons (2026).** *MLPerf Training v6.0 results (press release, 16 June 2026).* ([180, MLCommons, 2026](29_references.md#source-180))
32. **MLCommons (2025).** *MLPerf Training v5.0 results (press release, 4 June 2025).* ([230, MLCommons, 2025](29_references.md#source-230))
33. **MLCommons (2026).** *MLPerf Training results dashboard (rounds v3.0 to v6.1).* ([708, MLCommons, 2026](29_references.md#source-708))
34. **MLCommons.** *MLPerf Training Benchmark.* ([33, MLCommons, 2026](29_references.md#source-33))
35. **MLCommons.** *MLPerf Training Rules.* ([30, MLCommons, 2026](29_references.md#source-30))
36. **Liu et al. (2025).** *MLCommons MLPerf Training Expands with Llama 3.1 405B.* ([709, Liu et al., 2025](29_references.md#source-709))
37. **Tschand et al. (2025).** *MLPerf Power.* HPCA 2025. ([28, Tschand et al., 2025](29_references.md#source-28))
38. **Meta.** *Llama 3.1 model card.* ([710, Meta, n.d.](29_references.md#source-710))
39. **Meta.** *Llama 4 model card.* ([711, Meta, n.d.](29_references.md#source-711))
40. **Luccioni et al. (2022).** *Estimating the Carbon Footprint of BLOOM, a 176B Parameter Language Model.* ([712, Luccioni et al., 2022](29_references.md#source-712))
41. **Groeneveld et al. (2024).** *OLMo: Accelerating the Science of Language Models.* ([713, Groeneveld et al., 2024](29_references.md#source-713))
42. **OpenAI (2025).** *gpt-oss-120b and gpt-oss-20b Model Card.* ([714, OpenAI, 2025](29_references.md#source-714))
43. **Mistral AI (2025).** *Our contribution to a global environmental standard for AI.* ([715, Mistral AI, 2025](29_references.md#source-715))
44. **European Union (2024).** *Regulation (EU) 2024/1689 (AI Act), Articles 51 and 53, Annex XI (consolidated version of 27 July 2026).* ([390, European Union, 2024](29_references.md#source-390))
45. **European Commission (2025).** *Model Documentation Form of the General-Purpose AI Code of Practice.* ([717, European Commission, 2025](29_references.md#source-717))
46. **European Commission (2025).** *Commission Guidelines on the scope of the obligations for providers of general-purpose AI models, C(2025) 7719 final.* ([726, European Commission, 2025](29_references.md#source-726))
47. **NVIDIA.** *Introduction to NVIDIA DGX H100/H200 Systems.* ([718, NVIDIA, n.d.](29_references.md#source-718))
48. **NVIDIA.** *NVIDIA DGX GB200 User Guide: Hardware.* ([149, NVIDIA Corporation, 2026](29_references.md#source-149))
49. **NVIDIA (2026).** *Maximizing AI Factory Performance per Watt with NVIDIA DSX MaxLPS.* ([741, NVIDIA, 2026](29_references.md#source-741))
50. **Epoch AI (2026).** *Largest AI data centers ranked by power capacity.* ([720, Epoch AI, 2026](29_references.md#source-720))
51. **Epoch AI (2026).** *Data on AI models.* ([721, Epoch AI, 2026](29_references.md#source-721))
52. **You & Owen (2025).** *How much power will frontier AI training demand in 2030?* Epoch AI. ([722, You & Owen, 2025](29_references.md#source-722))
53. **Lee et al. (2024).** *Building Meta's GenAI Infrastructure.* ([723, Lee et al., 2024](29_references.md#source-723))
54. **Amazon (2025).** *AWS activates Project Rainier.* ([238, Amazon, 2025](29_references.md#source-238))
55. **Guthrie (2025).** *Inside the world's most powerful AI datacenter.* Microsoft. ([724, Guthrie, 2025](29_references.md#source-724))
56. **European Union (2026).** *Regulation (EU) 2026/1744 (Digital Omnibus on AI).* ([391, European Union, 2026](29_references.md#source-391))
57. **European Union (2026).** *Regulation (EU) 2024/1689, consolidated version of 27 July 2026.* ([725, European Union, 2026](29_references.md#source-725))
58. **European Commission (2026).** *Signatories of the code of practice.* ([727, European Commission, 2026](29_references.md#source-727))
59. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 amending Regulation (EU) 2021/1173.* ([113, Council of the European Union, 2026](29_references.md#source-113))
60. **EuroHPC JU (2026).** *Call for tenders for AI Gigafactory Consortia.* ([728, EuroHPC JU, 2026](29_references.md#source-728))
61. **EuroHPC JU (2026).** *EuroHPC Joint Undertaking launches AI Gigafactories call.* ([729, EuroHPC JU, 2026](29_references.md#source-729))
62. **EuroHPC JU (2026).** *Our Supercomputers.* ([683, EuroHPC JU, 2026](29_references.md#source-683))
63. **EuroHPC JU (2025).** *JUPITER officially propels Europe into the exascale era.* ([730, EuroHPC JU, 2025](29_references.md#source-730))
64. **EuroHPC JU (2026).** *EuroHPC JU inaugurates Arrhenius.* ([731, EuroHPC JU, 2026](29_references.md#source-731))
65. **EuroHPC JU (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* ([205, EuroHPC JU, 2026](29_references.md#source-205))
66. **EuroHPC JU (2026).** *AI Factories.* ([732, EuroHPC JU, 2026](29_references.md#source-732))
67. **EuroHPC JU (2026).** *AI Factories Access Modes.* ([733, EuroHPC JU, 2026](29_references.md#source-733))
68. **EuroHPC JU (2026).** *Large Scale Access to AI factories.* ([734, EuroHPC JU, 2026](29_references.md#source-734))
69. **EuroHPC JU (2026).** *Fast Lane Access to AI factories.* ([735, EuroHPC JU, 2026](29_references.md#source-735))
70. **TOP500 (2026).** *TOP500 release, November 2026.* ([200, TOP500.org, 2026](29_references.md#source-200))
71. **TOP500 (2026).** *TOP500 List, November 2026.* ([199, TOP500.org, 2026](29_references.md#source-199))
72. **NSC (2026).** *Berzelius.* National Supercomputer Centre, Linköping University. ([736, NSC, 2026](29_references.md#source-736))
73. **Knut and Alice Wallenberg Foundation (2024).** *Supercomputer Berzelius to be upgraded to double capacity.* ([742, Knut and Alice Wallenberg Foundation, 2024](29_references.md#source-742))
74. **NVIDIA (2021).** *NVIDIA A100 Tensor Core GPU datasheet.* ([737, NVIDIA, 2021](29_references.md#source-737))
75. **NVIDIA (2022).** *NVIDIA H100 Tensor Core GPU datasheet (reseller copy).* ([738, NVIDIA, 2022](29_references.md#source-738))
76. **NVIDIA (2025).** *NVIDIA GH200 Grace Hopper Superchip datasheet.* ([519, NVIDIA Corporation, 2025](29_references.md#source-519))
77. **Biden (2023).** *Executive Order 14110.* Federal Register. ([739, Biden, 2023](29_references.md#source-739))
78. **Trump (2025).** *Initial Rescissions of Harmful Executive Orders and Actions.* The White House. ([740, Trump, 2025](29_references.md#source-740))
79. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3. ([3, Nordqvist, 2026](29_references.md#source-3))
80. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15. ([8, Nordqvist, 2026](29_references.md#source-8))
81. **Nordqvist, G. (2026).** *AI Solver.* The Transformed Architecture, Book 16. ([9, Nordqvist, 2026](29_references.md#source-9))
