# Training hardware: what building a model demands {#training-hardware}

Training is the workload class **W1 Train**, and it is the one that asks all five layers for everything at once: arithmetic from **L1 Silicon**, room for the model and its optimiser state in **L2 Memory**, traffic every step across **L3 Interconnect**, and, at the scale of the largest runs, a building and a supply of power (**L4 Facility**, **L5 Energy**) that decide how many chips can run together. This chapter asks what a run demands of each layer, how much of the hardware's peak a large run actually uses, what fails, what can be compared and at which evidence grade, and what the size of a run triggers in European law and in European access to machines. It applies the **token ledger** to a training run, where the unit is the trained token and the terms are trained tokens per second per accelerator, joules per trained token at a stated boundary and euro per trained token (the record itself is Chapter 15), and it grades every quantitative claim **E1** to **E5**. It tests three parts of the thesis: **T0**, whether the **binding constraint** moves from arithmetic to memory, fabric, building and power; **T1**, whether fit beats rank; and **T3**, whether buildings are slower than chips. It touches **T5** through the question of who supplies the clusters on which European models are trained.

*Research question: What does a training run demand of compute, memory and fabric, how much of that does a large run use and lose, what can be compared and at what grade, and what do the size and the energy of a run mean for a European organisation that has to decide whether to train, where and under which obligations?*

*Answer in brief: A run's demands can be computed before any hardware is chosen: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter. Large runs reach 38% to 57% of the chips' peak arithmetic, are interrupted every few hours at 16,000 GPUs, and cannot be compared across reports. The one audited comparison, MLPerf Training, times slices of training and almost never measures energy, so published training energy has no common boundary. The AI Act counts compute by method, and 10^25 FLOP lies within weeks of a large European machine but outside any single AI Factories allocation. The evidence partly supports T0 (arithmetic is not the sole limit, but the sources do not say where the rest goes), leaves T1 open and gives T3 thin support.*

![Diagram of a training run's demands: model size and token count set compute and memory, and each parallelism family places its traffic on the scale-up or the scale-out fabric](images/diagram_13_training_demands.png)

*Figure 13.1: From model size and token count to compute, memory and fabric demand, with the parallelism family that carries each kind of traffic.*

The chapter covers the pre-training and large-scale fine-tuning of language models on GPU and TPU clusters. It does not cover model architecture or data, the mathematics of collective operations (Chapter 11), inference (Chapter 14), the record of the token ledger (Chapter 15), power and cooling (Chapter 16) or the full set of AI Act duties (Chapter 22). All statuses are as of 4 December 2026.

## The argument in eight propositions

1. A run's compute, memory and traffic can be sized in advance from the parameter count and the token count, and the result fixes the class of cluster needed.
2. Large runs reach 38% to 57% of peak arithmetic, so peak arithmetic is not what limits them, but reported utilisation is not like-for-like and none of it is independently measured.
3. At 16,000 GPUs failure is a design input, and checkpoint bandwidth is a hardware requirement.
4. MLPerf Training is the only audited comparison, and it compares slices of training, mixes silicon with software year and almost never measures energy.
5. The energy of a training run is not published in comparable form; any figure is an estimate whose boundary must be stated.
6. "Training is a small share of lifetime compute" holds for the fleets and years it was measured on and does not carry over to a developer of new models.
7. The AI Act attaches its thresholds to cumulative training compute counted by a stated method, and 10^25 FLOP is a matter of weeks on the largest European machine and of years on a mid-range one.
8. European organisations can train mid-size models on public systems but reach 10^25 FLOP only by exception; the AI Gigafactories are a call for tenders, not capacity.

## What a run demands: compute, memory and traffic

**Proposition 1.** A run's compute, memory and traffic can be sized in advance, and the result fixes the class of cluster needed.

**Compute.** Kaplan et al. estimate the non-embedding training compute of a dense transformer as C ≈ 6N FLOP per training token: two for the forward pass and about four for the backward pass ([1301, Kaplan et al., 2020](29_references.md#source-1301)). Hoffmann et al. adopt 6ND for N parameters and D tokens ([1302, Hoffmann et al., 2022](29_references.md#source-1302)) and compared it with their exact count for models from 73 million to 6.8 billion parameters, finding a ratio between 0.99 and 1.10 ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The rule reproduces the developer's figure for Llama 3 405B: 6 × 405 × 10^9 × 15.6 × 10^12 = 3.79 × 10^25 FLOP against the 3.8 × 10^25 stated ([1312, Llama Team, 2024](29_references.md#source-1312)); that check is the book's arithmetic (E5). The rule has limits. It omits embeddings and context-dependent terms, which Kaplan et al. flag for very long contexts, and it was checked only on dense models. For a mixture of experts, compute follows the activated parameters ([1310, Fedus et al., 2022](29_references.md#source-1310)). Applying 6ND to the 37 billion activated parameters and 14.8 trillion tokens of DeepSeek-V3 gives 3.29 × 10^24 FLOP ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)), but no source I read states that as the rule for such models, so it remains a derivation (E5).

**Memory.** For mixed-precision training with Adam, the model states take 2Ψ bytes for 16-bit parameters, 2Ψ for gradients and KΨ for optimiser states with K = 12 (a 32-bit parameter copy, momentum and variance), 16Ψ bytes in total for Ψ parameters, before activations ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)). That is a recipe and not a law: DeepSeek-V3 keeps the two Adam moments in BF16 ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). Activations come on top, at sbh(34 + 5as/h) bytes per layer in the Megatron layout, and recomputing only the attention-score part saves 70% of activation memory for GPT-3 and 65% for MT-NLG at 2.7% and 1.6% extra FLOP, by NVIDIA's own analysis (E4) ([1304, Korthikanti et al., 2022](29_references.md#source-1304)).

