# Training hardware: what building a model demands {#training-hardware}

Training is the workload class **W1 Train**, and it asks all five layers for everything at once: arithmetic from **L1 Silicon**, room for the model and its optimiser state in **L2 Memory**, traffic every step across **L3 Interconnect**, and, at the largest scale, a building and power (**L4 Facility**, **L5 Energy**) that decide how many chips can run together. This chapter asks what a run demands of each layer, how much of the peak a large run uses, what fails, what can be compared, and what a run's size triggers in European law and access. It applies the **token ledger** to a training run, where the unit is the trained token and the terms are trained tokens per second per accelerator, joules per trained token at a stated boundary and euro per trained token (the record itself is Chapter 15), and it grades every quantitative claim **E1** to **E5**. It tests **T0**, whether the **binding constraint** moves from arithmetic to memory, fabric, building and power; **T1**, whether fit beats rank; and **T3**, whether buildings are slower than chips. It touches **T5** through the question of who supplies the clusters on which European models are trained.

*Research question: What does a training run demand of compute, memory and fabric, how much of that does a large run use and lose, what can be compared and at what grade, and what do the size and the energy of a run mean for a European organisation that must decide whether to train, where and under which obligations?*

*Answer in brief: A run's demands can be computed in advance: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter. Large runs reach 38% to 57% of peak arithmetic, are interrupted every few hours at 16,000 GPUs, and cannot be compared across reports. The one audited comparison, MLPerf Training, times slices and almost never measures energy, so published training energy has no common boundary. The AI Act counts compute by method; 10^25 FLOP is weeks of the largest European machine and beyond any single AI Factories allocation. The evidence partly supports T0, leaves T1 open and gives T3 thin support.*

![Diagram of a training run's demands: model size and token count set compute and memory, and each parallelism family places its traffic on the scale-up or the scale-out fabric](images/diagram_13_training_demands.png)

*Figure 13.1: From model size and token count to compute, memory and fabric demand, with the parallelism family that carries each kind of traffic.*

The chapter covers the pre-training and large-scale fine-tuning of language models. It leaves model architecture and data aside, and collectives (Chapter 11), inference (Chapter 14), the ledger record (Chapter 15), power and cooling (Chapter 16) and the full AI Act duties (Chapter 22) to their chapters. Statuses are as of 4 December 2026.

## The argument in eight propositions

1. A run's compute, memory and traffic can be sized in advance, which fixes the class of cluster needed.
2. Large runs reach 38% to 57% of peak arithmetic, so peak arithmetic does not limit them, but the reports are not like-for-like.
3. At 16,000 GPUs failure is a design input, and checkpoint bandwidth is a hardware requirement.
4. MLPerf Training is the only audited comparison; it times slices, mixes silicon with software year and rarely measures energy.
5. Training energy is not published in comparable form; any figure is an estimate whose boundary must be stated.
6. "Training is a small share of lifetime compute" holds for the fleets and years measured, not for a developer of new models.
7. The AI Act counts cumulative training compute by a stated method; 10^25 FLOP is weeks on the largest European machine and years on a mid-range one.
8. European organisations can train mid-size models on public systems but reach 10^25 FLOP only by exception; the AI Gigafactories are a call, not capacity.

## What a run demands: compute, memory and traffic (proposition 1)

Kaplan et al. estimate the non-embedding training compute of a dense transformer as C ≈ 6N FLOP per training token, two for the forward pass and about four for the backward pass ([1301, Kaplan et al., 2020](29_references.md#source-1301)). Hoffmann et al. adopt 6ND for N parameters and D tokens and found it within 0.99 to 1.10 of their exact count for models of 73 million to 6.8 billion parameters ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). It reproduces Meta's figure for Llama 3 405B: 6 × 405 × 10^9 × 15.6 × 10^12 = 3.79 × 10^25 FLOP against 3.8 × 10^25 stated ([1312, Llama Team, 2024](29_references.md#source-1312)); the check is the book's arithmetic (E5). The rule omits embeddings and context-dependent terms, which Kaplan et al. flag for very long contexts, and was checked only on dense models. For a mixture of experts, compute follows the activated parameters ([1310, Fedus et al., 2022](29_references.md#source-1310)); 6ND on DeepSeek-V3's 37 billion activated parameters and 14.8 trillion tokens gives 3.29 × 10^24 FLOP ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)), a derivation (E5) because no source I read states it as the rule.

For mixed-precision training with Adam, model state takes 2Ψ bytes for 16-bit parameters, 2Ψ for gradients and 12Ψ for optimiser states (a 32-bit parameter copy, momentum and variance): 16Ψ bytes for Ψ parameters, before activations ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)). That is a recipe, not a law; DeepSeek-V3 keeps the Adam moments in BF16 ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). Activations come on top, and recomputing only the attention-score part saves 70% of activation memory for GPT-3 and 65% for MT-NLG at 2.7% and 1.6% extra FLOP, by NVIDIA's own analysis (E4) ([1304, Korthikanti et al., 2022](29_references.md#source-1304)).

**A worked sizing.** Take a dense model of 70 billion parameters on 1.4 trillion tokens, the shape of Chinchilla (20 tokens per parameter) ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The utilisation of 0.4 is an assumption, near the 38% to 43% Llama 3 reports ([1312, Llama Team, 2024](29_references.md#source-1312)); 989 TFLOP/s is the dense BF16 peak that the Commission's guidelines use for the H100 ([1368, European Commission, 2025](29_references.md#source-1368)).

| Quantity | Arithmetic | Result | Grade |
|---|---|---|---|
| Training compute | 6 × 70 × 10^9 × 1.4 × 10^12 | 5.88 × 10^23 FLOP | E5 |
| Model state | 16 B × 70 × 10^9 | 1.12 TB; at least 14 accelerators of 80 GB before activations | E5 |
| Accelerator-hours | 5.88 × 10^23 / (989 × 10^12 × 0.4 × 3,600) | about 4.1 × 10^5 H100-hours | E5 |
| Wall clock, 1,024 GPUs | 4.1 × 10^5 / 1,024 / 24 | 16.8 days | E5 |
| Wall clock, 4,096 GPUs | 4.1 × 10^5 / 4,096 / 24 | 4.2 days | E5 |

The wall-clock rows assume linear scaling and no failures, which the next sections qualify. Hoffmann et al. count 5.76 × 10^23 FLOP for Gopher, whose budget Chinchilla matched ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). The script is in Appendix A.

Parallelism spreads compute and state over chips, and each family puts a different load on the fabric. Chapter 11 owns collectives and topologies; the table gives only each family's demand.

| Family | What is split | Traffic | Where it wants to run | Source |
|---|---|---|---|---|
| Data (with ZeRO) | The batch; replicas of the model | Gradient reduction of 2Ψ per step; 3Ψ if parameters are also partitioned | Scale-out | ([1303, Rajbhandari et al., 2020](29_references.md#source-1303)) |
| Tensor | Each layer | Two all-reduces per layer forward and two backward, 8bsh(t−1)/t per layer per device and micro-batch | Inside the scale-up domain; tensor degree up to the GPUs per server | ([1305, Narayanan et al., 2021](29_references.md#source-1305)) |
| Pipeline | Layers into stages | bsh between consecutive stages; idle fraction (p−1)/m | Across servers | ([1305, Narayanan et al., 2021](29_references.md#source-1305)), ([1307, Huang et al., 2019](29_references.md#source-1307)) |
| Expert | Experts over devices | All-to-all dispatch and combine; cost grows with the square root of the device count in GShard | The densest fabric available | ([1309, Lepikhin et al., 2020](29_references.md#source-1309)), ([1310, Fedus et al., 2022](29_references.md#source-1310)) |
| Sequence or context | The sequence dimension | Two all-to-alls around attention; constant volume if sequence length and devices grow together | Scale-up; the head count bounds the degree (the book's inference) | ([1330, Jacobs et al., 2023](29_references.md#source-1330)) |

In GShard, sixteen times more experts raised the time of the mixture-of-experts layer about 3.75 times and the share of dispatch and combine from 16% to 36% ([1309, Lepikhin et al., 2020](29_references.md#source-1309)). With 16 pipeline stages the idle fraction is 23% at 64 micro-batches and 5.9% at 256 (assumed counts; the source gives the formula) ([1305, Narayanan et al., 2021](29_references.md#source-1305)). Real runs combine the families: Llama 3 405B used tensor 8, pipeline 16, context 1 and data 128 on 16,384 GPUs at 8,192 tokens, and context 16 and data 8 at 131,072 ([1312, Llama Team, 2024](29_references.md#source-1312)). DeepSeek-V3 used 16-way pipeline and 64-way expert parallelism over eight nodes with no tensor parallelism, and notes NVLink at 160 GB/s against 50 GB/s of InfiniBand ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)). In these sources the heaviest-traffic families sit inside the scale-up domain and the lightest cross the scale-out network, so the size of that domain shapes the layouts a cluster can run.

## Utilisation: what large runs reach and why reports do not compare (proposition 2)

Model FLOPs utilisation (MFU, defined in Chapter 2) is observed model FLOP/s over theoretical peak; hardware FLOPs utilisation (HFU) also counts recomputed activations ([1313, Chowdhery et al., 2022](29_references.md#source-1313)). Every row below is developer-reported (E4) unless marked.

| Run | Year | Hardware and scale | Reported | Limitation |
|---|---|---|---|---|
| PaLM 540B | 2022 | 6,144 TPU v4 | MFU 46.2%, HFU 57.8% ([1313, Chowdhery et al., 2022](29_references.md#source-1313)) | Comparison rows for other models are PaLM's recomputations |
| Megatron-LM, 1T | 2021 | 3,072 A100 | 502 PFLOP/s, 52% of peak per GPU ([1305, Narayanan et al., 2021](29_references.md#source-1305)) | NVIDIA's own system; a time estimate, not a completed run |
| Megatron-LM, sequence parallelism | 2022 | A100; 2,240 GPUs for 530B | MFU 41.5% to 56.3%; 54.2% at 2,240 GPUs ([1304, Korthikanti et al., 2022](29_references.md#source-1304)) | Vendor-run |
| OPT-175B | 2022 | 992 A100 | 147 TFLOP/s per GPU, 47% of 312 (E5) ([1314, Zhang et al., 2022](29_references.md#source-1314)) | No MFU stated |
| BLOOM 176B | 2022 | 384 A100 | 156 TFLOP/s, about half of peak ([1315, BigScience Workshop, 2022](29_references.md#source-1315)) | Fastest configuration, not the run average |
| MegaScale, 175B | 2024 | 12,288 Ampere GPUs | MFU 55.2%, down from 59.1% as GPUs grow at fixed batch ([1319, Jiang et al., 2024](29_references.md#source-1319)) | Production MFU not reported |
| Llama 3 405B | 2024 | 8,192 and 16,384 H100 | MFU 43%, 41%, and 38% at 131,072 tokens ([1312, Llama Team, 2024](29_references.md#source-1312)) | Denominator not stated in the passages read |
| Olmo 3 | 2025 | H100 | About 43% (7B) and 41% (32B) ([1316, Olmo Team, 2025](29_references.md#source-1316)) | Denominator not quoted |
| DeepSeek-V3 | 2024 | 2,048 H800, FP8 | No MFU; derived average 343 TFLOP/s per GPU (E5) ([1311, DeepSeek-AI, 2024](29_references.md#source-1311)) | Not an MFU: FP8 and BF16 mixed, H800 peak not read |
| Llama 4 Behemoth | 2025 | 32K GPUs, FP8 | 390 TFLOP/s per GPU ([1328, Meta, 2025](29_references.md#source-1328)) | No GPU model, peak or MFU; "still training" in April 2025, later status not verified |

The stated MFUs lie between 38% and 57%: highest in vendor-run and developer-run reports on A100 (56.3%, 55.2%), lowest in the large open reports on H100 (38% to 43%). I found no independent (E1) measurement of an LLM training run's MFU.

Five things keep the numbers apart. The formula differs: PaLM's 46.2% counts attention FLOPs and is 45.7% without them ([1313, Chowdhery et al., 2022](29_references.md#source-1313)), and several reports do not state theirs. The denominator differs: the H100 datasheet shows 2,000 TFLOP/s "with sparsity" and says the figure is half without ([1388, NVIDIA, 2022](29_references.md#source-1388)), so a utilisation against the sparse figure is half of one against the dense. The precision differs: the GH200 datasheet gives 1,979 TFLOP/s dense for FP8 against 990 for BF16 ([1389, NVIDIA, 2025](29_references.md#source-1389)), so the same FLOP/s is half the MFU against an FP8 peak, and DeepSeek-V3 and Llama 4 train in FP8. The scope differs: a best configuration or a whole run. The scale differs: Llama 3's MFU fell from 43% to 41% when the batch per data-parallel group had to shrink to hold 16 million tokens per batch ([1312, Llama Team, 2024](29_references.md#source-1312)). An MFU says how well one configuration used its chips; it does not rank the chips.

Dividing 3.8 × 10^25 FLOP by the 30.84 million H100 GPU-hours on Meta's model card ([1342, Meta, n.d.](29_references.md#source-1342)) gives 342 TFLOP/s per GPU over the run, below the paper's 380 to 430. The sources do not explain the gap; lost time is one reading, and the book's inference. For T0 the finding is limited: a run at 40% of peak is not limited by arithmetic alone, but no source decomposes the other 60% into memory traffic, communication, pipeline idle time, imbalance and restarts.

## Failures and checkpoints at scale (proposition 3)

In a 54-day snapshot of Llama 3 405B pre-training on 16K H100, Meta recorded 466 job interruptions, 47 planned and 419 unexpected; about 78% of the unexpected ones were attributed to confirmed or suspected hardware, manual intervention was needed three times, and effective training time stayed above 90% (E4) ([1312, Llama Team, 2024](29_references.md#source-1312)). That is 7.8 unexpected interruptions a day, one every 3.1 hours, or one per roughly 50,000 GPU-hours (E5, assuming all 16,384 GPUs ran throughout).

The root-cause table needs a correction before use. Its counts for the 419 are: faulty GPU 148, GPU HBM3 memory 72, software bug 54, network switch or cable 35, unplanned host maintenance 32, GPU SRAM 19, GPU system processor 17, NIC 7, NCCL watchdog timeouts 7, silent data corruption 6, GPU thermal interface and sensor 6, and 2 to 3 each in the remaining categories. The printed percentage for faulty GPU is 30.1%, but 148 of 419 is 35.3%, and the stated GPU share of 58.7% follows the printed percentages. From the counts, the six GPU-named categories total 268, or 64.0%. I use the counts and have not checked whether a later version corrects the table. Other operators report in other units: OPT-175B on 992 A100 had at least 35 manual restarts in about two months ([1314, Zhang et al., 2022](29_references.md#source-1314)); BLOOM on 384 A100 saw one to two GPU failures a week, absorbed by four spare nodes ([1315, BigScience Workshop, 2022](29_references.md#source-1315)); MegaScale restarted more than 100 times on more than 10,000 GPUs ([1319, Jiang et al., 2024](29_references.md#source-1319)). Meta's cluster study puts the node failure rate at 6.50 per 1,000 node-days on a 16K-GPU A100 cluster and projects a mean time to failure of 1.8 hours for a 16,384-GPU job and 0.23 hours for 131,072 GPUs (E2; an extrapolation from a failure model) ([1322, Kokolis et al., 2025](29_references.md#source-1322)). The first implies 13.3 node failures a day on 2,048 nodes, 1.7 times the Llama 3 rate; the unit (node against job), the generation and the period differ, so the two are not merged.

Silent data corruption, a wrong result without an error, is 6 of the 419. The evidence beyond that is thin: CPU studies at Meta and Google ([1317, Dixit et al., 2021](29_references.md#source-1317)), ([1318, Hochschild et al., 2021](29_references.md#source-1318)) and the Gemini report's expectation of corruption every week or two at its scale ([1321, Gemini Team, 2023](29_references.md#source-1321)), not measurements of accelerators in training jobs.

**Checkpoint arithmetic.** A checkpoint of a 405-billion-parameter dense model holding the 32-bit parameter copy and the two Adam moments (12 bytes per parameter) is 4.86 TB; with a 2-byte working copy 5.67 TB; with the full 16 bytes 6.48 TB. Spread over 16,384 GPUs that is 297, 346 and 396 MB each, inside the 1 MB to 4 GB per GPU that Llama 3 reports. Its storage was a 240 PB file system over 7,500 SSD servers with 2 TB/s sustained and 7 TB/s peak, and checkpoint writes were bursty ([1312, Llama Team, 2024](29_references.md#source-1312)). At 2 TB/s, which no single job gets on a shared system, 4.86 TB takes 2.4 s; at 100 GB/s, 49 s; at 10 GB/s, 486 s (E5).

The first-order interval rule that Kokolis et al. name as Young and Daly's gives, for write cost δ and mean time to failure M, a best interval τ = √(2δM) and a lost fraction of about δ/τ + τ/(2M), plus restart time over M ([1322, Kokolis et al., 2025](29_references.md#source-1322)). I did not read the rule in the primary papers; it assumes exponential failures.

| Case (5-minute restart assumed) | Interval | Lost to writes and rework | Restart | Effective time |
|---|---|---|---|---|
| M = 1.8 h, write 300 s | 33 min | 30.4% | 4.6% | 0.65 |
| M = 2.5 h, write 10 s | 7 min | 4.7% | 3.3% | 0.92 |
| M = 3.1 h (Llama 3 observed), write 300 s | 43 min | 23.2% | 2.7% | 0.74 |
| M = 3.1 h, write 60 s | 19 min | 10.4% | 2.7% | 0.87 |
| M = 3.1 h, write 10 s | 8 min | 4.2% | 2.7% | 0.93 |

The second row agrees with Kokolis et al., who find that an effective training time ratio of 0.9 at about 12,000 GPUs needs a checkpoint write overhead of about 10 seconds ([1322, Kokolis et al., 2025](29_references.md#source-1322)). The Llama 3 rows are derived (E5): at the observed rate, effective time above 90% implies a blocking checkpoint cost of about 30 seconds or less, if Meta's metric is defined like this model's. Writing 4.86 TB in 30 seconds needs about 160 GB/s for one job, 8% of the 2 TB/s that Llama 3's whole file system sustained, and the operators wrote first to memory instead: MegaScale writes each worker's state to host memory, resumes training and moves it to storage in the background ([1319, Jiang et al., 2024](29_references.md#source-1319)). Google replaced periodic writes to persistent storage with redundant in-memory copies and raised the goodput of its largest Gemini job from 85% to 97% ([1321, Gemini Team, 2023](29_references.md#source-1321)). A research system also named Gemini, checkpointing to peer CPU memory, recovered over 13 times faster than existing solutions on Amazon instances, not in a production run ([1320, Wang et al., 2023](29_references.md#source-1320)). PyTorch's distributed checkpointing offers an asynchronous save ([1329, PyTorch, 2026](29_references.md#source-1329)). Llama 3 also reports instant power swings of tens of megawatts when all GPUs wait for a checkpoint or restart together; this is a developer statement without data (E4), taken up in Chapter 16 ([1312, Llama Team, 2024](29_references.md#source-1312)).

## MLPerf Training: the audited comparison and its limits (proposition 4)

MLPerf Training measures wall-clock time to a stated quality target; the Closed division requires the reference model and the Available category admits only components that can be bought or rented ([1336, MLCommons, n.d.](29_references.md#source-1336)). Results are E1. The v5.0 round of 4 June 2025 introduced Llama 3.1 405B pre-training ([1334, MLCommons, 2025](29_references.md#source-1334)); v6.0 of 16 June 2026 had 24 submitters, 95 systems and 13 accelerator types ([1333, MLCommons, 2026](29_references.md#source-1333)); v6.1 of 16 November 2026 had 153 systems and 250 results, with the largest Closed systems at 10,240 GPUs and 8,192 TPU7x chips, and retired the 405B benchmark because large dense models "are no longer representative of large-scale pretraining" ([1331, MLCommons, 2026](29_references.md#source-1331)), ([1332, MLCommons, 2026](29_references.md#source-1332)). The last dense-model results are those of v6.0.

The limits are specific.

- **A slice, not a run.** The 405B benchmark resumes from the fully trained Hugging Face checkpoint, with the tokenizer replaced, and stops when validation log perplexity reaches 5.6; the median of three runs counts ([1338, Liu et al., 2025](29_references.md#source-1338)).
- **Who runs it.** Entries come mostly from vendors and cloud partners on their own systems at sizes they choose ([1332, MLCommons, 2026](29_references.md#source-1332)). No AMD or Google result exists for Llama 3.1 405B in v5.0, v5.1 or v6.0 ([1335, MLCommons, 2026](29_references.md#source-1335)).
- **Precision.** The rules pre-approve many formats and require the lowest precision used to be logged from v6.1 ([1337, MLCommons, n.d.](29_references.md#source-1337)). The v5.0 rows carry no precision field, and I claim none for them.
- **Software year.** On the same 512-GPU GB200 configuration the time fell from 121.76 minutes in v5.0 to 84.94 in v5.1, 30.2% less, with newer software and no hardware change. Two v5.0 submitters on the same hardware differ by 0.5% (121.76 and 121.09), a gauge of run-to-run and software variance ([1335, MLCommons, 2026](29_references.md#source-1335)).
- **Energy.** MLPerf Power is optional. By my count of the dashboard data there are five energy-measured Closed training rows since v5.0, none for Llama 3.1 405B or DeepSeek-V3 ([1335, MLCommons, 2026](29_references.md#source-1335)), and in v6.1 one submitter supplied the round's only energy measurement ([1332, MLCommons, 2026](29_references.md#source-1332)). Its boundary is the system under test, and PUE is excluded by design ([1340, Tschand et al., 2025](29_references.md#source-1340)).

| Accelerator | Round | Submitter | Minutes to target | Note |
|---|---|---|---|---|
| H100 SXM5 80 GB | v5.0 | NVIDIA | 269.12 | NeMo 25.01; 64 nodes of 8 |
| H200 SXM 141 GB | v5.1 | Nebius | 237.61 | NeMo 25.01; cloud |
| GB200 | v5.0 | NVIDIA | 121.76 | NeMo 25.04; 128 nodes of 4 |
| GB200 | v5.0 | CoreWeave, IBM, NVIDIA | 121.09 | Cloud |
| GB200 | v5.1 | NVIDIA | 84.94 | NeMo 25.09 |
| GB300 | v5.1 | NVIDIA | 64.61 | |
| GB300 | v6.0 | NVIDIA | 58.34 | nvfp4 recorded |

Source for all rows: ([1335, MLCommons, 2026](29_references.md#source-1335)); Llama 3.1 405B, 512 accelerators, grade E1. The closest like-with-like pair is H100 and GB200 in v5.0: 269.12 against 121.76 minutes, a ratio of 2.21. Across rounds the ratios grow and stop meaning one thing: H200 over GB200 is 2.80 and over GB300 3.68 in v5.1, and H100 in v5.0 over GB300 in v6.0 is 4.61, which mixes silicon, two years of software, a different precision and a different submitter. On the architecture question, the only same-benchmark, same-size entries from different families that I found are DeepSeek-V3 in v6.1: 8,192 GB300 at 1.53 minutes and 8,192 TPU7x at 1.70, 11% apart, both vendor-run, Google on a single interconnect slice, with no energy or cost attached. At eight accelerators on the 8B benchmark in v6.0, vendor-tuned, AMD MI355X took 86.84 to 92.83 minutes against 82.21 to 85.37 for B200, 5.6% to 8.7% longer, and 63.52 to 66.04 for GB300 ([1335, MLCommons, 2026](29_references.md#source-1335)).

## Training energy: a worked example and what is published (proposition 5)

### Worked example: the energy and time of a stated run on two generations

The run is the Llama 3.1 405B slice of MLPerf Training on 512 accelerators, H100 against GB200, both in v5.0. The times are E1. No audited energy exists for this benchmark, so the energy is built from vendor maxima and nominal figures (E3), which bound draw from above at their boundary. It is an estimate (E5), not a measurement, and the slice is not a full training run. The inputs are 700 W for the H100 SXM ([1355, NVIDIA, n.d.](29_references.md#source-1355)); 10.2 kW maximum for a DGX H100 node of eight GPUs, 1.275 kW per GPU, excluding switches and cooling ([1356, NVIDIA, n.d.](29_references.md#source-1356)); and about 120 kW for a GB200 NVL72 rack of 72 GPUs, 1.667 kW per GPU, including NVLink switch trays and Grace CPUs but not the liquid-cooling plant or scale-out network ([1359, NVIDIA, n.d.](29_references.md#source-1359)). As a measured anchor, the one audited 512-GPU H100 energy result, a GPT-3 run in v4.0, drew about 973 W per GPU at the system boundary ([1335, MLCommons, 2026](29_references.md#source-1335)).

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

The time is 2.2 times shorter on the newer part; the energy ratio depends on the boundary. Node maximum over rack nominal gives 1.69; the measured H100 anchor over rack nominal 1.29; accelerator-only H100 over the GB200 rack 0.93, which is not like with like, since the rack figure includes CPUs and a 72-GPU switch fabric. The energy ratio is smaller than the time ratio because a GB200 draws more per accelerator at the rack boundary (1.667 kW) than a DGX H100 at the node boundary (1.275 kW), a factor of 1.31, and 2.21 over 1.31 is 1.69. The submission is recorded as 128 nodes of four GPUs, described as eight NVL72 racks, but eight racks hold 576 GPU positions and the run used 512; the per-GPU row is therefore the attributed figure and the eight-rack row its upper bound.

Not comparable: the boundaries (a rack with its switch fabric against a node without one); facility overhead, absent from both; the software (NeMo 25.01 against 25.04); the precision, unrecorded; the submitter, in both cases the vendor; the task, since a slice that stops at a perplexity target is not the time or energy to train a model; and the scale, since 512 accelerators says nothing about other sizes. For scale, the H100 slice used 2,296 GPU-hours, 0.0074% of the 30.84 million that Meta reports for the whole 405B run on that GPU type ([1342, Meta, n.d.](29_references.md#source-1342)), about eight minutes of the full 16,384-GPU cluster. Appendix A has the longer script with the v5.1 and v6.0 rows.

### Training energy as published

No published figure covers the energy of Llama 3.1 405B. Meta's model card gives 39.3 million H100-80GB GPU-hours for the three sizes (30.84 million for the 405B), 11,390 t CO2eq location-based (8,930 t for the 405B), and describes its basis as peak power capacity per GPU adjusted for power usage efficiency; no PUE, grid factor or MWh appears (E4) ([1342, Meta, n.d.](29_references.md#source-1342)). The book's arithmetic gives 21.6 GWh at 700 W per GPU, 30.0 GWh at the measured 973 W anchor and 39.3 GWh at the node maximum of 1.275 kW, all before facility overhead (E5). Dividing by the 15.6 trillion tokens ([1312, Llama Team, 2024](29_references.md#source-1312)), and assuming all the card's GPU-hours belong to them, gives the training form of the token ledger: 141 trained tokens per second per GPU and 5.0 to 9.1 joules per trained token across the three boundaries. Scaling the 1,287 MWh that Patterson et al. estimate for GPT-3 ([1323, Patterson et al., 2021](29_references.md#source-1323)) by the FLOP ratio (121) and the FLOP/s per watt ratio of an H100 (400 TFLOP/s at 700 W) to a V100 (24.6 at 330 W), 7.7, gives about 20 GWh, the same order (E5).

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

The units differ (GPU-hours, MWh, tonnes of CO2e, dollars) and so do the boundaries: peak capacity with a PUE factor, TDP alone, measured node power with an assumed PUE, accelerator power with a stated PUE. The MWh figures are not comparable.

The AI Act does not fix the boundary. Annex XI, Section 1, point 2 requires providers of general-purpose AI models to document "(d) the computational resources used to train the model (e.g. number of floating point operations), training time, and other relevant details" and "(e) known or estimated energy consumption of the model", and allows energy to be estimated from the computational resources where it is unknown ([1350, European Union, 2024](29_references.md#source-1350)). Article 53(1)(a) makes this documentation available to the AI Office and national competent authorities upon request; the only public item is the summary of training content under Article 53(1)(d) ([1350, European Union, 2024](29_references.md#source-1350)). The Model Documentation Form of the Code of Practice asks for training time (a range for national authorities, wall-clock and hardware days for the AI Office), computation (order of magnitude, or two significant figures for the AI Office) and energy in MWh to two significant figures with a methodology, with "N/A" allowed where a compute or hardware provider has not supplied the information ([1353, European Commission, 2025](29_references.md#source-1353)). Its methodology field is written for the absence of a delegated act under Article 53(5), which I did not find; the information goes out only on request, under Article 78, and the Code is voluntary ([1352, Oliver & Bommasani, 2025](29_references.md#source-1352)). Until a method or standard sets the boundary, energy figures from different developers are a list of methods, not a ranking.

## The counter-position: training is a small share of lifetime compute (proposition 6)

At its best, the counter-position runs as follows. Google reported that machine learning, training and inference together, was 10% to 15% of its total energy in each of the three years before February 2022, split three fifths inference and two fifths training ([1324, Patterson, 2022](29_references.md#source-1324)). Meta's AI power capacity divided roughly 10:20:70 across experimentation, training and inference ([1325, Wu et al., 2022](29_references.md#source-1325)). Patterson et al. repeat, second-hand (E5), 2019 claims by NVIDIA and Amazon that 80% to 90% of machine learning workload is inference ([1323, Patterson et al., 2021](29_references.md#source-1323)). The Chinchilla authors argue that a large model's energy cost "is amortized through its usage for inference and fine-tuning" ([1302, Hoffmann et al., 2022](29_references.md#source-1302)). If so, the buyer's attention belongs to inference hardware, Chapter 14.

The evidence has three limits. First, the fleet figures predate the large language model serving boom and concern recommendation, search and translation; the Google blog states no boundary, and Meta's figure is capacity, not energy. Second, they set training against inference, while a developer of new models also spends on research around training. Epoch estimates that OpenAI's 2024 cloud compute cost about USD 5 billion for research and development against about USD 2 billion for inference (the page's wording; its press sources give USD 1.8 billion), a ratio of about 2.5 to 1 in the opposite direction, with the final GPT-4.5 run at about USD 386 million (90% interval USD 170 million to USD 890 million) ([1326, You, 2025](29_references.md#source-1326)). These derive from press reports that Epoch says "should not be considered completely reliable" and measure rental cost, not energy (E5). Third, the word "training" is unstable. Epoch finds final training runs were 9.6% of research and development compute spending at OpenAI in 2024, 22.6% at MiniMax and 12.3% at Z.ai, so the run the public sees is a minority of training-related compute ([1327, Denain & Wu, 2026](29_references.md#source-1327)); that note says nothing about the training-to-inference ratio.

Read together, the sources show that the share of training is not one number. It depends on the definition (the final run, or all research and experimental runs), the unit (energy, FLOP or money) and the year. I concede that for a deployed model in broad use inference is likely to dominate, though I found no measurement for a recent frontier model. The data do not show that a buyer's own training estate is small.

## Thresholds: what the AI Act counts and what 10^25 FLOP takes (proposition 7)

This section describes implications and is not legal advice; Chapter 22 owns the duties. The text is Regulation (EU) 2024/1689 (the AI Act) in the consolidated version of 27 July 2026, read through the Publications Office's Cellar service ([1367, European Union, 2026](29_references.md#source-1367)). Article 51(2) presumes a general-purpose AI model to have high impact capabilities when the cumulative computation used for its training, measured in floating point operations, is greater than 10^25. Article 51(3) empowers the Commission to amend that threshold by delegated act "in light of evolving technological developments, such as algorithmic improvements or increased hardware efficiency". Under Article 52(1) the provider notifies the Commission without delay and within two weeks after the requirement is met or it becomes known that it will be met, so the duty can arise before training ends; the guidelines say compute is planned and allocated in advance ([1368, European Commission, 2025](29_references.md#source-1368)).

The Commission's guidelines C(2025) 7719 of 19 November 2025 supply the counting rules ([1368, European Commission, 2025](29_references.md#source-1368)). An indicative criterion for a general-purpose AI model is training compute above 10^23 FLOP with the ability to generate language, text-to-image or text-to-video; it is indicative and not a legal threshold. Cumulative training compute covers pre-training, synthetic data generation (every sample, discarded ones included), fine-tuning, and weight merging. Evaluation, red teaming, parent models in distillation, auxiliary models such as reward models and the recomputation of activations need not be counted. Any method is accepted within an overall error margin of 30%; two are named, hardware-based, C = N × L × H × U (units, seconds, peak FLOP/s, utilisation), and architecture-based, C ≈ 6PD for dense models. All operations count equally whatever the precision. The guidelines' examples reproduce: 370,000 H100-hours at 989 TFLOP/s and 50% give 6.6 × 10^23 FLOP, and 3.8 billion parameters on 3.3 trillion tokens give 7.5 × 10^22. A downstream modifier becomes a provider of a general-purpose AI model only if the modification changes generality, capabilities or systemic risk, for which the indicative criterion is modification compute above one third of the original's, or, if that is unknown, one third of 10^25 (3.3 × 10^24 FLOP) for a model with systemic risk and one third of 10^23 (3.3 × 10^22) otherwise.

On status: Regulation (EU) 2026/1744 (the Digital Omnibus on AI) was published on 24 July 2026 and entered into force three days later ([1366, European Union, 2026](29_references.md#source-1366)). On my reading of its Article 1 it amends neither Articles 51 to 55 and 101 nor Annexes XI to XIII, and Article 111(3) stands: providers of general-purpose AI models placed on the market before 2 August 2025 must comply by 2 August 2027 (*expected*, a decided instrument) ([1367, European Union, 2026](29_references.md#source-1367)). I found no delegated act amending the 10^25 figure, though I could not query the Commission's register; the guidelines call the threshold "currently" 10^25 ([1368, European Commission, 2025](29_references.md#source-1368)). Article 52(6) obliges the Commission to publish a list of models with systemic risk, and I found none; the list of Code of Practice signatories is a different list and does not say which models exceed the threshold ([1371, European Commission, 2026](29_references.md#source-1371)). A revision is possible, since Article 51(3) names hardware efficiency as a reason; no draft or date has been found, so any date is *speculation*. For comparison, the United States' Executive Order 14110 set interim reporting conditions at 10^26 operations and is listed as rescinded on 20 January 2025; I do not state a current US threshold ([1390, Biden, 2023](29_references.md#source-1390)), ([1391, Trump, 2025](29_references.md#source-1391)).

The table gives what 10^25 FLOP takes on stated chips: chip-hours are 10^25 / (peak × MFU) (E5), at the dense BF16 peak, the machine used whole by one job without failures, which no allocation permits.

| Chip and dense BF16 peak | Chip-hours at MFU 0.3, 0.4, 0.5 | Days at MFU 0.4 on a stated machine |
|---|---|---|
| A100, 312 TFLOP/s ([1387, NVIDIA, 2021](29_references.md#source-1387)) | 29.7M, 22.3M, 17.8M | Leonardo, 13,824 A100: 67 days. Berzelius Ampere, 752 A100: 1,233 days (3.4 years) |
| H100, 989 TFLOP/s ([1368, European Commission, 2025](29_references.md#source-1368)) | 9.4M, 7.0M, 5.6M | 16,384 H100, the Llama 3 scale: 17.9 days. 512 H100, the MLPerf size: 571 days (1.6 years) |
| GH200, 990 TFLOP/s ([1389, NVIDIA, 2025](29_references.md#source-1389)) | 9.4M, 7.0M, 5.6M | JUPITER, about 24,000: 12.2 days. Arrhenius, 1,528: 191 days |

At equal utilisation the H100 needs 3.2 times fewer chip-hours than the A100 (989 over 312). By the same arithmetic Llama 3 405B, at 3.8 × 10^25 FLOP, is 3.8 times the presumption, and DeepSeek-V3 on the 6ND derivation, at 3.3 × 10^24, a third of it (E5). A count of Epoch's published files, made for this book, finds about 25 models with a stated or estimated training compute of at least 10^25 FLOP and 4 at or above 10^26; the files differ (23 to 26) (E5) ([1361, Epoch AI, 2026](29_references.md#source-1361)). How many were notified is not public.

## Who in Europe can train what, and how large the clusters are (proposition 8)

### The largest clusters, as reported

The reports on cluster size differ in grade, scope and tense, and the sizes of single runs are mostly not public.

| Report | Statement | Grade and limit |
|---|---|---|
| Meta, 12 March 2024 ([1363, Lee et al., 2024](29_references.md#source-1363)) | Two clusters of 24,576 H100 (RoCE and InfiniBand, 400 Gbps endpoints) used for Llama 3, which trained on up to 16K GPUs; a target of 350,000 H100 by end of 2024 | E4. The 350,000 was a target |
| MLPerf Training v6.1 ([1332, MLCommons, 2026](29_references.md#source-1332)) | Largest Closed systems 10,240 GPUs and 8,192 TPU7x | E1. What submitters chose to enter |
| Amazon, Project Rainier ([1364, Amazon, 2025](29_references.md#source-1364)) | "Nearly half a million Trainium2 chips" in use; Anthropic expected on more than a million by end of 2025 across training and inference | E4. "One of the world's largest" is marketing wording; the million spans sites and purposes |
| Microsoft, Fairwater ([1365, Guthrie, 2025](29_references.md#source-1365)) | A flat network over hundreds of thousands of GPUs, 72-GPU racks; "will deliver 10X the performance of the world's fastest supercomputer today" | E4. Announced, future tense; no benchmark, precision, MW or date |
| Epoch AI, 4 December 2026 ([1360, Epoch AI, 2026](29_references.md#source-1360)) | Estimated IT power: Colossus 2 about 1,246 MW, New Carlisle about 1,037 MW, Stargate Abilene about 824 MW; planned end states of 2,263 MW (2028) and 2,064 MW (2029) | E5. By Epoch's account within a factor of 1.4 of the truth in about 80% of cases; capacity, not a run; revised between updates |

A cluster is not a run: Meta trained on up to 16K of 24,576 GPUs, and Epoch notes that facilities run many workloads in parallel. Vendor wording cannot be tested, and Epoch's estimates move between updates. Epoch and EPRI report that the power of the largest frontier training runs has grown about 2.2 times a year and exceeds 100 MW, and forecast 4 to 16 GW in 2030, which the authors call not certain because supply is not modelled (*expected*, on a stated trend) ([1362, You & Owen, 2025](29_references.md#source-1362)). What bears on T0 is the unit: the largest training facilities are reported in megawatts, at grade E5.

### European systems, AI Factories and Gigafactories

HPL is a double-precision benchmark. JUPITER's 1.000 exaflop/s on the TOP500 is FP64 and is not AI throughput: the GH200's dense BF16 peak is 14.8 times its FP64 tensor peak (990 against 67 TFLOP/s) ([1383, TOP500, 2026](29_references.md#source-1383)), ([1389, NVIDIA, 2025](29_references.md#source-1389)). The AI Act counts FLOP whatever the precision, so the low-precision peak is the relevant figure. The TOP500 is also voluntary, and a system's absence is not the absence of capacity.

| System | Operator and site | Accelerators | TOP500, November 2026 (HPL, FP64) | Status and access |
|---|---|---|---|---|
| JUPITER Booster | Jülich, Germany | About 24,000 GH200 (EuroHPC statement) | No. 5, 1,000.00 PFLOP/s | Operating; cornerstone of the JUPITER AI Factory ([1376, EuroHPC JU, 2025](29_references.md#source-1376)) |
| LUMI | CSC, Finland | AMD MI250X | No. 11, 379.70 | LUMI-G unavailable for new Large Scale allocations |
| Leonardo | CINECA, Italy | 13,824 A100 | No. 13, 241.20 | Booster unavailable for new Large Scale allocations |
| MareNostrum 5 ACC | BSC, Spain | H100 64 GB | No. 18, 175.30 | Largest stated allocation 4,644,864 GPU-hours; a GB200-based partition is described, not shown installed |
| Arrhenius | NAISS, Linköping | 1,528 GH200 | No. 45, 66.82 | Inaugurated 8 September 2026; shared by EuroHPC and NAISS in proportion to investment ([1377, EuroHPC JU, 2026](29_references.md#source-1377)) |
| Berzelius | NSC, Linköping | 752 A100 and 128 H200 (94 × 8, 16 × 8) | Not among the ranks read | Allocated by NSC through SUPR to Swedish academic researchers ([1385, NSC, 2026](29_references.md#source-1385)) |
| Sweden AI Factory | NAISS and RISE | Not specified | Not listed | Contract with Bull signed 21 April 2026, EUR 29.76 million; installation "will start in 2026"; not shown operating ([1378, EuroHPC JU, 2026](29_references.md#source-1378)) |
| Alice Recoque | TGCC, France | AMD "MI430x", announced | Not in ranks 1 to 300 | Announced |

Accelerators and status are EuroHPC's statements (E4) ([1375, EuroHPC JU, 2026](29_references.md#source-1375)); ranks and Rmax are TOP500 entries (E1) ([1384, TOP500, 2026](29_references.md#source-1384)); LUMI's chip count was not found. The smaller EuroHPC systems are mostly of the A100 generation: MeluXina, Karolina, Vega and Deucalion use A100, and Discoverer has 32 H200. Other European accelerator systems on the list are not EuroHPC's, among them Eni HPC7 (MI300A, No. 6), Alps in Switzerland (GH200, No. 10), Isambard-AI phase 2 in the United Kingdom (GH200, No. 15), Nebius ISEG2 in the Netherlands (H200, No. 17) and DeepL Mercury in Sweden (No. 106). I found no primary document on the training capacity of the European regions of the large clouds or of a European commercial lab, so this chapter does not say how much commercial capacity exists in the Union. Every accelerator in the systems read is by NVIDIA or AMD; that is an observation about these sources, not a market share, and it bears on T5 as a dependency, not yet as an effect on delivery or cost.

**AI Factories.** EuroHPC states that 19 AI Factories and 13 antennas offer free, customised support to small and medium-sized enterprises and start-ups, and that most older systems integrate AI Factories with "AI-optimised" resources still to be added ([1379, EuroHPC JU, 2026](29_references.md#source-1379)). The access modes of AI for Industrial Innovation are Playground (SMEs and start-ups, one to three months), Fast Lane (up to 50,000 GPU-hours for at most three months, access within four working days) and Large Scale (more than 50,000 GPU-hours, three, six or twelve months, peer reviewed, approval within ten working days, cut-offs about twice a month). They are free for AI SMEs and pay-per-use for other industrial users; an AI for Science and Collaborative EU Projects mode is free for eligible public and private users ([1380, EuroHPC JU, 2026](29_references.md#source-1380)), ([1381, EuroHPC JU, 2026](29_references.md#source-1381)), ([1382, EuroHPC JU, 2026](29_references.md#source-1382)). These are the programme's own terms (E4). On 4 December 2026 the call pages marked Leonardo Booster and LUMI-G unavailable for new Large Scale allocations because of exceptionally high demand, and in Fast Lane MareNostrum 5 ACC, JUPITER Booster, Arrhenius GPU and MeluXina GPU. The call text gives 4,644,864 GPU-hours as the largest allocation per proposal on MareNostrum 5 ACC and 339,000 GPU-hours available a month; the ratio is 13.7 months, above the longest allocation of 12, and the text does not say whether the monthly figure is per proposal or per system.

The largest stated allocation delivers 6.6 × 10^24 FLOP at MFU 0.4 on H100-class chips, 66% of the presumption, and would need an MFU of 0.60 to reach 10^25; a Fast Lane request of 50,000 GPU-hours delivers 7.1 × 10^22, 0.7% of it (E5). Reaching 10^25 from public allocations takes several allocations, an FP8 recipe that raises achieved FLOP/s, or a private cluster.

**AI Gigafactories.** Council Regulation (EU) 2026/150 amends the EuroHPC regulation to define an AI gigafactory as a large-scale facility for the complete lifecycle of very large AI models; the Union contributes up to 17% of the capital expenditure of the computing infrastructure and the consortium carries the rest and all operating costs ([1372, Council of the European Union, 2026](29_references.md#source-1372)). Recital 6 states the scale as "at least, three to four times the number of the most advanced AI processors currently available in the most powerful AI factories", without quantifying the reference level; I found no processor count in the Regulation or on the call pages. The call opened on 30 July 2026, with deadlines of 30 December 2026 for Lot 2 and 4 February 2027 for Lot 1, both extended in November, and was open on 4 December 2026 ([1373, EuroHPC JU, 2026](29_references.md#source-1373)). The programme expects up to seven gigafactories in at least seven Member States, selection in early 2027, operations within 18 months of selection, more than EUR 20 billion in private investment, and public funds mostly from the next Multiannual Financial Framework (*expected*, programme statements, E4) ([1374, EuroHPC JU, 2026](29_references.md#source-1374)). None is selected or operating. The series treats sovereignty in *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)), compute held elsewhere in *AI Export Control*, Chapter 8 ([15, Nordqvist, 2026](29_references.md#source-15)), and the research base in *AI Solver*, Chapter 24 ([16, Nordqvist, 2026](29_references.md#source-16)).

## What this means for a buyer

These are the book's conclusions from the evidence above.

1. **Size before shopping.** Compute (6ND), model state (about 16 bytes per parameter) and the parallelism layout fix the accelerator-hours, the memory and the class of fabric. Question a quote that was not preceded by this sizing.
2. **Buy sustained utilisation, not peak.** Ask for MFU at the stated scale with its formula, denominator and precision, and plan at about 0.4. A figure above 0.5 is vendor-reported (E4) until you measure it.
3. **Put recovery in the specification.** For a cluster meant to run one job for weeks, ask for the checkpoint write time at your state size, the host memory and bandwidth for first-stage writes, the spare-node policy and the storage burst rate. The model in this chapter implies that a blocking cost of tens of seconds, not minutes, keeps effective time above 90% at 16,000 GPUs.
4. **Use MLPerf for what it is.** It is audited time to a quality target for a slice, with precision logged only from v6.1. Do not compare across rounds, and write measured energy at a stated boundary into the contract, since the benchmark rarely supplies it. The Model Documentation Form accepts "N/A" where the provider has not supplied the information, so the contract is where it is secured.
5. **Treat the thresholds as a planning input.** Below 10^23 FLOP they do not concern a run; from 10^23 to 10^25, documentation; above 10^25, notification. For most European organisations the working question is which allocation mode fits, and the availability notice of the day decides.
6. **Do not let lifetime-share statistics decide the estate.** Your own utilisation and plans decide it.

## Planning a run in practice

### Practical guide: checking whether a planned run needs a notification and which European allocation fits

**Purpose.** Before a run is planned in hardware, estimate its cumulative compute as the Commission's guidelines count it, compare it with the thresholds, and match the accelerator-hours to an access mode.

**Roles.** The training lead owns the plan. The hardware architect owns the two estimates and the peak figures. The AI Act compliance lead decides whether the organisation is a provider of a general-purpose AI model and owns any notification clock. The research-computing liaison or procurement lead owns the allocation request.

**Steps.**

1. Ask the compliance lead whether the organisation will be a provider of a general-purpose AI model for this run, by training from scratch or by a modification large enough to count (Chapter 22).
2. Estimate cumulative compute twice: architecture-based, 6 × parameters × tokens (activated parameters for a mixture of experts, marked as a derivation), and hardware-based, units × seconds × dense peak FLOP/s × planned utilisation. Include synthetic data generation, fine-tuning and weight merging; exclude evaluation, red teaming, reward models, distillation parents and activation recomputation.
3. Compare the two. If they differ by more than 30%, an input is wrong.
4. Compare the larger with the thresholds: 10^23, 10^25, and for a modification one third of the original's compute (3.3 × 10^22 if unknown). Treat an estimate from 7.7 × 10^24 (10^25 / 1.3) as potentially across the line.
5. If the estimate crosses or may cross 10^25, name the owner of the two-week notification under Article 52(1) and start the clock from the compute plan, not from the end of training.
6. Convert to accelerator-hours, C / (peak × utilisation × 3,600), add a restart overhead, and pick the mode: up to 50,000 GPU-hours, Fast Lane or local capacity; above it, Large Scale. Read the live availability notice of the target system and check your organisation type against each call's eligibility, which I have not established for a regional authority.
7. Commit the record (below) and re-estimate when parameters or tokens change, or when planned GPU-hours grow by a quarter.
8. Keep the Model Documentation Form fields ready: training time, hardware days, FLOP to two significant figures, and energy in MWh with method and boundary.

**Defaults to adapt.** Planned utilisation 0.4 (Llama 3 reports 0.38 to 0.43); a margin of 30%; an action band from 7.7 × 10^24; a restart overhead of 10% of GPU-hours at large scale (Llama 3's effective time above 90%), more where recovery is not automated; a re-estimate at each 25% growth. Adapt them to the cloud contract, which may fix the GPU-hours, and to the organisation's risk appetite.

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

**Definition of done.** The record is in version control; both estimates agree within 30%; the compliance lead has signed the role decision; the allocation mode and hours are chosen and availability checked on a stated date; where the estimate is at or above 7.7 × 10^24, a named owner holds the notification date; and the Model Documentation Form's compute and energy fields can be filled from the record. A checker that recomputes the estimates is in Appendix A.

### Across the usage modes

The table is the book's reading of how each mode reaches training hardware.

| Mode | Demand placed on training hardware | Where it is met |
|---|---|---|
| **Mode 0 Ambient AI** | None; the organisation uses models others trained | Through the provider's price and availability |
| **Mode 1 Conversational assistants** | None | As Mode 0 |
| **Mode 2 Embedded workplace assistants** | None | As Mode 0 |
| **Mode 3 Agentic work tools** | None directly; adaptation by the tool's provider | As Mode 0 |
| **Mode 4 Built AI applications** | Fine-tuning of small models and embedding models (W1 small, W4); about 8.4 × 10^19 FLOP, or 59 H100-hours at MFU 0.4, for 7 billion parameters on 2 billion tokens (illustrative, E5) | Rented or local GPUs; an allocation for heavier work |
| **Mode 5 Autonomous production agents** | As Mode 4, repeated if the organisation chooses to re-adapt a model as its operating data change | As Mode 4; the frequency is a decision, not a demand the mode sets |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions of this chapter, not facts of the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region fine-tunes small models occasionally and uses a national or EuroHPC allocation for its heaviest work, the simulation and model development of the Analytics and Optimisation Unit. The record above, HWD-NR-1301, is a fine-tuning run of an assumed 7-billion-parameter model on 2 billion tokens: 8.4 × 10^19 FLOP, 0.08% of the 10^23 indicative criterion and 0.25% of the 3.3 × 10^22 modification fallback, so the question closes on the arithmetic and needs no allocation. The harder question is the heavy work: above 50,000 GPU-hours it is a Large Scale request with peer review and a lead time. The sources do not settle the route for a regional authority: Berzelius is allocated to Swedish academic researchers, and the EuroHPC modes distinguish SMEs, other industrial users and eligible public users. Nordvik's research office works with a regional university, which may be the route; I found no rule that confirms it, so the allocation owner settles it before a plan assumes a system.

Hansa Mutual has a research cluster for training and fine-tuning (W1) and catastrophe-model workloads. The profile gives no size, so take the MLPerf example's: at 512 H100-class accelerators 10^25 FLOP would take about 571 days at MFU 0.4, so a cluster of that order is a fine-tuning and research resource, not a platform for crossing the presumption. The planning record is Nordvik's with one addition: it names where the run executes, because compute used by entities outside the Union sits in a separate arrangement subject to export-control review (*AI Export Control*, Chapter 8) ([15, Nordqvist, 2026](29_references.md#source-15)). The duties that follow from a notification are in Chapter 22.

## Summary

A training run's demands can be computed before any purchase: about 6 FLOP per parameter per token and about 16 bytes of model state per parameter, laid out over parallelism families that each load the fabric differently. Large runs reach 38% to 57% of peak arithmetic, in developer-run reports that differ in formula, denominator and precision. At 16,000 GPUs a run is interrupted every few hours, and effective time above 90% requires a blocking checkpoint cost of tens of seconds, which makes host-memory checkpointing and storage bandwidth hardware requirements. MLPerf Training is the one audited comparison, limited by its slices, its mixing of software year with silicon, its unrecorded precision before v6.1 and its near absence of energy. The worked example gives a time ratio of 2.21 between H100 and GB200 at 512 accelerators in one round (E1) and an energy ratio between 0.93 and 1.69, depending on the boundary (E5). Published training energy has no common boundary, and none exists for a 405-billion-parameter model.

For the thesis, the evidence is as follows. T0 is partly supported: a run at 40% of peak is not limited by **L1 Silicon** alone, and the failure and checkpoint data show time lost to faults, restarts and storage bandwidth, though no source decomposes the remainder across **L2 Memory** and **L3 Interconnect**. That the **binding constraint** is now **L4 Facility** and **L5 Energy** is open for training: it rests on E5 estimates of facility power, vendor announcements and one developer statement about power swings. T1 is open: audited evidence at scale exists almost only for NVIDIA parts, the one same-size comparison across families (TPU7x and GB300 at 8,192 chips, 11% apart) is vendor-run with no energy or cost, so fit has not been tested for **W1 Train** by independent measurement. T3 has thin support: the same 10^25 FLOP takes 3.2 times fewer chip-hours on an H100 than an A100, yet A100-generation systems remain in European public service five years after an A100 datasheet dated June 2021, and the AI Gigafactories are expected to operate 18 months after a selection that has not happened; installation dates of the older systems were not established. T5 is consistent and untested: every accelerator in the European systems read is from NVIDIA or AMD, but no effect on delivery or cost was measured.

For a European organisation the result is narrow. The 10^25 FLOP presumption of Article 51(2) is counted by a stated method and is weeks of the largest European machine used whole and years of a mid-range one; no single AI Factories allocation reaches it at planned utilisation. Most organisations will train small models, document the estimate and use an allocation for heavier work. Chapter 14 turns to the other side of the token ledger, inference, where the same chips are asked for prefill and decode and the unit is the generated token.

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
37. **Tschand et al. (2025).** *MLPerf Power.* HPCA 2025. ([1340, Tschand et al., 2025](29_references.md#source-1340))
38. **Meta (n.d.).** *Llama 3.1 model card.* ([1342, Meta, n.d.](29_references.md#source-1342))
39. **Meta (n.d.).** *Llama 4 model card.* ([1343, Meta, n.d.](29_references.md#source-1343))
40. **Luccioni et al. (2022).** *Estimating the Carbon Footprint of BLOOM, a 176B Parameter Language Model.* ([1344, Luccioni et al., 2022](29_references.md#source-1344))
41. **Groeneveld et al. (2024).** *OLMo: Accelerating the Science of Language Models.* ([1346, Groeneveld et al., 2024](29_references.md#source-1346))
42. **OpenAI (2025).** *gpt-oss-120b and gpt-oss-20b Model Card.* ([1348, OpenAI, 2025](29_references.md#source-1348))
43. **Mistral AI (2025).** *Our contribution to a global environmental standard for AI.* ([1349, Mistral AI, 2025](29_references.md#source-1349))
44. **European Union (2024).** *Regulation (EU) 2024/1689 (AI Act), Articles 51 and 53, Annex XI (consolidated version of 27 July 2026).* ([1350, European Union, 2024](29_references.md#source-1350))
45. **Oliver & Bommasani (2025).** *Code of Practice for General-Purpose AI Models: Transparency Chapter.* European Commission. ([1352, Oliver & Bommasani, 2025](29_references.md#source-1352))
46. **European Commission (2025).** *Model Documentation Form of the General-Purpose AI Code of Practice.* ([1353, European Commission, 2025](29_references.md#source-1353))
47. **European Commission (2025).** *Commission Guidelines on the scope of the obligations for providers of general-purpose AI models, C(2025) 7719 final.* ([1368, European Commission, 2025](29_references.md#source-1368))
48. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU.* ([1355, NVIDIA, n.d.](29_references.md#source-1355))
49. **NVIDIA (n.d.).** *Introduction to NVIDIA DGX H100/H200 Systems.* ([1356, NVIDIA, n.d.](29_references.md#source-1356))
50. **NVIDIA (n.d.).** *NVIDIA DGX GB200 User Guide: Hardware.* ([1359, NVIDIA, n.d.](29_references.md#source-1359))
51. **Epoch AI (2026).** *Largest AI data centers ranked by power capacity.* ([1360, Epoch AI, 2026](29_references.md#source-1360))
52. **Epoch AI (2026).** *Data on AI models.* ([1361, Epoch AI, 2026](29_references.md#source-1361))
53. **You & Owen (2025).** *How much power will frontier AI training demand in 2030?* Epoch AI. ([1362, You & Owen, 2025](29_references.md#source-1362))
54. **Lee et al. (2024).** *Building Meta's GenAI Infrastructure.* ([1363, Lee et al., 2024](29_references.md#source-1363))
55. **Amazon (2025).** *AWS activates Project Rainier.* ([1364, Amazon, 2025](29_references.md#source-1364))
56. **Guthrie (2025).** *Inside the world's most powerful AI datacenter.* Microsoft. ([1365, Guthrie, 2025](29_references.md#source-1365))
57. **European Union (2026).** *Regulation (EU) 2026/1744 (Digital Omnibus on AI).* ([1366, European Union, 2026](29_references.md#source-1366))
58. **European Union (2026).** *Regulation (EU) 2024/1689, consolidated version of 27 July 2026.* ([1367, European Union, 2026](29_references.md#source-1367))
59. **European Commission (2026).** *Signatories of the code of practice.* ([1371, European Commission, 2026](29_references.md#source-1371))
60. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 amending Regulation (EU) 2021/1173.* ([1372, Council of the European Union, 2026](29_references.md#source-1372))
61. **EuroHPC JU (2026).** *Call for tenders for AI Gigafactory Consortia.* ([1373, EuroHPC JU, 2026](29_references.md#source-1373))
62. **EuroHPC JU (2026).** *EuroHPC Joint Undertaking launches AI Gigafactories call.* ([1374, EuroHPC JU, 2026](29_references.md#source-1374))
63. **EuroHPC JU (2026).** *Our Supercomputers.* ([1375, EuroHPC JU, 2026](29_references.md#source-1375))
64. **EuroHPC JU (2025).** *JUPITER officially propels Europe into the exascale era.* ([1376, EuroHPC JU, 2025](29_references.md#source-1376))
65. **EuroHPC JU (2026).** *EuroHPC JU inaugurates Arrhenius.* ([1377, EuroHPC JU, 2026](29_references.md#source-1377))
66. **EuroHPC JU (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* ([1378, EuroHPC JU, 2026](29_references.md#source-1378))
67. **EuroHPC JU (2026).** *AI Factories.* ([1379, EuroHPC JU, 2026](29_references.md#source-1379))
68. **EuroHPC JU (2026).** *AI Factories Access Modes.* ([1380, EuroHPC JU, 2026](29_references.md#source-1380))
69. **EuroHPC JU (2026).** *Large Scale Access to AI factories.* ([1381, EuroHPC JU, 2026](29_references.md#source-1381))
70. **EuroHPC JU (2026).** *Fast Lane Access to AI factories.* ([1382, EuroHPC JU, 2026](29_references.md#source-1382))
71. **TOP500 (2026).** *TOP500 release, November 2026.* ([1383, TOP500, 2026](29_references.md#source-1383))
72. **TOP500 (2026).** *TOP500 List, November 2026.* ([1384, TOP500, 2026](29_references.md#source-1384))
73. **NSC (2026).** *Berzelius.* National Supercomputer Centre, Linköping University. ([1385, NSC, 2026](29_references.md#source-1385))
74. **NVIDIA (2021).** *NVIDIA A100 Tensor Core GPU datasheet.* ([1387, NVIDIA, 2021](29_references.md#source-1387))
75. **NVIDIA (2022).** *NVIDIA H100 Tensor Core GPU datasheet.* ([1388, NVIDIA, 2022](29_references.md#source-1388))
76. **NVIDIA (2025).** *NVIDIA GH200 Grace Hopper Superchip datasheet.* ([1389, NVIDIA, 2025](29_references.md#source-1389))
77. **Biden (2023).** *Executive Order 14110.* Federal Register. ([1390, Biden, 2023](29_references.md#source-1390))
78. **Trump (2025).** *Initial Rescissions of Harmful Executive Orders and Actions.* The White House. ([1391, Trump, 2025](29_references.md#source-1391))
79. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3. ([3, Nordqvist, 2026](29_references.md#source-3))
80. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15. ([15, Nordqvist, 2026](29_references.md#source-15))
81. **Nordqvist, G. (2026).** *AI Solver.* The Transformed Architecture, Book 16. ([16, Nordqvist, 2026](29_references.md#source-16))