**A worked sizing.** Take a dense model of 70 billion parameters trained on 1.4 trillion tokens, the shape of Chinchilla, where Hoffmann et al. found that parameters and tokens should grow in about equal proportion, which gives 20 tokens per parameter ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The utilisation of 0.4 is an assumption, near the 38% to 43% that Llama 3 reports ([1312, Llama Team, 2024](29_references.md#source-1312)); the H100 peak of 989 TFLOP/s dense BF16 is the value the Commission's guidelines use for that GPU ([1368, European Commission, 2025](29_references.md#source-1368)).

| Quantity | Arithmetic | Result | Grade |
|---|---|---|---|
| Training compute | 6 × 70 × 10^9 × 1.4 × 10^12 | 5.88 × 10^23 FLOP | E5 |
| Model state | 16 B × 70 × 10^9 | 1.12 TB, at least 14 accelerators of 80 GB before activations | E5 |
| Accelerator-hours | 5.88 × 10^23 / (989 × 10^12 × 0.4 × 3,600) | about 4.1 × 10^5 H100-hours | E5 |
| Wall clock, 1,024 GPUs | 4.1 × 10^5 / 1,024 / 24 | 16.8 days | E5 |
| Wall clock, 4,096 GPUs | 4.1 × 10^5 / 4,096 / 24 | 4.2 days | E5 |

The wall-clock rows assume linear scaling and no failures; the next two sections show what that costs. The compute matches the order of the figure Hoffmann et al. give for the Gopher run of the same budget, 5.76 × 10^23 FLOP in their count ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The script is in Appendix A.

**Traffic.** The memory and the compute are spread across chips by parallelism, and each family puts a different load on the fabric. Chapter 11 owns collectives and topologies; the table gives only what each family demands.

| Family | What is split | Traffic | Where it wants to run | Source |
|---|---|---|---|---|
| Data (with ZeRO) | The batch; replicas of the model | Gradient reduction of 2Ψ per step; 3Ψ (1.5 times) if parameters are also partitioned | Scale-out, as the volume grows with the model | ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)) |
| Tensor | Each layer | Two all-reduces per layer forward and two backward, 8bsh(t−1)/t per layer per device and micro-batch | Inside the scale-up domain; the rule is tensor degree up to the GPUs per server | ([1305, Narayanan et al., 2021](29_references.md#source-1305)) |
| Pipeline | Layers into stages | bsh between consecutive stages; idle fraction (p−1)/m | Across servers | ([1305, Narayanan et al., 2021](29_references.md#source-1305)), ([1307, Huang et al., 2019](29_references.md#source-1307)) |
| Expert | Experts over devices | All-to-all dispatch and combine; cost grows as the square root of the device count in GShard | The densest fabric available | ([1309, Lepikhin et al., 2020](29_references.md#source-1309)), ([1310, Fedus et al., 2022](29_references.md#source-1310)) |
| Sequence or context | The sequence dimension | Two all-to-alls around attention; constant volume if sequence length and devices grow together | Scale-up; the head count bounds the degree (the book's inference) | ([1330, Jacobs et al., 2023](29_references.md#source-1330)) |

Two numbers illustrate the load. In GShard, a sixteenfold increase in experts raised the time of the mixture-of-experts layer by about 3.75 times and the share of dispatch and combine from 16% to 36% ([1309, Lepikhin et al., 2020](29_references.md#source-1309)). In a pipeline with 16 stages the idle fraction is 23% with 64 micro-batches and 5.9% with 256, which are assumed values, because the sources give the formula and not the micro-batch counts ([1305, Narayanan et al., 2021](29_references.md#source-1305)). Real runs combine the families. Llama 3 405B used tensor 8, pipeline 16, context 1 and data 128 on 16,384 GPUs at 8,192 tokens of context, and tensor 8, context 16, pipeline 16 and data 8 at 131,072 tokens ([1312, Llama Team, 2024](29_references.md#source-1312)). DeepSeek-V3 used 16-way pipeline and 64-way expert parallelism over eight nodes with no tensor parallelism, and notes that NVLink at 160 GB/s is about 3.2 times the 50 GB/s of its InfiniBand ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). The pattern in these sources is that the families with the heaviest traffic are placed inside the scale-up domain and the lightest across the scale-out network, which is why the size of the scale-up domain shapes the layouts a cluster can run.

## Utilisation: what large runs reach and why reports do not compare

**Proposition 2.** Large runs reach 38% to 57% of peak arithmetic, so peak arithmetic is not what limits them, but the reports are not like-for-like and none is independently measured.

Model FLOPs utilisation (MFU, defined in Chapter 2) is the observed model FLOP/s over the theoretical peak, and hardware FLOPs utilisation (HFU) also counts the recomputation of activations ([1313, Chowdhery et al., 2022](29_references.md#source-1313)). The table lists what the sources report; every row is developer-reported (E4) unless marked.

| Run | Year | Hardware and scale | Reported | Limitation |
|---|---|---|---|---|
| PaLM 540B | 2022 | 6,144 TPU v4 | MFU 46.2%, HFU 57.8% ([1313, Chowdhery et al., 2022](29_references.md#source-1313)) | Comparison rows for other models are PaLM's own recomputations |
| Megatron-LM, 1T parameters | 2021 | 3,072 A100 | 502 PFLOP/s, 52% of peak per GPU ([1305, Narayanan et al., 2021](29_references.md#source-1305)) | NVIDIA authors, own system; a training-time estimate, not a completed run |
| Megatron-LM with sequence parallelism | 2022 | A100, 22B to 1T; 2,240 GPUs for 530B | MFU 41.5% to 56.3%; 54.2% at 2,240 GPUs ([1304, Korthikanti et al., 2022](29_references.md#source-1304)) | Vendor-run |
| OPT-175B | 2022 | 992 A100 | 147 TFLOP/s per GPU, 47% of 312 (E5) ([1314, Zhang et al., 2022](29_references.md#source-1314)) | The paper states no MFU |
| BLOOM 176B | 2022 | 384 A100 | 156 TFLOP/s, about half of peak ([1315, BigScience Workshop, 2022](29_references.md#source-1315)) | The fastest configuration, not the run average |
| MegaScale, 175B | 2024 | 12,288 Ampere GPUs | MFU 55.2%, falling from 59.1% as GPUs grow at fixed batch ([1319, Jiang et al., 2024](29_references.md#source-1319)) | Developer-run; production MFU not reported |
| Llama 3 405B | 2024 | 8,192 and 16,384 H100 | MFU 43%, 41%, and 38% at 131,072 tokens ([1312, Llama Team, 2024](29_references.md#source-1312)) | Peak used as denominator not stated in the passages read |
| Olmo 3 | 2025 | H100 | About 43% (7B) and 41% (32B) ([1316, Olmo Team, 2025](29_references.md#source-1316)) | Peak denominator not quoted |
| DeepSeek-V3 | 2024 | 2,048 H800, FP8 | No MFU reported; derived average 343 TFLOP/s per GPU (E5) ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) | Not an MFU: FP8 and BF16 are mixed and the H800 peak was not read |
| Llama 4 Behemoth | 2025 | 32K GPUs, FP8 | 390 TFLOP/s per GPU ([1328, Meta, 2025](29_references.md#source-1328)) | No GPU model, peak or MFU; "still training" in April 2025, later status not verified |

The figures that state an MFU lie between 38% and 57%, the highest in vendor-run or developer-run reports on A100 (56.3%, 55.2%) and the lowest in the large open reports on H100 (38% to 43%). I found no independent (E1) measurement of an LLM training run's MFU.

Five things keep the numbers apart. The FLOP formula differs: PaLM's 46.2% counts attention FLOPs and becomes 45.7% without them ([1313, Chowdhery et al., 2022](29_references.md#source-1313)), and several reports do not state their formula. The denominator differs: the H100 datasheet shows 2,000 TFLOP/s "with sparsity" and says the figure is half without it ([1388, NVIDIA, 2022](29_references.md#source-1388)), so a utilisation computed against the sparse figure is half of one computed against the dense figure. The precision differs: the GH200 datasheet gives 1,979 TFLOP/s dense for FP8 against 990 for BF16 ([1389, NVIDIA, 2025](29_references.md#source-1389)), so the same FLOP/s gives half the MFU against an FP8 peak, and DeepSeek-V3 and Llama 4 train in FP8. The scope differs: a best configuration, a benchmark or a whole run. The scale differs: MegaScale's MFU fell from 59.1% to 55.2% as GPUs were added at a fixed batch, and Llama 3's fell from 43% to 41% when the batch per data-parallel group had to shrink to hold 16 million tokens per batch ([1312, Llama Team, 2024](29_references.md#source-1312)). An MFU therefore says how well one configuration used its chips and does not rank the chips.

A cross-check on Llama 3 shows what the reports leave out. Dividing 3.8 × 10^25 FLOP by the 30.84 million H100 GPU-hours on the model card ([1342, Meta, n.d.](29_references.md#source-1342)) gives an average of 342 TFLOP/s per GPU over the run, below the 380 to 430 TFLOP/s of the paper's table. The sources do not explain the difference; lost time to interruptions is one reading and is the book's inference. For T0, the finding is limited: a run that uses 40% of peak is not limited by arithmetic alone, but no source decomposes the remaining 60% into memory traffic, communication, pipeline idle time, imbalance and restarts.

## Failures and checkpoints at scale

**Proposition 3.** At 16,000 GPUs failure is a design input, and checkpoint bandwidth is a hardware requirement.

In a 54-day snapshot of Llama 3 405B pre-training on 16K H100, Meta recorded 466 job interruptions: 47 planned and 419 unexpected. About 78% of the unexpected ones were attributed to confirmed or suspected hardware, manual intervention was needed three times, and effective training time stayed above 90% (E4) ([1312, Llama Team, 2024](29_references.md#source-1312)). Over 54 days that is 7.8 unexpected interruptions a day, one every 3.1 hours, or one per roughly 50,000 GPU-hours (E5, assuming all 16,384 GPUs ran throughout).

The paper's root-cause table needs a correction before use. Its counts for the 419 unexpected interruptions are: faulty GPU 148, GPU HBM3 memory 72, software bug 54, network switch or cable 35, unplanned host maintenance 32, GPU SRAM memory 19, GPU system processor 17, NIC 7, NCCL watchdog timeouts 7, silent data corruption 6, GPU thermal interface and sensor 6, and the remaining categories two or three each. The printed percentage for faulty GPU is 30.1%, but 148 of 419 is 35.3%, and the stated GPU share of 58.7% follows the printed percentages. From the counts, the six GPU-named categories total 268, or 64.0% of 419. I use the counts and have not checked whether a later version corrects the table. Other operators report in other units: OPT-175B on 992 A100 needed at least 35 manual restarts and the cycling of over 100 hosts in about two months ([1314, Zhang et al., 2022](29_references.md#source-1314)); BLOOM on 384 A100 saw one to two GPU failures a week, absorbed by four spare nodes ([1315, BigScience Workshop, 2022](29_references.md#source-1315)); MegaScale restarted more than 100 times on more than 10,000 GPUs, with over 90% of faults repaired automatically ([1319, Jiang et al., 2024](29_references.md#source-1319)). Meta's cluster study puts the node failure rate at 6.50 per 1,000 node-days on a 16K-GPU A100 cluster and projects a mean time to failure of 1.8 hours for a 16,384-GPU job and 0.23 hours for a 131,072-GPU job (E2, an extrapolation from a failure model) ([1322, Kokolis et al., 2025](29_references.md#source-1322)). The first figure implies 13.3 node failures a day on 2,048 nodes, 1.7 times the Llama 3 interruption rate; the counting unit (node against job), the generation (A100 against H100) and the period differ, so the two are not merged.

Silent data corruption, a wrong result without an error, is a small share in the Llama 3 table (6 of 419, 1.4%) but a known risk. Meta found hundreds of defective CPUs across hundreds of thousands of machines, reproducible and not transient ([1317, Dixit et al., 2021](29_references.md#source-1317)); Google reports a few such cores per several thousand machines ([1318, Hochschild et al., 2021](29_references.md#source-1318)); the Gemini report expected corruption at its scale every week or two and countered it with deterministic replay and scanners on idle machines ([1321, Gemini Team, 2023](29_references.md#source-1321)). These are studies of CPUs and one expectation, not measurements of accelerators in training jobs.

**Checkpoint arithmetic.** If a checkpoint of a 405-billion-parameter dense model holds the 32-bit parameter copy and the two Adam moments (12 bytes per parameter), it is 4.86 TB; with a 2-byte working copy 5.67 TB; with the full 16 bytes 6.48 TB. Spread evenly over 16,384 GPUs that is 297, 346 and 396 MB each, inside the 1 MB to 4 GB per GPU that Llama 3 reports ([1312, Llama Team, 2024](29_references.md#source-1312)). The storage behind that run was a 240 PB file system over 7,500 SSD servers with 2 TB/s sustained and 7 TB/s peak, and checkpoint writes were bursty ([1312, Llama Team, 2024](29_references.md#source-1312)). At 2 TB/s, which no single job gets on a shared system, 4.86 TB takes 2.4 s; at 100 GB/s, 49 s; at 10 GB/s, 486 s (E5).

How much of that time matters follows from the first-order interval rule that Kokolis et al. name as Young and Daly's: with write cost δ and mean time to failure M, the best interval is τ = √(2δM) and the lost fraction is about δ/τ + τ/(2M), plus restart time over M ([1322, Kokolis et al., 2025](29_references.md#source-1322)). The formula is the standard approximation; I did not read it in the primary papers, and it assumes exponential failures.

| Case (5-minute restart assumed) | Interval | Lost to writes and rework | Restart | Effective time |
|---|---|---|---|---|
| M = 1.8 h, write 300 s | 33 min | 30.4% | 4.6% | 0.65 |
| M = 2.5 h, write 10 s | 7 min | 4.7% | 3.3% | 0.92 |
| M = 3.1 h (Llama 3 observed), write 300 s | 43 min | 23.2% | 2.7% | 0.74 |
| M = 3.1 h, write 60 s | 19 min | 10.4% | 2.7% | 0.87 |
| M = 3.1 h, write 10 s | 8 min | 4.2% | 2.7% | 0.93 |

The second row agrees with Kokolis et al., who find that an effective training time ratio of 0.9 at about 12,000 GPUs needs a checkpoint write overhead of about 10 seconds ([1322, Kokolis et al., 2025](29_references.md#source-1322)). The Llama 3 rows are derived (E5): at the observed interruption rate, the reported effective time above 90% corresponds to a blocking checkpoint cost of about 30 seconds or less, with Meta's metric possibly defined differently from this model's. A synchronous write of a multi-terabyte state to a shared file system does not meet that. The operators' answer was to write first to memory. MegaScale writes each worker's state to host memory, resumes training and moves the state to storage in the background ([1319, Jiang et al., 2024](29_references.md#source-1319)). Google's Gemini training replaced periodic writes to persistent storage with redundant in-memory copies and raised the goodput of its largest job from 85% to 97% ([1321, Gemini Team, 2023](29_references.md#source-1321)). A separate research system also called Gemini, which checkpoints to peer CPU memory, recovered from failures more than 13 times faster than existing solutions in an evaluation on Amazon instances, not on a production run ([1320, Wang et al., 2023](29_references.md#source-1320)). PyTorch's distributed checkpointing offers an asynchronous save that returns when state is staged ([1329, PyTorch, 2026](29_references.md#source-1329)). For the buyer this puts host-memory capacity, host-to-device bandwidth, spare nodes and the burst capacity of the storage fabric into the specification of a cluster that is meant to run one job for weeks. Llama 3 also reports instant power swings of tens of megawatts when all GPUs wait for a checkpoint or restart together, and a 1% to 2% daily throughput variation with temperature; both are developer statements without data (E4) and are taken up in Chapter 16 ([1312, Llama Team, 2024](29_references.md#source-1312)).

## MLPerf Training: the audited comparison and its limits

**Proposition 4.** MLPerf Training is the only audited comparison, and it compares slices of training, mixes silicon with software year and almost never measures energy.

MLPerf Training measures the wall-clock time to reach a stated quality target; the Closed division requires the reference model and the Available category admits only components that can be bought or rented ([1336, MLCommons, n.d.](29_references.md#source-1336)). Results are E1 because the rules are public and the entries are audited. The v5.0 round of 4 June 2025 introduced Llama 3.1 405B pre-training ([1334, MLCommons, 2025](29_references.md#source-1334)); v6.0 of 16 June 2026 had 24 submitters, 95 systems and 13 accelerator types ([1333, MLCommons, 2026](29_references.md#source-1333)); v6.1 of 16 November 2026 had 153 systems and 250 results, the largest Closed systems at 10,240 GPUs and 8,192 TPU7x chips, and retired the 405B benchmark because large dense models "are no longer representative of large-scale pretraining" ([1331, MLCommons, 2026](29_references.md#source-1331)), ([1332, MLCommons, 2026](29_references.md#source-1332)). The last dense-model results are therefore those of v6.0, and the participant counts differ by one between MLCommons' own texts (24 and 25 submitters).

The limits are specific.

- **A slice, not a run.** The 405B benchmark resumes from the fully trained Hugging Face checkpoint, with the tokenizer replaced, and stops when validation log perplexity reaches 5.6; each submitter runs it three times and the median counts ([1338, Liu et al., 2025](29_references.md#source-1338)). The 8B benchmark starts from random weights ([1339, Hodak et al., 2025](29_references.md#source-1339)).
- **Who runs it.** Entries are mostly by vendors and cloud partners on their own systems, at sizes they choose, so the largest system measures what submitters chose to benchmark ([1332, MLCommons, 2026](29_references.md#source-1332)). No AMD or Google result exists for Llama 3.1 405B in v5.0, v5.1 or v6.0 ([1335, MLCommons, 2026](29_references.md#source-1335)).
- **Precision.** The rules pre-approve many formats and require the lowest precision used to be logged from v6.1 ([1337, MLCommons, n.d.](29_references.md#source-1337)). The v5.0 H100 and GB200 rows carry no precision field, and I do not claim one for them. A v6.0 GB300 row records nvfp4.
- **Software year.** On the same 512-GPU GB200 configuration, the time fell from 121.76 minutes in v5.0 to 84.94 minutes in v5.1, 30.2% less, with newer NeMo software and no hardware change ([1335, MLCommons, 2026](29_references.md#source-1335)). Two v5.0 submitters on the same hardware differ by 0.5% (121.76 and 121.09 minutes), a gauge of run-to-run and software variance.
- **Energy.** MLPerf Power is optional. Since v5.0 there are five energy-measured Closed rows in training, none for Llama 3.1 405B or DeepSeek-V3, and in v6.1 one submitter supplied the round's only energy measurement ([1332, MLCommons, 2026](29_references.md#source-1332)). Its boundary is the system under test, and PUE is excluded by design ([1340, Tschand et al., 2025](29_references.md#source-1340)).

The rows of Llama 3.1 405B at 512 accelerators show both what the benchmark offers and what it hides.

| Accelerator | Round | Submitter | Minutes to target | Note |
|---|---|---|---|---|
| H100 SXM5 80 GB | v5.0 | NVIDIA | 269.12 | NeMo 25.01; 64 nodes of 8 |
| H200 SXM 141 GB | v5.1 | Nebius | 237.61 | NeMo 25.01; cloud |
| GB200 | v5.0 | NVIDIA | 121.76 | NeMo 25.04; 128 nodes of 4 |
| GB200 | v5.0 | CoreWeave, IBM, NVIDIA | 121.09 | Cloud |
| GB200 | v5.1 | NVIDIA | 84.94 | NeMo 25.09 |
| GB300 | v5.1 | NVIDIA | 64.61 | |
| GB300 | v6.0 | NVIDIA | 58.34 | nvfp4 recorded |

Source for all rows: ([1335, MLCommons, 2026](29_references.md#source-1335)); grade E1. The closest like-with-like pair is H100 and GB200 in the same round, v5.0: 269.12 against 121.76 minutes, a ratio of 2.21. Across rounds the ratios grow and stop meaning one thing: H200 over GB200 is 2.80 and H200 over GB300 is 3.68 in v5.1, and H100 in v5.0 over GB300 in v6.0 is 4.61, which mixes silicon, two years of software, a different precision and a different submitter. The closest to a customer-run measurement is a university's 448 B200 at 147.16 minutes in v5.1, run on half of its cluster while the other half served researchers ([1335, MLCommons, 2026](29_references.md#source-1335)). On the architecture question, the only same-benchmark, same-size entries from different families that I found are DeepSeek-V3 in v6.1: 8,192 GB300 at 1.53 minutes and 8,192 TPU7x at 1.70 minutes, 11% apart, both vendor-run, with Google on one interconnect slice and no energy or cost attached ([1335, MLCommons, 2026](29_references.md#source-1335)). At eight accelerators on the 8B benchmark in v6.0, vendor-tuned, AMD MI355X took 86.84 to 92.83 minutes against 82.21 to 85.37 for B200, 5.6% to 8.7% longer, and 63.52 to 66.04 for GB300 ([1335, MLCommons, 2026](29_references.md#source-1335)).

## Training energy: a worked example and what is published

**Proposition 5.** The energy of a training run is not published in comparable form; any figure is an estimate whose boundary must be stated.

### Worked example: the energy and time of a stated run on two generations

The run is the Llama 3.1 405B slice of MLPerf Training on 512 accelerators, H100 against GB200, both in v5.0. The times are E1. No audited energy exists for this benchmark, so the energy is built from vendor maxima and nominal figures (E3), and it is an estimate (E5) that bounds the draw from above at each boundary; it is not a measurement and the slice is not a full training run. The power inputs are 700 W for the H100 SXM ([1355, NVIDIA, n.d.](29_references.md#source-1355)); 10.2 kW maximum for a DGX H100 node of eight GPUs, which is 1.275 kW per GPU and excludes switches and cooling ([1356, NVIDIA, n.d.](29_references.md#source-1356)); and about 120 kW for a GB200 NVL72 rack of 72 GPUs, which is 1.667 kW per GPU and includes the NVLink switch trays and Grace CPUs but not the liquid-cooling plant or the scale-out network ([1359, NVIDIA, n.d.](29_references.md#source-1359)). As a measured anchor, the one audited 512-GPU H100 energy result in the data, a GPT-3 run in v4.0, drew about 973 W per GPU at the system boundary ([1335, MLCommons, 2026](29_references.md#source-1335)).

```python
"""Energy bracket for the MLPerf Training Llama 3.1 405B slice on 512 accelerators.
Time: E1 (MLPerf Training, Closed, Available; source 1335). Power: E3 (vendor
maximum or nominal; 1355, 1356, 1359) or E1 for the measured anchor (1335).
Result: E5, an estimate. It is not a measurement and it is not a full training run."""

N = 512  # accelerators in each submission
MINUTES = {"H100 v5.0": 269.12, "GB200 v5.0": 121.76, "GB200 v5.1": 84.94}

# (run, label, kW per accelerator, boundary)
CASES = [
    ("H100 v5.0", "GPU TDP", 0.700, "accelerator only"),
    ("H100 v5.0", "DGX H100 maximum", 10.2 / 8, "node: GPUs, CPUs, fans, NICs; no switches"),
    ("H100 v5.0", "measured, other run", 0.973, "system under test (v4.0 GPT-3, 512 H100)"),
    ("GB200 v5.0", "NVL72 rack nominal", 120 / 72, "rack: GPUs, Grace CPUs, NVLink trays"),
    ("GB200 v5.0", "8 whole racks", 8 * 120 / N, "ASSUMPTION: 8 racks fully powered"),
    ("GB200 v5.1", "NVL72 rack nominal", 120 / 72, "same hardware, newer software"),
]

def kwh(run, kw_per_acc):
    return N * kw_per_acc * MINUTES[run] / 60

rows = {(r, l): kwh(r, kw) for r, l, kw, _ in CASES}
for run, label, kw, boundary in CASES:
    print(f"{run:11s} {label:22s} {N*kw:7.1f} kW {rows[(run, label)]:7.0f} kWh  [{boundary}]")

h100, gb = MINUTES["H100 v5.0"], MINUTES["GB200 v5.0"]
print(f"time ratio H100/GB200 (same round): {h100/gb:.2f}")
for a, b in [("DGX H100 maximum", "NVL72 rack nominal"), ("GPU TDP", "NVL72 rack nominal"),
             ("measured, other run", "NVL72 rack nominal")]:
    print(f"energy ratio {a} / {b}: {rows[('H100 v5.0', a)] / rows[('GB200 v5.0', b)]:.2f}")
print(f"accelerator-hours: H100 {N*h100/60:.0f}, GB200 v5.0 {N*gb/60:.0f}")
```

| Run and time | Basis and boundary | Power | Energy |
|---|---|---|---|
| H100, v5.0, 269.12 min | GPU TDP, accelerator only | 358.4 kW | 1,608 kWh |
| H100, v5.0 | DGX H100 maximum, node | 652.8 kW | 2,928 kWh |
| H100, v5.0 | Measured 973 W per GPU from another run, system under test | 498.2 kW | 2,234 kWh |
| GB200, v5.0, 121.76 min | NVL72 nominal per GPU, rack | 853.3 kW | 1,732 kWh |
| GB200, v5.0 | Eight whole racks at 120 kW (assumption) | 960 kW | 1,948 kWh |
| GB200, v5.1, 84.94 min | NVL72 nominal per GPU, rack | 853.3 kW | 1,208 kWh |

The time is 2.2 times shorter on the newer part. The energy is not, and the ratio depends on the boundary. Node maximum over rack nominal gives 1.69; the measured H100 anchor over rack nominal gives 1.29; accelerator-only H100 over the GB200 rack gives 0.93, which is not a like-with-like comparison at all, because the GB200 figure includes CPUs and 72-GPU switch fabric and the TDP does not. The reason the energy ratio is smaller than the time ratio is that a GB200 draws more power per accelerator at the rack boundary (1.667 kW) than a DGX H100 does at the node boundary (1.275 kW), a factor of 1.31, and 2.21 divided by 1.31 is 1.69. A note on the rack count: the submission is recorded as 128 nodes of four GPUs, described as eight NVL72 racks, but eight racks hold 576 GPU positions and the run used 512, so the per-GPU row is the attributed figure and the eight-rack row is its upper bound.

What this does not compare: the boundaries differ (a rack with its switch fabric against a node without one); no PUE or cooling is included for either; the software stack differs between submissions in the same round (NeMo 25.01 against 25.04); the precision is unrecorded; both entries are by the vendor; the slice resumes from a checkpoint and stops at a perplexity target, so it is not the time or energy to train a model; and a ratio at 512 accelerators is not evidence about other scales. As a sense of scale, the H100 slice used 2,296 GPU-hours, 0.0074% of the 30.84 million GPU-hours that Meta reports for the whole 405B run on the same GPU type ([1342, Meta, n.d.](29_references.md#source-1342)), which is the equivalent of about eight minutes of the full 16,384-GPU cluster, counted in GPU-hours and not in tokens. Appendix A holds the longer script, with the v5.1 and v6.0 rows.

### Training energy as published

No published figure covers Llama 3.1 405B in energy. Meta's model card gives 39.3 million H100-80GB GPU-hours for the three sizes (30.84 million for the 405B model) and 11,390 t CO2eq location-based (8,930 t for the 405B), and describes its energy basis as the peak power capacity per GPU, adjusted for power usage efficiency; no PUE, no grid factor and no MWh appear (E4) ([1342, Meta, n.d.](29_references.md#source-1342)). The book's arithmetic on the card gives 21.6 GWh at 700 W per GPU before facility overhead, 30.0 GWh at the measured 973 W anchor and 39.3 GWh at the node maximum of 1.275 kW (E5). Dividing by the 15.6 trillion tokens ([1312, Llama Team, 2024](29_references.md#source-1312)), and assuming all the card's GPU-hours belong to those tokens, gives the training form of the token ledger: 141 trained tokens per second per GPU, and 5.0 to 9.1 joules per trained token across those three boundaries, before facility overhead. As a cross-check, scaling the 1,287 MWh that Patterson et al. estimate for GPT-3 ([1323, Patterson et al., 2021](29_references.md#source-1323)) by the FLOP ratio (121) and by the ratio of FLOP/s per watt, a V100 at 24.6 TFLOP/s and 330 W against an H100 at 400 TFLOP/s and 700 W (7.7), gives about 20 GWh, the same order as the TDP figure (E5).

| Report | What is published | Boundary | Grade |
|---|---|---|---|
| Llama 3.1 card ([1342, Meta, n.d.](29_references.md#source-1342)) | 30.84M GPU-hours (405B); emissions; no MWh | Peak GPU capacity adjusted for PUE | E4 |
| Llama 4 card ([1343, Meta, n.d.](29_references.md#source-1343)) | 7.38M GPU-hours (Scout 5.0M, Maverick 2.38M); 1,999 t CO2eq | Same wording | E4 |
| BLOOM ([1344, Luccioni et al., 2022](29_references.md#source-1344)) | 433,196 kWh = 1,082,990 GPU-hours × 400 W; idle adds 256,646 kWh | GPU TDP only; no PUE; CPUs excluded | E5 |
| OLMo 7B ([1346, Groeneveld et al., 2024](29_references.md#source-1346)) | 239 MWh | Node power measured every 25 ms, times nodes, times PUE 1.1; a lower bound | E4 |
| GPT-3 ([1323, Patterson et al., 2021](29_references.md#source-1323)) | 1,287 MWh | 330 W per V100 (OpenAI-measured) × PUE 1.10 (OpenAI-told), 10,000 V100 for 14.8 days; outside estimate | E5 |
| DeepSeek-V3 ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) | 2.788M H800 GPU-hours; USD 5.576M at an assumed USD 2 per GPU-hour | No energy; excludes research and ablations | E4 |
| gpt-oss-120b ([1348, OpenAI, 2025](29_references.md#source-1348)) | 2.1M H100-hours | No energy or FLOP | E4 |
| Mistral Large 2 ([1349, Mistral AI, 2025](29_references.md#source-1349)) | 20.4 kt CO2e over 18 months of use, with embodied impacts | Life cycle; not training energy | E4 |

The units differ (GPU-hours, MWh, tonnes of CO2e, dollars) and so do the boundaries: peak capacity with a PUE factor, TDP alone, measured node power with an assumed PUE, accelerator power with a stated PUE. The MWh figures are therefore not comparable, and BLOOM's own idle adjustment is a different construct from a PUE factor.

The AI Act does not yet fix the boundary. Annex XI, Section 1, point 2 requires providers of general-purpose AI models to document "(d) the computational resources used to train the model (e.g. number of floating point operations), training time, and other relevant details" and "(e) known or estimated energy consumption of the model", and allows the energy to be estimated from the computational resources where it is unknown ([1350, European Union, 2024](29_references.md#source-1350)). Article 53(1)(a) makes this documentation available to the AI Office and national competent authorities upon request, and Article 53(1)(d) makes public only the summary of training content ([1350, European Union, 2024](29_references.md#source-1350)). The Model Documentation Form of the Code of Practice turns the fields into entries: training time as a range for national authorities and as wall-clock and hardware days for the AI Office; computation to the order of magnitude for authorities and to two significant figures for the AI Office; and energy in MWh to two significant figures with a methodology, with "N/A" allowed where a compute or hardware provider has not supplied the information ([1353, European Commission, 2025](29_references.md#source-1353)). The form's methodology field is written for the absence of a delegated act under Article 53(5), and the Transparency chapter makes the information available only on request, under the confidentiality of Article 78 ([1352, Oliver & Bommasani, 2025](29_references.md#source-1352)). The Code is a voluntary tool and adherence is not conclusive evidence of compliance ([1352, Oliver & Bommasani, 2025](29_references.md#source-1352)). I found no such delegated act. Until one or a standard sets the boundary, training-energy figures from different developers should be read as a list of methods and not as a ranking.

## The counter-position: training is a small share of lifetime compute

**Proposition 6.** The claim holds for the fleets and years it was measured on and does not carry over to a developer of new models.

At its best, the counter-position runs as follows. Google reported that machine learning, training and inference together, was 10% to 15% of its total energy in each of the three years before February 2022, split three fifths inference and two fifths training ([1324, Patterson, 2022](29_references.md#source-1324)). Meta's AI infrastructure power capacity divided roughly 10:20:70 across experimentation, training and inference, and for one recommendation model the end-to-end footprint split 31:29:40 across data, experimentation and training, and inference ([1325, Wu et al., 2022](29_references.md#source-1325)). Patterson et al. cite NVIDIA's 2019 estimate that 80% to 90% of the machine learning workload is inference and Amazon's claim that 90% of cloud demand is inference, both second-hand (E5) ([1323, Patterson et al., 2021](29_references.md#source-1323)). The Chinchilla authors argue that the energy cost of a large model "is amortized through its usage for inference and fine-tuning", which is the reason to train smaller models on more tokens ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). If training is a minor line of a fleet's energy, the buyer's attention belongs to inference hardware, Chapter 14.

The evidence has three limits. First, the fleet figures predate the large language model serving boom and concern recommendation, search and translation; the Google blog does not state a boundary, and Meta's figure is capacity, not energy consumed. Second, the Google and Meta splits count training and inference, while the question for a developer of new models includes the research around training. Epoch estimates that OpenAI's 2024 cloud compute cost about USD 5 billion for research and development against about USD 2 billion for inference (the page's own wording; its press sources give USD 1.8 billion), a ratio of about 2.5 to 1 in the opposite direction, with the final GPT-4.5 run at about USD 386 million (90% interval USD 170 million to USD 890 million) ([1326, You, 2025](29_references.md#source-1326)). These are derived from press reports of investor documents that Epoch itself says "should not be considered completely reliable", measure rental cost and not energy, and leave out Microsoft's own inference (E5). Third, the word "training" is unstable. Epoch finds that final training runs were 9.6% of research and development compute spending at OpenAI in 2024, 22.6% at MiniMax and 12.3% at Z.ai, so the run the public sees is a minority of training-related compute ([1327, Denain & Wu, 2026](29_references.md#source-1327)); that note says nothing about the training-to-inference ratio.

Read together, the sources show that "the share of training in lifetime compute" is not one number. It depends on the definition (the final run, or all research and experimental runs), on the unit (energy, FLOP or money) and on the year. I concede that for a deployed model with a long life and broad use inference is likely to dominate, though I found no measurement for a recent frontier model. The data do not show that a buyer's own training estate is small, only that the global ratio does not decide it.

## Thresholds: what the AI Act counts and what 10^25 FLOP takes

**Proposition 7.** The AI Act attaches its thresholds to cumulative training compute counted by a stated method, and 10^25 FLOP is a matter of weeks on the largest European machine and years on a mid-range one.

This section is organisational and architectural, not legal advice; Chapter 22 owns the duties. The text is that of Regulation (EU) 2024/1689 (the AI Act) in the consolidated version of 27 July 2026, read through the Publications Office's Cellar service, where the exponent is flattened in plain text ([1367, European Parliament and Council, 2026](29_references.md#source-1367)). Article 51(2) presumes a general-purpose AI model to have high impact capabilities when the cumulative computation used for its training, measured in floating point operations, is greater than 10^25. Article 51(3) empowers the Commission to amend that threshold by delegated act "in light of evolving technological developments, such as algorithmic improvements or increased hardware efficiency". Under Article 52(1) the provider notifies the Commission without delay and within two weeks after the requirement is met or it becomes known that it will be met, so the duty can arise before training ends; the Commission's guidelines say compute is planned and allocated in advance ([1368, European Commission, 2025](29_references.md#source-1368)). A provider may argue under Article 52(2) that the model presents no systemic risk despite meeting the threshold, and Annex XIII lets compute be indicated by estimated training cost, time or energy as well as FLOP when the Commission designates a model ([1367, European Parliament and Council, 2026](29_references.md#source-1367)).

The Commission's guidelines C(2025) 7719 of 19 November 2025 supply the counting rules. They set an indicative criterion for a general-purpose AI model at training compute above 10^23 FLOP together with the ability to generate language, text-to-image or text-to-video, roughly the compute to train a one-billion-parameter model on a large amount of data; it is indicative and not a legal threshold ([1368, European Commission, 2025](29_references.md#source-1368)). Cumulative training compute covers pre-training, synthetic data generation and fine-tuning, and counts every sample generated, discarded ones included, and compute for weight merging or initialisation from existing weights. Evaluation, red teaming, exploratory research that works only through human lessons, parent models in distillation, auxiliary models such as reward models, and the recomputation of activations need not be counted ([1368, European Commission, 2025](29_references.md#source-1368)). Recomputation excluded means that activation checkpointing, which raises the hardware's work (HFU), does not raise the counted FLOP. Any estimation method is accepted within an overall error margin of 30%. The two named are hardware-based, C = N × L × H × U (units, seconds, peak FLOP/s, utilisation), and architecture-based, C ≈ 6PD for dense models. All operations count equally regardless of floating-point precision ([1368, European Commission, 2025](29_references.md#source-1368)). The guidelines' own examples reproduce: 370,000 H100-hours at 989 TFLOP/s and 50% utilisation give 6.6 × 10^23 FLOP; 3.8 billion parameters and 3.3 trillion tokens give 7.5 × 10^22 FLOP; and 200,000 A100-hours at 300 TFLOP/s and 50% give 1.08 × 10^23, which the guidelines round to about 10^23 (my recomputation). A downstream modifier becomes a provider of a general-purpose AI model only if the modification changes generality, capabilities or systemic risk, for which the indicative criterion is training compute for the modification above one third of the original's, and, if the original's is unknown, one third of 10^25 (3.3 × 10^24 FLOP) for a model with systemic risk or one third of 10^23 (3.3 × 10^22) otherwise ([1368, European Commission, 2025](29_references.md#source-1368)).

On status. Regulation (EU) 2026/1744 (the Digital Omnibus on AI) was published on 24 July 2026 and entered into force three days later ([1366, European Parliament and Council, 2026](29_references.md#source-1366)). My reading of its Article 1 is that it amends neither Articles 51 to 55 and 101 nor Annexes XI to XIII, and that Article 111(3) stands: providers of general-purpose AI models placed on the market before 2 August 2025 must comply by 2 August 2027 (*expected*, a decided instrument) ([1367, European Parliament and Council, 2026](29_references.md#source-1367)). I found no delegated act amending the 10^25 figure, although I could not query the Commission's register of delegated acts; the guidelines of November 2025 call the threshold "currently" 10^25 ([1368, European Commission, 2025](29_references.md#source-1368)). Article 52(6) obliges the Commission to publish a list of models with systemic risk, and I found none; the Commission does list the signatories of the Code of Practice, which is a different list and does not say which models exceed the threshold ([1371, European Commission, 2026](29_references.md#source-1371)). A revision of the threshold is possible, since Article 51(3) names hardware efficiency as a reason; no draft or date has been found, so any date for one is *speculation*. For comparison, the United States' Executive Order 14110 set interim reporting conditions at 10^26 integer or floating-point operations, and is listed among the orders rescinded on 20 January 2025; I do not state a current US threshold ([1390, Biden, 2023](29_references.md#source-1390)), ([1391, Trump, 2025](29_references.md#source-1391)).

Hardware efficiency is what Article 51(3) anticipates, and it can be seen. The table shows what 10^25 FLOP takes on stated chips: chip-hours are 10^25 / (peak × MFU) (E5), at the datasheet's dense BF16 peak and not the sparse figure, and the machines are used whole by one job without failures, which no allocation permits.

| Chip and dense BF16 peak | Chip-hours at MFU 0.3, 0.4, 0.5 | Days at MFU 0.4 on a stated machine |
|---|---|---|
| A100, 312 TFLOP/s ([1387, NVIDIA, 2021](29_references.md#source-1387)) | 29.7M, 22.3M, 17.8M | Leonardo, 13,824 A100: 67 days. Berzelius Ampere, 752 A100: 1,233 days (3.4 years) |
| H100, 989 TFLOP/s ([1368, European Commission, 2025](29_references.md#source-1368)) | 9.4M, 7.0M, 5.6M | 16,384 H100, the Llama 3 scale: 17.9 days. 512 H100, the MLPerf size: 571 days (1.6 years) |
| GH200, 990 TFLOP/s ([1389, NVIDIA, 2025](29_references.md#source-1389)) | 9.4M, 7.0M, 5.6M | JUPITER, about 24,000: 12.2 days. Arrhenius, 1,528: 191 days |

At equal utilisation the H100 needs 3.2 times fewer chip-hours than the A100 (989 over 312). By the same arithmetic Llama 3 405B, at 3.8 × 10^25 FLOP, is 3.8 times the presumption, and DeepSeek-V3 on the 6ND derivation, at 3.3 × 10^24, is a third of it (E5). Epoch's data files list about 25 models with a stated or estimated training compute of at least 10^25 FLOP and 4 at or above 10^26, from a count of the published files made for this book; the files differ (23 to 26) and an Epoch insight of June 2025 said over 30 (E5) ([1361, Epoch AI, 2026](29_references.md#source-1361)). How many have been notified is not public.

## Who in Europe can train what, and how large the clusters are

**Proposition 8.** European organisations can train mid-size models on public systems but reach 10^25 FLOP only by exception, and the AI Gigafactories are a call for tenders, not capacity.

### The largest clusters, as reported

The reports on cluster size differ in grade, scope and tense, and the sizes of single runs are mostly not public.

| Report | Statement | Grade and limit |
|---|---|---|
| Meta, 12 March 2024 ([1363, Lee et al., 2024](29_references.md#source-1363)) | Two clusters of 24,576 H100 (RoCE and InfiniBand, 400 Gbps endpoints) used for Llama 3, which trained on up to 16K GPUs; a target of 350,000 H100 by end of 2024 | E4. The 350,000 was a target |
| MLPerf Training v6.1 ([1332, MLCommons, 2026](29_references.md#source-1332)) | Largest Closed systems 10,240 GPUs and 8,192 TPU7x | E1. What submitters chose to enter |
| Amazon, Project Rainier ([1364, Amazon, 2025](29_references.md#source-1364)) | "Nearly half a million Trainium2 chips" in use; Anthropic expected on more than a million by end of 2025 across training and inference | E4. "One of the world's largest" is marketing wording; the million spans sites and purposes |
| Microsoft, Fairwater ([1365, Guthrie, 2025](29_references.md#source-1365)) | A flat network over hundreds of thousands of GPUs, 72-GPU racks; "will deliver 10X the performance of the world's fastest supercomputer today" | E4. Announced, in the future tense; no benchmark, precision, MW or date |
| Epoch AI, 4 December 2026 ([1360, Epoch AI, 2026](29_references.md#source-1360)) | Estimated IT power: Colossus 2 about 1,246 MW, New Carlisle about 1,037 MW, Stargate Abilene about 824 MW; planned end states of 2,263 MW (2028) and 2,064 MW (2029) | E5. Typically within a factor of 1.4 of the truth in about 80% of cases, by Epoch's account; capacity, not a run; revised between updates |

Four points follow from the disputes. A cluster is not a run: Meta trained on up to 16K of 24,576 GPUs, and Epoch notes that facilities run many workloads in parallel. A chip count and a power figure are different units, and Epoch's figures exclude the cooling system's own draw ([1360, Epoch AI, 2026](29_references.md#source-1360)). Vendor wording carries the claims that cannot be tested. And estimates move: Epoch's figures for one site differ across its own updates. For the future, Epoch and EPRI report that the power of the largest frontier training runs has grown about 2.2 times a year and now exceeds 100 MW, and forecast 4 to 16 GW for the largest runs in 2030, which the authors call not certain because supply is not modelled; that is *expected* on a stated trend, with the authors' own caveat ([1362, You & Owen, 2025](29_references.md#source-1362)). What bears on T0 is the unit. The largest training facilities are now reported in megawatts, though at grade E5.

### European systems, AI Factories and Gigafactories

HPL is a double-precision benchmark. JUPITER's 1.000 exaflop/s on the TOP500 is FP64 and is not AI throughput; the GH200's dense BF16 peak is 14.8 times its FP64 tensor peak (990 against 67 TFLOP/s), and 10^25 operations at 10^18 per second would take 116 days, a calculation that answers no practical question ([1383, TOP500, 2026](29_references.md#source-1383)), ([1389, NVIDIA, 2025](29_references.md#source-1389)). The AI Act counts FLOP regardless of precision, so the low-precision peak is the relevant figure. The TOP500 is also a voluntary list, and a system's absence is not the absence of capacity.

| System | Operator and site | Accelerators | TOP500, November 2026 (HPL, FP64) | Status and access |
|---|---|---|---|---|
| JUPITER Booster | Jülich, Germany | About 24,000 GH200 (EuroHPC statement) | No. 5, 1,000.00 PFLOP/s | Operating; cornerstone of the JUPITER AI Factory ([1376, EuroHPC JU, 2025](29_references.md#source-1376)), ([1384, TOP500, 2026](29_references.md#source-1384)) |
| LUMI | CSC, Finland | AMD MI250X | No. 11, 379.70 | LUMI-G unavailable for new Large Scale allocations ([1381, EuroHPC JU, 2026](29_references.md#source-1381)) |
| Leonardo | CINECA, Italy | 13,824 A100 | No. 13, 241.20 | Booster unavailable for new Large Scale allocations |
| MareNostrum 5 ACC | BSC, Spain | H100 64 GB | No. 18, 175.30 | Largest stated allocation 4,644,864 GPU-hours; a GB200-based partition is described but not shown installed |
| Arrhenius | NAISS, Linköping | 1,528 GH200 | No. 45, 66.82 | Inaugurated 8 September 2026; shared by EuroHPC and NAISS in proportion to investment ([1377, EuroHPC JU, 2026](29_references.md#source-1377)) |
| Berzelius | NSC, Linköping | 752 A100 and 128 H200 (94 × 8 and 16 × 8) | Not among the ranks read | Allocated by NSC through SUPR to Swedish academic researchers ([1385, NSC, 2026](29_references.md#source-1385)) |
| Sweden AI Factory | NAISS and RISE | Not specified | Not listed | Contract with Bull signed 21 April 2026, EUR 29.76 million; installation "will start in 2026"; not shown operating ([1378, EuroHPC JU, 2026](29_references.md#source-1378)) |
| Alice Recoque | TGCC, France | AMD "MI430x", announced | Not in ranks 1 to 300 | Announced |

Sources for the accelerator and ranking columns are EuroHPC's system pages, graded E4, and the TOP500 entries, graded E1 ([1375, EuroHPC JU, 2026](29_references.md#source-1375)), ([1384, TOP500, 2026](29_references.md#source-1384)); LUMI's chip count was not found. The smaller EuroHPC systems are mostly of the A100 generation: MeluXina, Karolina, Vega and Deucalion use A100, while Discoverer has 32 H200 ([1375, EuroHPC JU, 2026](29_references.md#source-1375)). Other European accelerator systems on the list are not EuroHPC's: Eni HPC7 (MI300A, No. 6), Alps in Switzerland (GH200, No. 10), Isambard-AI phase 2 in the United Kingdom (GH200, No. 15), Nebius ISEG2 in the Netherlands (H200, No. 17), Gefion in Denmark (DGX H100, No. 46) and DeepL Mercury in Sweden (DGX H100, No. 106) ([1384, TOP500, 2026](29_references.md#source-1384)). I found no primary document on the training capacity of the European regions of the large clouds or of a European commercial lab, so this chapter does not say how much commercial training capacity exists in the Union. Every accelerator in the systems read is by NVIDIA or AMD; that is an observation about these sources and not a market share, and it bears on T5 as a dependency, not yet as an effect on delivery or cost.

**AI Factories.** EuroHPC states that 19 AI Factories and 13 antennas offer free, customised support to small and medium-sized enterprises and start-ups, and that most older systems integrate AI Factories with "AI-optimised" resources to be added ([1379, EuroHPC JU, 2026](29_references.md#source-1379)). The access modes of AI for Industrial Innovation are Playground (SMEs and start-ups, access within two working days, one to three months), Fast Lane (up to 50,000 GPU-hours for at most three months, access within four working days) and Large Scale (more than 50,000 GPU-hours, three, six or twelve months, peer reviewed, approval within ten working days, cut-offs about twice a month); they are free for AI SMEs and pay-per-use for other industrial users, while a separate AI for Science and Collaborative EU Projects mode is free for eligible public and private users ([1380, EuroHPC JU, 2026](29_references.md#source-1380)), ([1381, EuroHPC JU, 2026](29_references.md#source-1381)), ([1382, EuroHPC JU, 2026](29_references.md#source-1382)). These are the programme's own terms (E4). On 4 December 2026 the call pages marked Leonardo Booster and LUMI-G unavailable for new Large Scale allocations because of exceptionally high demand, and the same for MareNostrum 5 ACC, JUPITER Booster, Arrhenius GPU and MeluXina GPU in Fast Lane ([1381, EuroHPC JU, 2026](29_references.md#source-1381)), ([1382, EuroHPC JU, 2026](29_references.md#source-1382)). The call text gives 4,644,864 GPU-hours as the largest allocation per proposal on MareNostrum 5 ACC and 339,000 GPU-hours available a month; the ratio is 13.7 months, longer than the longest allocation of 12 months, and the text does not say whether the monthly figure is per proposal or per system, so I do not resolve it.

What the allocations buy follows from the thresholds table. The largest stated allocation delivers 6.6 × 10^24 FLOP at MFU 0.4 on H100-class chips, 66% of the presumption, and would need an MFU of 0.60 to reach 10^25; a Fast Lane request of 50,000 GPU-hours delivers 7.1 × 10^22, 0.7% of it (E5). Reaching 10^25 from public allocations therefore takes either several allocations, an FP8 recipe that raises the achieved FLOP/s, or a privately financed cluster.

**AI Gigafactories.** Council Regulation (EU) 2026/150 amends the EuroHPC regulation to define an AI gigafactory as a large-scale facility for the complete lifecycle of very large AI models; the Union contributes up to 17% of the capital expenditure of the computing infrastructure and the consortium carries the rest and all operating costs ([1372, Council of the European Union, 2026](29_references.md#source-1372)). Recital 6 states the scale as "at least, three to four times the number of the most advanced AI processors currently available in the most powerful AI factories", without quantifying the reference level, and I found no processor count in the Regulation or on the call pages. The call (EUROHPC-2026-CEI-AIGF-01) opened on 30 July 2026, with deadlines of 30 December 2026 for Lot 2 and 4 February 2027 for Lot 1, extended on 5 and 25 November, and the status was "Open" on 4 December 2026 ([1373, EuroHPC JU, 2026](29_references.md#source-1373)). The programme expects up to seven gigafactories in at least seven Member States, selection in early 2027 and operations within 18 months of selection (*expected*, a programme statement, E4), and more than EUR 20 billion in private investment ([1374, EuroHPC JU, 2026](29_references.md#source-1374)). None is selected or operating, and the bulk of the public funds is expected to come from the next Multiannual Financial Framework (*expected*, a programme statement). The sovereignty arguments are in *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)), the controls on compute held elsewhere in *AI Export Control*, Chapter 8 ([15, Nordqvist, 2026](29_references.md#source-15)), and the research base in *AI Solver*, Chapter 24 ([16, Nordqvist, 2026](29_references.md#source-16)).

## What this means for a buyer

These are the book's conclusions from the evidence above.

1. **Size before shopping.** Compute in FLOP (6ND), model state in bytes (about 16 per parameter in the common recipe) and the parallelism layout fix the accelerator-hours, the memory and the class of fabric. The sizing takes an afternoon and the answers are of order-of-magnitude accuracy; a quote for a cluster that was not preceded by it should be questioned.
2. **Buy sustained utilisation, not peak.** Ask for MFU at the stated scale, with its FLOP formula, denominator and precision, and plan at about 0.4. A figure above 0.5 is a vendor-reported result (E4) until measured by the buyer.
3. **Put recovery in the specification.** For a cluster meant to run one job for weeks, ask for the time to write a checkpoint of the state at your size, the host memory and bandwidth for first-stage writes, the spare-node policy and the burst rate of the storage. The model in this chapter implies that a blocking cost of tens of seconds, not minutes, is what keeps effective time above 90% at 16,000 GPUs.
4. **Use MLPerf for what it is.** It is audited time to a quality target for a slice, at stated sizes, with the precision field filled only from v6.1. Do not compare across rounds, and write measured energy at a stated boundary into the contract, since the benchmark rarely supplies it. The Model Documentation Form accepts "N/A" for energy where the compute or hardware provider has not supplied the information, so the contract is where that information is secured.
5. **Treat the thresholds as a planning input.** Below 10^23 FLOP they do not concern a run; between 10^23 and 10^25 they concern documentation; at 10^25 and above they concern notification. For most European organisations the working question is which allocation mode fits, and the answer depends on the availability notice of the day.
6. **Do not let the lifetime-share statistics decide the estate.** A global training share tells a buyer little about the load of their own training estate; their own utilisation and their own plans do.

## Planning a run in practice

### Practical guide: checking whether a planned run needs a notification and which European allocation fits

**Purpose.** Before a run is planned in hardware, estimate its cumulative compute in the way the Commission's guidelines count it, compare it with the thresholds, and match the accelerator-hours to an access mode.

**Roles.** The training lead owns the plan and the inputs. The hardware architect owns the two estimates and the peak figures. The AI Act compliance lead decides the role question (whether the organisation is a provider of a general-purpose AI model) and owns any notification clock. The research-computing liaison or procurement lead owns the allocation request. A record keeper commits the record.

**Steps.**

1. Ask the compliance lead whether the organisation will be a provider of a general-purpose AI model for this run, by training from scratch or by a modification large enough to count; Chapter 22 sets out the duties.
2. Estimate cumulative compute twice. Architecture-based: 6 × parameters × tokens (for a mixture of experts use activated parameters and mark the estimate as a derivation). Hardware-based: units × seconds × dense peak FLOP/s × planned utilisation. Include synthetic data generation (every sample), fine-tuning and weight merging; exclude evaluation, red teaming, reward models, parent models in distillation and activation recomputation.
3. Compare the two. If they differ by more than 30%, an input is wrong; the guidelines accept methods within an overall margin of 30%.
4. Compare the larger with the thresholds: 10^23 (indicative criterion for a general-purpose AI model), 10^25 (the Article 51(2) presumption), and for a modification of an existing model one third of the original's compute, or 3.3 × 10^22 if unknown. Treat an estimate at or above 7.7 × 10^24 (10^25 / 1.3) as potentially across the line.
5. If the estimate crosses or may cross 10^25, name the owner of the two-week notification (Article 52(1)), and start the clock from the compute plan and not from the end of training.
6. Convert to accelerator-hours, C / (peak × utilisation × 3,600), add an overhead for restarts, and pick the mode: up to 50,000 GPU-hours Fast Lane or local capacity; above it Large Scale, with the lead time of peer review and cut-offs. Read the live availability notice of the target system, and check the eligibility of your organisation type for each call, which I have not established for a regional authority.
7. Commit the record (artefact below) and re-estimate when the parameters or tokens change, or when the planned GPU-hours grow by a quarter.
8. Keep the Model Documentation Form fields ready for a request: training time range, wall-clock and hardware days, FLOP to two significant figures, and energy in MWh with the method used and its boundary.

**Defaults to adapt.** Planned utilisation 0.4 (Llama 3 reports 0.38 to 0.43); an overall margin of 30%; an action band from 7.7 × 10^24; an overhead of 10% of GPU-hours for restarts at large scale, based on Llama 3's effective time above 90%, and more where recovery is not automated; a re-estimate at each 25% growth. Adapt them to the cloud contract, which may fix the GPU-hours, and to the organisation's risk appetite.

```yaml
# HWD-NR-1301: planned training run, compute plan and notification check.
# ILLUSTRATIVE (Nordvik Region). Every figure is an assumption of the chapter.
id: HWD-NR-1301
status: illustrative
run:
  purpose: fine-tune an existing small language model (W1 Train, small)
  parameters: 7.0e+9          # assumption
  tokens: 2.0e+9              # assumption
  accelerator: H100-80GB
  gpu_hours_planned: 64      # assumption: 8 GPUs for 8 hours
  mfu_planned: 0.40          # assumption; Llama 3 reports 0.38 to 0.43 (1312)
estimates:                   # FLOP, cumulative training compute
  architecture_based: 8.4e+19   # 6 x parameters x tokens (1368, para 127 to 130)
  hardware_based: 9.1e+19       # GPU hours x 3600 x 9.89e14 x 0.40 (1368, para 123 to 126)
  margin_accepted: 0.30        # guidelines: overall error margin of 30% (1368)
  methods_agree: true          # |9.1e+19 - 8.4e+19| / 8.4e+19 = 0.083 < 0.30
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (1368)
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
  mode: none                    # 64 GPU hours is below the Fast Lane scale of 50,000
  note: local or rented GPUs; no EuroHPC allocation needed
review:
  owner: AI Act compliance lead      # role, not a person
  re_estimate_when: [parameters change, tokens change, gpu_hours_planned grows by 25%]
  next_review: 2027-03-31
```

**Definition of done.** The record is in version control; both estimates are present and agree within 30%; the compliance lead has signed the role decision; the allocation mode and hours are chosen and the availability checked on a stated date; where the estimate is at or above 7.7 × 10^24, a named owner holds the notification date; and the energy and compute fields of the Model Documentation Form can be filled from the record. A checker that recomputes the estimates and applies the thresholds is in Appendix A.

### Across the usage modes

Training is a demand that few organisations place directly. The table is the book's reading of how each mode of use reaches training hardware.

| Mode | Demand placed on training hardware | Where it is met |
|---|---|---|
| **Mode 0 Ambient AI** | None; the organisation uses models others trained | Through the provider's price and availability |
| **Mode 1 Conversational assistants** | None | As Mode 0 |
| **Mode 2 Embedded workplace assistants** | None | As Mode 0 |
| **Mode 3 Agentic work tools** | None directly; adaptation by the tool's provider | As Mode 0 |
| **Mode 4 Built AI applications** | Fine-tuning and adaptation of small models, and embedding models (W1 small, W4); about 8.4 × 10^19 FLOP, or 59 H100-hours at MFU 0.4, for a 7-billion-parameter model on 2 billion tokens (illustrative, E5) | Rented or local GPUs; an allocation for heavier work |
| **Mode 5 Autonomous production agents** | As Mode 4, repeated if the organisation chooses to re-adapt a model as its operating data change | As Mode 4; the frequency is a decision, not a demand set by the mode |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions of this chapter, not facts of the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region fine-tunes small models occasionally and uses a national or EuroHPC allocation for its heaviest work, the simulation and model development of the Analytics and Optimisation Unit. The record above, HWD-NR-1301, is a fine-tuning run of an assumed 7-billion-parameter model on 2 billion tokens: 8.4 × 10^19 FLOP, 0.08% of the 10^23 indicative criterion and 0.25% of the 3.3 × 10^22 modification fallback, so the notification question is closed on the arithmetic and the run needs no allocation. The more difficult question is the heavy work. A request above 50,000 GPU-hours is a Large Scale request with peer review and a lead time, on systems whose availability notices change. The access route for a regional authority is not settled by the sources: Berzelius is allocated to Swedish academic researchers, and the EuroHPC modes distinguish SMEs, other industrial users and eligible public users. Nordvik's research office works with a regional university, which may be the route; I have not found a rule that confirms it, and the question goes to the allocation owner before the plan assumes a system.

Hansa Mutual has a research cluster for training and fine-tuning (W1) and for catastrophe-model workloads. The profile gives no size, so the arithmetic is by scale: at 512 H100-class accelerators, the size of the MLPerf example, 10^25 FLOP would take about 571 days at MFU 0.4, so a cluster of that order is a fine-tuning and research resource and not a platform for crossing the presumption. The planning record is the same as Nordvik's, with one addition: it names where the run executes, because compute used by entities outside the Union sits in a separate arrangement subject to export-control review (*AI Export Control*, Chapter 8) ([15, Nordqvist, 2026](29_references.md#source-15)). The duties that follow from any notification, and the DORA and AI Act obligations around them, are in Chapter 22.

## Summary

A training run's demands can be computed before any purchase: about 6 FLOP per parameter per token, and about 16 bytes of model state per parameter before activations, laid out over data, tensor, pipeline, expert and sequence parallelism, each with its own fabric demand. Large runs reach 38% to 57% of peak arithmetic in reports that are developer-run, differ in formula, denominator and precision, and are not independently measured. At 16,000 GPUs a run is interrupted every few hours, and effective time above 90% requires recovery measured in tens of seconds, which makes host-memory checkpointing and storage bandwidth hardware requirements. MLPerf Training is the one audited comparison, and its slices, its mixing of software year with silicon, its unrecorded precision before v6.1 and its near absence of energy limit what it supports. The worked example gives a time ratio of 2.21 between H100 and GB200 at 512 accelerators in one round (E1) and an energy ratio between 0.93 and 1.69 that depends on the boundary (E5). Published training energy has no common boundary, and no figure exists for a 405-billion-parameter model.

For the thesis, the evidence in this chapter is as follows. T0 is partly supported: a run at 40% of peak is not limited by **L1 Silicon** alone, and the failure and checkpoint data show time lost to hardware faults, restarts and storage bandwidth, though no source decomposes the remainder across **L2 Memory** and **L3 Interconnect**. The claim that the **binding constraint** is now **L4 Facility** and **L5 Energy** is open for training: it rests on E5 estimates of facility power, vendor announcements and one developer statement about power swings. T1 is open: audited evidence at scale exists almost only for NVIDIA parts, the one same-size comparison across families (TPU7x and GB300 at 8,192 chips, 11% apart) is vendor-run and carries no energy or cost, and the single-node AMD results are 5.6% to 8.7% behind B200 on one small benchmark, so fit has not been tested for **W1 Train** by independent measurement. T3 has thin support: the same 10^25 FLOP takes 3.2 times fewer chip-hours on an H100 than an A100, yet A100-generation systems (Leonardo, MeluXina, Karolina, Vega and Berzelius Ampere) remain in European public service five years after an A100 datasheet dated June 2021, and the AI Gigafactories are expected to operate only 18 months after a selection that has not happened; installation dates for the older systems were not established. T5 is consistent and not tested: every accelerator in the European systems read is from NVIDIA or AMD, but no effect on delivery or cost was measured.

For a European organisation the practical result is narrower than the headlines. The 10^25 FLOP presumption of Article 51(2) is counted by a stated method and, on the guidelines' own arithmetic, is a matter of weeks on the largest European machine used whole and of years on a mid-range one; no single AI Factories allocation reaches it at planned utilisation. Most organisations will train small models, document the estimate and use an allocation for heavier work. The counter-position that training is a small share of lifetime compute holds for the fleets and years where it was measured and does not decide a buyer's own estate. Chapter 14 turns to the other side of the token ledger, inference, where the same chips are asked for prefill and decode and the unit is the generated token.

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
34. **MLCommons (n.d.).** *MLPerf Training Benchmark.* ([1336, MLCommons, n.d.](29_references.md#source-1336))
35. **MLCommons (n.d.).** *MLPerf Training Rules.* ([1337, MLCommons, n.d.](29_references.md#source-1337))
36. **Liu et al. (2025).** *MLCommons MLPerf Training Expands with Llama 3.1 405B.* ([1338, Liu et al., 2025](29_references.md#source-1338))
37. **Hodak et al. (2025).** *MLPerf Training Adds Llama 3.1 8B Benchmark.* ([1339, Hodak et al., 2025](29_references.md#source-1339))
38. **Tschand et al. (2025).** *MLPerf Power.* HPCA 2025. ([1340, Tschand et al., 2025](29_references.md#source-1340))
39. **Meta (n.d.).** *Llama 3.1 model card.* ([1342, Meta, n.d.](29_references.md#source-1342))
40. **Meta (n.d.).** *Llama 4 model card.* ([1343, Meta, n.d.](29_references.md#source-1343))
41. **Luccioni et al. (2022).** *Estimating the Carbon Footprint of BLOOM, a 176B Parameter Language Model.* ([1344, Luccioni et al., 2022](29_references.md#source-1344))
42. **Groeneveld et al. (2024).** *OLMo: Accelerating the Science of Language Models.* ([1346, Groeneveld et al., 2024](29_references.md#source-1346))
43. **OpenAI (2025).** *gpt-oss-120b and gpt-oss-20b Model Card.* ([1348, OpenAI, 2025](29_references.md#source-1348))
44. **Mistral AI (2025).** *Our contribution to a global environmental standard for AI.* ([1349, Mistral AI, 2025](29_references.md#source-1349))
45. **European Union (2024).** *Regulation (EU) 2024/1689 (AI Act), Articles 51 and 53, Annex XI (consolidated version of 27 July 2026).* ([1350, European Union, 2024](29_references.md#source-1350))
46. **Oliver & Bommasani (2025).** *Code of Practice for General-Purpose AI Models: Transparency Chapter.* European Commission. ([1352, Oliver & Bommasani, 2025](29_references.md#source-1352))
47. **European Commission (2025).** *Model Documentation Form of the General-Purpose AI Code of Practice.* ([1353, European Commission, 2025](29_references.md#source-1353))
48. **European Commission (2025).** *Commission Guidelines on the scope of the obligations for providers of general-purpose AI models, C(2025) 7719 final.* ([1368, European Commission, 2025](29_references.md#source-1368))
49. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU.* ([1355, NVIDIA, n.d.](29_references.md#source-1355))
50. **NVIDIA (n.d.).** *Introduction to NVIDIA DGX H100/H200 Systems.* ([1356, NVIDIA, n.d.](29_references.md#source-1356))
51. **NVIDIA (n.d.).** *NVIDIA DGX GB200 User Guide: Hardware.* ([1359, NVIDIA, n.d.](29_references.md#source-1359))
52. **Epoch AI (2026).** *Largest AI data centers ranked by power capacity.* ([1360, Epoch AI, 2026](29_references.md#source-1360))
53. **Epoch AI (2026).** *Data on AI models.* ([1361, Epoch AI, 2026](29_references.md#source-1361))
54. **You & Owen (2025).** *How much power will frontier AI training demand in 2030?* Epoch AI. ([1362, You & Owen, 2025](29_references.md#source-1362))
55. **Lee et al. (2024).** *Building Meta's GenAI Infrastructure.* ([1363, Lee et al., 2024](29_references.md#source-1363))
56. **Amazon (2025).** *AWS activates Project Rainier.* ([1364, Amazon, 2025](29_references.md#source-1364))
57. **Guthrie (2025).** *Inside the world's most powerful AI datacenter.* Microsoft. ([1365, Guthrie, 2025](29_references.md#source-1365))
58. **European Parliament and Council (2026).** *Regulation (EU) 2026/1744 (Digital Omnibus on AI).* ([1366, European Parliament and Council, 2026](29_references.md#source-1366))
59. **European Parliament and Council (2026).** *Regulation (EU) 2024/1689, consolidated version of 27 July 2026.* ([1367, European Parliament and Council, 2026](29_references.md#source-1367))
60. **European Commission (2026).** *Signatories of the code of practice.* ([1371, European Commission, 2026](29_references.md#source-1371))
61. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 amending Regulation (EU) 2021/1173.* ([1372, Council of the European Union, 2026](29_references.md#source-1372))
62. **EuroHPC JU (2026).** *Call for tenders for AI Gigafactory Consortia.* ([1373, EuroHPC JU, 2026](29_references.md#source-1373))
63. **EuroHPC JU (2026).** *EuroHPC Joint Undertaking launches AI Gigafactories call.* ([1374, EuroHPC JU, 2026](29_references.md#source-1374))
64. **EuroHPC JU (2026).** *Our Supercomputers.* ([1375, EuroHPC JU, 2026](29_references.md#source-1375))
65. **EuroHPC JU (2025).** *JUPITER officially propels Europe into the exascale era.* ([1376, EuroHPC JU, 2025](29_references.md#source-1376))
66. **EuroHPC JU (2026).** *EuroHPC JU inaugurates Arrhenius.* ([1377, EuroHPC JU, 2026](29_references.md#source-1377))
67. **EuroHPC JU (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* ([1378, EuroHPC JU, 2026](29_references.md#source-1378))
68. **EuroHPC JU (2026).** *AI Factories.* ([1379, EuroHPC JU, 2026](29_references.md#source-1379))
69. **EuroHPC JU (2026).** *AI Factories Access Modes.* ([1380, EuroHPC JU, 2026](29_references.md#source-1380))
70. **EuroHPC JU (2026).** *Large Scale Access to AI factories.* ([1381, EuroHPC JU, 2026](29_references.md#source-1381))
71. **EuroHPC JU (2026).** *Fast Lane Access to AI factories.* ([1382, EuroHPC JU, 2026](29_references.md#source-1382))
72. **TOP500 (2026).** *TOP500 release, November 2026.* ([1383, TOP500, 2026](29_references.md#source-1383))
73. **TOP500 (2026).** *TOP500 List, November 2026.* ([1384, TOP500, 2026](29_references.md#source-1384))
74. **NSC (2026).** *Berzelius.* National Supercomputer Centre, Linköping University. ([1385, NSC, 2026](29_references.md#source-1385))
75. **NVIDIA (2021).** *NVIDIA A100 Tensor Core GPU datasheet.* ([1387, NVIDIA, 2021](29_references.md#source-1387))
76. **NVIDIA (2022).** *NVIDIA H100 Tensor Core GPU datasheet.* ([1388, NVIDIA, 2022](29_references.md#source-1388))
77. **NVIDIA (2025).** *NVIDIA GH200 Grace Hopper Superchip datasheet.* ([1389, NVIDIA, 2025](29_references.md#source-1389))
78. **Biden (2023).** *Executive Order 14110.* Federal Register. ([1390, Biden, 2023](29_references.md#source-1390))
79. **Trump (2025).** *Initial Rescissions of Harmful Executive Orders and Actions.* The White House. ([1391, Trump, 2025](29_references.md#source-1391))
80. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3. ([3, Nordqvist, 2026](29_references.md#source-3))
81. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15. ([15, Nordqvist, 2026](29_references.md#source-15))
82. **Nordqvist, G. (2026).** *AI Solver.* The Transformed Architecture, Book 16. ([16, Nordqvist, 2026](29_references.md#source-16))
