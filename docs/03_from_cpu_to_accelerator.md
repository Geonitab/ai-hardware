# From CPU to accelerator: how AI hardware came about {#from-cpu-to-accelerator}

This chapter tells the history of AI hardware as an argument about the end of free speedup, and it tests T0, the claim that the binding constraint moves. The binding constraint (Chapter 2) is the layer that limits a given system or generation now. The chapter follows it from L1 Silicon to L2 Memory and L3 Interconnect, and asks at each step whether a source says the limit moved or the book infers it. It ends in a dated timeline that Chapters 4 to 15 use and do not repeat. The token ledger (method in Chapter 2, record in Chapter 15) is the destination: a history of peak figures cannot say what a token costs, but it can say when each figure was true. T5, the claim that dependency is an architectural risk, is tested lightly, in the section on Europe.

> *Research question:* Why did AI computing move from general-purpose processors to specialised parallel hardware, in what order did the generations relieve one limit and expose the next, and how much of that progress is owed to hardware rather than to algorithms and data?
>
> *Answer in brief:* Free speedup ended between about 2004 and 2012, depending on what is measured, and power replaced transistor count as the limit. A GPU programmable in C since 2006 and 2007 was ready when deep learning needed arithmetic. Where the sources name the next limit after arithmetic, it is memory; the fabric entered the chip design with TPU pods; that the facility and the energy supply bind next is the book's reading, tested in Part V. Hardware is necessary but not the only cause of progress. Europe's strength is in lithography tools, not in AI-accelerator volume.

![The history of AI hardware as a sequence of relieved and exposed limits](images/diagram_03_from_cpu_to_accelerator.png)

*Figure 3.1: From the end of Dennard scaling to the token ledger; L1 to L3 follow the sources where they speak, and L4 and L5 are the book's reading.*

## The argument in brief

Each proposition is supported in the section that follows it in order and traceable to the claims ledger of Chapter 3.

1. Free speedup ended between about 2004 and 2012, and power, not transistor count, became the limit on single-thread performance.
2. Parallelism and then specialisation followed, because moving data and decoding instructions cost far more energy than arithmetic.
3. A programmable GPU was ready when deep learning needed arithmetic, and AlexNet in 2012 is a hardware event because its authors named the next limit, memory.
4. From 2015 each generation relieved one limit and exposed another, in the order L1, L2, L3. The sources say so for the step to memory, and the later steps are the book's reading.
5. Scaling laws made compute the unit of progress, ChatGPT turned that into a demand shock visible in company filings, and compute became a quantity in EU law.
6. The history is not hardware-driven alone, though the best decomposition available gives compute the larger share in language modelling.
7. Europe's strengths lie upstream, in lithography tools; no source shows European accelerator volume, and the IP strength is British-registered and Japanese-controlled.

## Dennard scaling and its end

Dennard and colleagues stated the scaling rules for the MOSFET in 1974. With a dimensionless factor K, dimensions, voltage, current and circuit delay fall by 1/K, power per circuit falls by 1/K^2, and power density is unchanged ([301, Dennard et al., 1974](29_references.md#source-301)). The paper draws the consequence for heat: because area falls by K^2, "even if many more circuits are placed on a given integrated circuit chip, the cooling problem is essentially unchanged" ([301, Dennard et al., 1974](29_references.md#source-301)). "Free" is the book's gloss, not the paper's. The same paper notes that the response time of a long line is unchanged by scaling, so long signal paths cannot use faster devices, a statement about the micron-scale lines of 1974 ([301, Dennard et al., 1974](29_references.md#source-301)).

Dennard scaling is distinct from Moore's law. In 1965 Moore stated that complexity for minimum component cost had risen by roughly a factor of two per year ([303, Moore, 1965](29_references.md#source-303)); in 1975 he revised the forecast to a doubling every two years by the end of the decade ([304, Moore, 1975](29_references.md#source-304)). Both concern components per circuit, not speed or power, and the 18 months often attributed to him appears in neither paper.

Bohr, a process-technology leader at Intel, explained why the rules stopped. The 1974 work "ignored the impact of transistor sub-threshold leakage on overall chip power"; after 30 years of scaling, subthreshold leakage had risen from below 10^-10 to above 10^-7 amperes per micrometre (the source prints the lower unit as "amps/mm"; the book reads it as per micrometre), so threshold voltage and with it operating voltage were hard to scale further, and the gate oxide had reached 1.2 nm in Intel's 65 nm generation ([302, Bohr, 2007](29_references.md#source-302)). His conclusion is balanced: the letter of Dennard's law could no longer be followed, and its spirit was alive in transistor research ([302, Bohr, 2007](29_references.md#source-302)). The text is a society-newsletter retrospective by a party with an interest in continued scaling, using Intel's 2007 process data.

The end has more than one date, because the sources measure different things.

| Source | Where the break is placed | What is measured | Grade |
|---|---|---|---|
| Bohr ([302, Bohr, 2007](29_references.md#source-302)) | The letter of the law could no longer be followed in 2007 | Device physics: leakage and voltage on Intel processes | E2 (editorial) |
| Hennessy and Patterson ([305, Hennessy & J.L. and Patterson, 2019](29_references.md#source-305)) | Slowed significantly in 2007, almost nothing by 2012 | Power per mm^2 of Intel processors (their Figure 3) | E2 |
| Thompson and Spanuth ([310, Thompson & N.C. and Spanuth, 2018](29_references.md#source-310)) | 2004 to 2005 | Quality-adjusted performance per dollar of processors, from US Bureau of Labor Statistics data: 48 percent a year in 2000 to 2004, under 10 percent a year from 2008 | E5 (working paper) |



The three are not in conflict: a price index, the power density of processors and the physics of a transistor are different series, and the chapter does not combine them. It uses "2004 to 2012" for the end and attributes each date to its measure.

## The end of the free lunch: multicore and domain-specific architecture

Hennessy and Patterson set the size of the change. Their Figure 6, single-program integer performance (SPECint, relative to the VAX-11/780), prints four eras: RISC, 52 percent a year; the end of Dennard scaling and multicore, 23 percent; Amdahl's law, 12 percent; and "End of the Line", 3 percent a year ([305, Hennessy & J.L. and Patterson, 2019](29_references.md#source-305)). Read the last with its scope: about 3 percent a year in the most recent period of the figure, which runs to about 2018, for a single-thread integer benchmark, not for throughput, floating point or parallel workloads. The authors expected the roughly 15-fold gap between Moore's law and Intel's transistor counts in 2018 to grow (an *expected* statement, made in 2018), and infer that with Dennard scaling gone the limit is thermal design power, and that "inefficiency limits improvement in performance to only a few percent per year" ([305, Hennessy & J.L. and Patterson, 2019](29_references.md#source-305)).

Multicore was the response from 2005, and it met a limit of its own. Esmaeilzadeh and colleagues projected in 2011, from a model fed with measurements of more than 150 processors, that at 22 nm 21 percent of a fixed-size chip must be powered off and at 8 nm more than 50 percent, leaving "a nearly 24-fold gap from a target of doubled performance per generation" through 2024 ([307, Esmaeilzadeh et al., 2011](29_references.md#source-307)). It is a projection under ITRS assumptions, not a record of later nodes.

The argument for specialisation rests on circuit-level energy. At 45 nm Horowitz puts a DRAM access at 1 to 2 nJ against about 10 pJ for a functional operation, "a couple of orders-of-magnitude", and a programmable processor at 70 pJ per instruction against a few pJ for the operation ([308, Horowitz, 2014](29_references.md#source-308)). Dally, Turakhia and Han put the energy to fetch and interpret an instruction at 10 to 4,000 times that of a simple add, and conclude that domain-specific accelerators are "one of the few remaining ways" to improve performance and efficiency now that Moore's law has ended ([309, Dally et al., 2020](29_references.md#source-309)). The two are not independent, and their boundary is the circuit, not the board. Two of the sources come from builders of accelerators: Dally works at NVIDIA, and Patterson co-authored the TPU papers cited below.

Thompson and Spanuth add the risk: specialisation may fragment computing into a "fast lane" of applications with customised chips and a "slow lane" stuck on general-purpose chips whose progress fades ([310, Thompson & N.C. and Spanuth, 2018](29_references.md#source-310)). It is an E5 working paper and an argument, not a measurement, and it matters to T5 because it names who is left behind.

## The GPU: from graphics engine to general parallel engine

NVIDIA's Tesla architecture, "introduced in November 2006 in the GeForce 8800 GPU", unified the vertex and pixel processors into a massively multithreaded array programmable in C or through graphics APIs ([321, Lindholm et al., 2008](29_references.md#source-321)); the paper is peer reviewed and written by NVIDIA engineers. CUDA has two dates. NVIDIA says in a retrospective of November 2026 that it announced CUDA in November 2006 ([324, Murray, 2026](29_references.md#source-324)). Its archive lists CUDA Toolkit 1.0 as June 2007 ([323, NVIDIA, 2026](29_references.md#source-323)), and the Programming Guide 1.0 is dated 23 June 2007 ([322, NVIDIA, 2007](29_references.md#source-322)). The chapter writes: announced November 2006, first toolkit June 2007.

Raina, Madhavan and Ng report a GPU implementation of deep belief network learning up to 70 times faster than a dual-core CPU implementation for large models, cutting the time for a four-layer network with 100 million free parameters from several weeks to around a day, on a GTX 280 with 240 cores ([326, Raina et al., 2009](29_references.md#source-326)). "Up to" is a best case, the baseline is a dual-core CPU implementation of 2008 to 2009, and "several weeks" is the authors' estimate, not a measured run.

The hardware event of 2012 is AlexNet. Krizhevsky, Sutskever and Hinton trained a network of 60 million parameters and 650,000 neurons with "a very efficient GPU implementation", in five to six days on two NVIDIA GTX 580 3 GB GPUs ([327, Krizhevsky et al., 2012](29_references.md#source-327)). In ILSVRC-2012 their entry reached a top-5 test error of 15.3 percent against 26.2 percent for the second-best; the figure is self-reported and, according to the paper's Section 6, is for an ensemble with fine-tuning from pre-training on a larger ImageNet release ([327, Krizhevsky et al., 2012](29_references.md#source-327)). Two statements make it a hardware event. The authors write that "the network's size is limited mainly by the amount of memory available on current GPUs and by the amount of training time that we are willing to tolerate", which is why it was spread across two GPUs; and they expected that results "can be improved simply by waiting for faster GPUs and bigger datasets" ([327, Krizhevsky et al., 2012](29_references.md#source-327)). The first says that arithmetic had been relieved enough to train a network of this size in days and that memory came next, in the source's own words. The second is the expectation that the counter-position below tests.

The software layer followed. The cuDNN authors noted in 2014 that no BLAS-like library existed for deep learning and that kernel work "must be repeated as new parallel processors emerge"; the library improved a standard Caffe model by 36 percent while reducing memory use ([328, Chetlur et al., 2014](29_references.md#source-328)). It is an arXiv report, and the baseline is not in its abstract. Chapter 12 develops the software cost.

## Tensor cores and mixed precision

NVIDIA announced the Tesla V100 on 10 May 2017 with 640 Tensor Cores and "120 teraflops of deep learning performance", without a ship date ([330, NVIDIA, 2017](29_references.md#source-330)). The white paper, version 1.1 of August 2017, gives 125 Tensor TFLOPS peak "based on GPU Boost clock", with FP16 inputs and FP32 accumulation, 16 GB of HBM2 at 900 GB/s and a 300 W TDP ([329, NVIDIA, 2017](29_references.md#source-329)). The chapter uses 125 and names the document. Both are specifications (E3), not results. NVIDIA's "up to 12x" over the P100's FP32 compares a peak at one precision with a peak at another, so it is not like for like ([329, NVIDIA, 2017](29_references.md#source-329)).

Micikevicius and colleagues showed that training with half-precision weights, activations and gradients, an FP32 master copy and loss scaling "nearly halves memory requirements and, on recent GPUs, speeds up arithmetic", without loss of accuracy in their experiments ([331, Micikevicius et al., 2018](29_references.md#source-331)). Their 2 to 6 times speedups on DeepBench operations are operation-level, not end-to-end. Precision is a hardware feature that changes memory as well as arithmetic, and Chapter 10 owns the ladder of formats.

The constraint relieved was 16-bit matrix-multiply throughput. The white paper pairs the peak with 900 GB/s and does not say that memory is next; that is the book's reading, and the worked example below puts the two on one scale.

## The first TPU: an inference chip

Google's first TPU has been deployed in its data centres "since 2015" to accelerate neural-network inference; the paper gives no month ([332, Jouppi et al., 2017](29_references.md#source-332)). Its matrix unit has 65,536 8-bit multiply-accumulate units, a peak of 92 TeraOps per second and 28 MiB of on-chip memory; the off-chip Weight Memory is 8 GiB of DDR3 at 34 GB/s, and the die is 28 nm with a TDP of 75 W ([332, Jouppi et al., 2017](29_references.md#source-332)). The 92 TOPS is a peak of 8-bit integer operations: a specification (E3).

The origin was a demand projection. Voice search for three minutes a day would have required Google's data centres to double, and the chip was designed, verified, built and deployed in 15 months; training stayed on off-the-shelf GPUs ([332, Jouppi et al., 2017](29_references.md#source-332)).

On six production workloads, 95 percent of Google's inference demand, the TPU was on average about 15 to 30 times faster than its contemporary GPU or CPU (an NVIDIA K80 and an Intel Haswell), with TOPS per watt about 30 to 80 times higher ([332, Jouppi et al., 2017](29_references.md#source-332)). The paper is peer reviewed (E2), but it is a measurement by the chip's maker on its own workloads, against 2015 contemporaries and not later GPUs, with the K80 run without Boost mode, for inference only. It is not E1.

Four of the six applications were memory-bandwidth limited on the TPU; with the K80's GDDR5 memory the authors estimate it would be 30 to 50 times faster, a hypothetical revision ([332, Jouppi et al., 2017](29_references.md#source-332)). The specifications agree: 92 TOPS against 34 GB/s is a ridge point near 2,700 operations per byte (the book's arithmetic, E5; Chapter 2 defines the ridge point as peak arithmetic over memory bandwidth). After arithmetic, in the source's own words, the next limit was memory bandwidth.

## Training silicon: TPU v2, v3, bfloat16 and the A100

Google announced its second-generation TPU on 17 May 2017: devices of "up to 180 teraflops of floating-point performance" and a 64-device pod of up to 11.5 petaflops, offered through Google Cloud. Availability was "coming" and the precision basis is not stated ([333, Dean & J. and Hölzle, 2017](29_references.md#source-333)). The post says each device includes a custom high-speed network for pods, and from here the fabric is part of the chip design (L3). Google's later TPU v4 paper, peer reviewed (ISCA 2023) and by the vendor's engineers, states that v2 and v3 use a 2D torus, that v3 racks needed some optical wrap-around links, that on-ASIC embedding support was in v2, deployed in 2017, and that v4 has been "deployed since 2020"; it lists v3 with a 2018 date ([334, Jouppi et al., 2023](29_references.md#source-334)).

Google says it chose bfloat16, conceived at Google Brain, for Cloud TPUs "to improve hardware efficiency while maintaining the ability to train accurate deep learning models"; gains of 4 to 47 percent (geometric mean 13.9 percent) on reference models are relative to earlier Cloud TPU configurations, not to GPUs ([335, Wang & S. and Kanwar, 2019](29_references.md#source-335)). The source is a vendor blog of 23 August 2019 (E4).

The A100 is the next GPU step. NVIDIA's white paper lists dense peak rates per GPU of 156 TFLOPS for TF32, 312 for FP16 and BF16 and 624 TOPS for INT8, each doubled with 2:4 structured sparsity, which applies only to networks pruned to that pattern ([337, NVIDIA, 2020](29_references.md#source-337)). The chapter gives the dense figure first. The white paper also gives 40 GB of HBM2 at 1,555 GB/s, 73 percent more bandwidth than the V100 ([337, NVIDIA, 2020](29_references.md#source-337)). NVIDIA's press release of 14 May 2020 says the A100 "is in full production and shipping to customers worldwide" ([338, NVIDIA, 2020](29_references.md#source-338)), a vendor statement (E4) whose general-availability date was not independently verified.

## Scaling laws, large models and the demand shock

### Compute becomes the unit of progress

The Transformer's big model was trained on eight NVIDIA P100 GPUs in 3.5 days, at an estimated 2.3 × 10^19 FLOP (training time times GPUs times an assumed sustained 9.5 TFLOPS per P100) ([203, Vaswani et al., 2017](29_references.md#source-203)). GPT-3, three years later, is recorded at 3.14 × 10^23 FLOP (the authors' calculation). It was trained on V100 GPUs on "a high-bandwidth cluster provided by Microsoft", with model parallelism used "without running out of memory"; the paper gives no GPU count, duration or utilisation, so none is inferred ([339, Brown et al., 2020](29_references.md#source-339)). The ratio is about 14,000, an order of magnitude only, since the methods differ (E5). The paper's statement is about memory; that the network matters is the book's reading.

Kaplan and colleagues found that loss scales as a power law with model size, data and compute, over more than seven orders of magnitude in the abstract (six in the introduction) ([208, Kaplan et al., 2020](29_references.md#source-208)). Hoffmann and colleagues changed the allocation: model size and training tokens should be scaled equally, and Chinchilla, 70 billion parameters on 1.4 trillion tokens with the compute of Gopher, outperformed Gopher, GPT-3 and others ([209, Hoffmann et al., 2022](29_references.md#source-209)). Both are empirical fits recorded as preprints, and the optimum is for training cost only. The move from about 1.7 training tokens per parameter in GPT-3 to 20 in Chinchilla is a change of recipe, not of hardware (the book's arithmetic).

Epoch AI estimates that the training compute of notable models grew about 4.1 times a year (90 percent CI 3.7 to 4.6) from 2010 to May 2024 ([314, Sevilla & J. and Roldán, 2024](29_references.md#source-314)), and its dashboard, updated on 5 November 2026, gives 5 times a year for frontier language models since 2020, a doubling every 5.2 months ([315, Epoch AI, 2026](29_references.md#source-315)). Both are estimates (E5), and many of the compute figures behind them are estimated rather than reported. Epoch presents the trend as a baseline "absent new bottlenecks", an *expected* statement and not an observation.

### The demand shock in company filings

OpenAI introduced ChatGPT on 30 November 2022 as a free research preview ([366, OpenAI, 2022](29_references.md#source-366)); its chief executive posted on 5 December 2022 that it had crossed 1 million users ([367, Altman, 2022](29_references.md#source-367)), an undefined unit that is not comparable with later weekly-active-user claims. The hardware was already in design or build. NVIDIA announced the H100 on 22 March 2022, about eight months earlier ([368, NVIDIA, 2022](29_references.md#source-368)), and started shipping it in fiscal 2023, which ended on 29 January 2023 ([371, NVIDIA Corporation, 2023](29_references.md#source-371)); AWS made Trainium (Trn1) generally available seven weeks before the launch ([381, AWS, 2022](29_references.md#source-381)). On the dates alone the shock met an existing generation and cannot have caused it. What it changed is volume.

| NVIDIA fiscal year (ended) | Data Center revenue, USD million | Factor on prior year | Source, grade |
|---|---|---|---|
| 2023 (29 January 2023) | 15,005 | 1.4 (FY2022: 10,613) | ([371, NVIDIA Corporation, 2023](29_references.md#source-371)), E2 |
| 2024 (28 January 2024) | 47,525 | 3.2 | ([372, NVIDIA Corporation, 2025](29_references.md#source-372)), E2 |
| 2025 (26 January 2025) | 115,186 | 2.4 | ([372, NVIDIA Corporation, 2025](29_references.md#source-372)), E2 |
| 2026 (25 January 2026) | 193,737 (Compute 162,361; Networking 31,334) | 1.7 | ([373, NVIDIA Corporation, 2026](29_references.md#source-373)), E2 |
| Q3 of 2027 (13 weeks ended 25 October 2026) | about 107,600 | 1.21 on the previous quarter, 2.10 on a year earlier | ([375, NVIDIA, 2026](29_references.md#source-375)), E4 (company-reported, unaudited) |


NVIDIA's fiscal years end on the last Sunday in January, so fiscal 2026 is mostly calendar 2025 ([373, NVIDIA Corporation, 2026](29_references.md#source-373)). Data Center is NVIDIA's end-market line, Compute plus Networking: revenue, not units or tokens, with price and mix changing. Fiscal 2026 is 12.9 times fiscal 2023, and one quarter of fiscal 2027 is 2.3 times the whole of fiscal 2024 (the book's arithmetic). Blackwell architectures "represented the majority of our Data Center revenue" in fiscal 2026 ([373, NVIDIA Corporation, 2026](29_references.md#source-373)), after production shipments began in the fourth quarter of fiscal 2025 ([372, NVIDIA Corporation, 2025](29_references.md#source-372)). NVIDIA's outlook for the fourth quarter of fiscal 2027 is total revenue of USD 130.0 billion plus or minus 3 percent ([375, NVIDIA, 2026](29_references.md#source-375)), an *expected* company figure.

The split does not show a steady shift to the fabric. Networking grew 1.5 times against 2.6 times for Compute in fiscal 2025, and 2.4 times against 1.6 times in fiscal 2026 (the book's arithmetic, E5). Revenue is not a limit, so the series cannot test T0 alone; it is the evidence that does not straightforwardly support the L3 reading.

| Company | Measure and period | Latest figures as filed, USD billion | 2026, company expectation | Definition to note | Source |
|---|---|---|---|---|---|
| Alphabet | Capital expenditures, calendar year | 52.5 (2024); 91.4 (2025) | "Significantly increase" on 2025; no figure | Cash line for property and equipment; not AI-only | ([394, Alphabet Inc, 2026](29_references.md#source-394)) |
| Amazon | Cash capital expenditures, calendar year | 77.7 (2024); 128.3 (2025) | About 220; "meaningfully increase in 2027"; 172.2 in the nine months to 30 September 2026 (a result) | Cash, excludes finance leases; includes fulfilment network; not AI-only | ([395, Amazon, 2026](29_references.md#source-395)), ([399, Amazon, 2026](29_references.md#source-399)) |
| Meta | Capital expenditures including finance-lease principal, calendar year | 72.22 (2025) | 135 to 145 | Includes finance-lease principal (2.524 within the 72.22) | ([396, Meta, 2026](29_references.md#source-396)), ([398, Meta, 2026](29_references.md#source-398)) |
| Microsoft | Additions to property and equipment, fiscal year to 30 June | 44.477 (2024); 64.551 (2025); 115.948 (2026) | No figure in the filings read | Cash line; excludes assets under finance leases; June year end; not AI-only | ([397, Microsoft, 2026](29_references.md#source-397)) |


The capital expenditure figures are not like for like and are not added: two are cash lines, one includes finance-lease principal, one has a June year end, and none is AI-only. Within one company the growth is visible: Alphabet 1.7 times from 2024 to 2025, Amazon 1.7 times, Microsoft 1.8 times from fiscal 2025 to 2026. The 2026 figures are company expectations (*expected*): Amazon's roughly USD 220 billion would be 1.7 times its 2025 result, and Meta's range 1.9 to 2.0 times its 2025 figure (the book's arithmetic).

### Compute becomes a legal quantity

Article 51(2) of the AI Act, Regulation (EU) 2024/1689, presumes that a general-purpose AI model has high impact capabilities when the cumulative computation used for its training is greater than 10^25 floating point operations; Article 51(3) lets the Commission amend the figure by delegated act ([393, European Union, 2024](29_references.md#source-393)). The consolidated text of 27 July 2026 shows 10^25, and whether a delegated act has changed it since was not checked. The quantity of the scaling laws became a quantity in EU law, at about 32 times the GPT-3 estimate (the book's arithmetic). Chapters 13 and 22 take up the consequences.

## The counter-position: the story is hardware-driven

The strongest opposing view is that the history is read backwards from the chips. It has three parts. Hernandez and Brown measured a 44 times fall between 2012 and 2019 in the operations needed to train an ImageNet classifier to AlexNet-level accuracy, "algorithmic efficiency doubling every 16 months", against the 11 times that Moore's law "would only have yielded"; hardware and algorithmic gains "multiply and can be on a similar scale" ([311, Hernandez & D. and Brown, 2020](29_references.md#source-311)). Ho and colleagues estimate that the compute needed to reach a set performance in language-model pre-training halved about every 8 months (95 percent CI about 5 to 14 months), "substantially faster than hardware gains per Moore's Law", and put the transformer at the equivalent of 3 to 46 times compute at the time ([312, Ho et al., 2024](29_references.md#source-312)). Chinchilla shows a better recipe moving the frontier on a fixed budget.

Each part has limits. The 44 times is for one vision task, and the paper's footnote gives 30 times if AlexNet had trained for 62 rather than 90 epochs; the 11 times is a Moore's-law comparator, not a measured hardware gain ([311, Hernandez & D. and Brown, 2020](29_references.md#source-311)). The 8-month halving is measured on perplexity on two small benchmarks, Wikitext and Penn Treebank, in a preprint whose body gives a median of 8.4 months (95 percent CI 4.5 to 14.3). The same paper's decomposition goes the other way: "the increase in compute made an even larger contribution", 60 to 95 percent of the gains against 5 to 40 percent for algorithms ([312, Ho et al., 2024](29_references.md#source-312)). A halving time is also not a decomposition. Required compute falling 2.8 times a year (from 8 months, the book's arithmetic) and training compute rising 4 to 5 times a year (Epoch, E5) are different quantities, and the second reflects the number of chips and the money spent as well as the efficiency of each chip (the book's reading; the ledger does not separate them).

The book concedes what it can. In vision, algorithmic gains matched what Moore's law gave hardware, and in language modelling the algorithmic share is real, 5 to 40 percent in the best decomposition available. It does not concede the central point, because T0 is a claim about where the limit on capacity sat, not about what caused progress, and in the sources that name a limit it is a hardware one. What the counter-position changes is discipline: a generation's peak figure is not the cause of a model's quality, and Chapter 15 must not present it as one.

## A dated timeline of generations, 2012 to 2026

The table is the record that later chapters use and do not repeat. The year is the year of availability; where the source gives only an announcement the cell says "announced", and where only a vendor statement exists, "per the vendor". "Constraint relieved" and "next binding layer" follow the source where marked (s) and are the book's reading where marked (b). Specifications are held back for Chapters 4 and 5.

| Year and status | Event, with the one distinguishing fact | Constraint relieved | Next binding layer | Grade, source |
|---|---|---|---|---|
| 2012 | AlexNet trained in five to six days on two GTX 580 3 GB GPUs; top-5 error 15.3 percent against 26.2 percent (self-reported ensemble) | Arithmetic throughput (b) | L2 Memory (s: size limited by GPU memory) | E2, ([327, Krizhevsky et al., 2012](29_references.md#source-327)) |
| 2015 | First-generation TPU deployed in Google data centres "since 2015"; inference only; month not given | Energy and cost of 8-bit inference (b) | L2 Memory (s: four of six applications bandwidth-limited) | E2 paper; 92 TOPS is E3; ([332, Jouppi et al., 2017](29_references.md#source-332)) |
| 2017, announced 10 May | Tesla V100: 640 Tensor Cores; 120 teraflops (release), 125 Tensor TFLOPS peak (white paper v1.1); first delivery not verified | 16-bit matrix throughput (b) | L2 Memory (b) | E3, ([329, NVIDIA, 2017](29_references.md#source-329)), ([330, NVIDIA, 2017](29_references.md#source-330)) |
| 2017, announced 17 May | Cloud TPU (TPU v2): 180 teraflops per device, 64-device pod, custom pod network; availability "coming"; TPU v3 listed 2018 | Training scale (b) | L3 Interconnect (b) | E3, ([333, Dean & J. and Hölzle, 2017](29_references.md#source-333)), ([334, Jouppi et al., 2023](29_references.md#source-334)) |
| 2019-12-03 | AWS Inferentia (Inf1) instances generally available | Not assessed | Not assessed | E4, ([380, AWS, 2019](29_references.md#source-380)) |
| 2020, shipping per the vendor 14 May | A100: dense FP16 or BF16 312 TFLOPS (624 with sparsity); 40 GB at 1,555 GB/s; seven-way partitioning | 16-bit and TF32 throughput, utilisation (b) | L2 Memory (b: ridge point rises) | E3 specification; E4 shipping; ([337, NVIDIA, 2020](29_references.md#source-337)), ([338, NVIDIA, 2020](29_references.md#source-338)) |
| 2020 | GPT-3 trained on V100s in a "high-bandwidth cluster" with model parallelism; 3.14 × 10^23 FLOP (authors' calculation); TPU v4 "deployed since 2020" | Aggregate memory and compute through parallelism (s) | L2 Memory (s); L3 Interconnect (b) | E2 (E5 for FLOP), ([339, Brown et al., 2020](29_references.md#source-339)), ([334, Jouppi et al., 2023](29_references.md#source-334)) |
| 2022, announced 22 March | H100 (Hopper); shipping started in NVIDIA fiscal 2023 (to 29 January 2023) | Not assessed | Not assessed | E3, E2, ([368, NVIDIA, 2022](29_references.md#source-368)), ([371, NVIDIA Corporation, 2023](29_references.md#source-371)) |
| 2022-10-10 | AWS Trainium (Trn1) generally available | Not assessed | Not assessed | E4, ([381, AWS, 2022](29_references.md#source-381)) |
| 2022-11-30 | ChatGPT research preview (a demand event, not a hardware one) | Not applicable | Not applicable | E4, ([366, OpenAI, 2022](29_references.md#source-366)) |
| 2023, announced 13 November | H200 announced as the first GPU with HBM3e (NVIDIA's claim), shipping "expected" in the second quarter of 2024; at CoreWeave by 28 August 2024 per NVIDIA | Memory capacity and bandwidth (b) | L3 Interconnect (b) | E3, E4, ([369, NVIDIA, 2023](29_references.md#source-369)), ([374, NVIDIA, 2024](29_references.md#source-374)) |
| 2023, November and December | TPU v5e generally available 9 November; TPU v5p announced 6 December; AMD MI300X "availability" announced 6 December; Microsoft Maia 100 announced 15 November | Not assessed | Not assessed | E4, E3, ([377, Vahdat & A. and Lohmeyer, 2023](29_references.md#source-377)), ([378, Vahdat & A. and Lohmeyer, 2023](29_references.md#source-378)), ([388, AMD, 2023](29_references.md#source-388)), ([384, Khan, 2023](29_references.md#source-384)) |
| 2024, announced 18 March; production shipments in Q4 of NVIDIA fiscal 2025 (to 26 January 2025) | Blackwell; GB200 NVL72 described as a liquid-cooled rack-scale system of 72 GPUs and 36 CPUs on fifth-generation NVLink | The rack as the unit of scale-up (b) | L4 Facility (b; Part V) | E3 announcement; E2 filing; ([370, NVIDIA, 2024](29_references.md#source-370)), ([372, NVIDIA Corporation, 2025](29_references.md#source-372)) |
| 2024-04-10 | Meta says MTIA "has been deployed in our data centers and is now serving models in production" | Not assessed | Not assessed | E4, ([386, Meta, 2024](29_references.md#source-386)) |
| 2024-12 | AWS Trainium2 generally available 3 December; Trillium (TPU v6e) generally available, release note of 16 December | Not assessed | Not assessed | E4, E3, ([382, AWS, 2024](29_references.md#source-382)), ([379, Google Cloud, 2026](29_references.md#source-379)) |
| 2025 | Blackwell Ultra (GB300) production units shipping in Q2 of NVIDIA fiscal 2026 (to 27 July 2025); AMD MI350 Series unveiled 12 June; Ironwood (TPU7x) preview 24 November; AWS Trainium3 UltraServers generally available 2 December | Not assessed | Not assessed | E2, E4, E3, E4, ([373, NVIDIA Corporation, 2026](29_references.md#source-373)), ([389, AMD, 2025](29_references.md#source-389)), ([379, Google Cloud, 2026](29_references.md#source-379)), ([383, AWS, 2025](29_references.md#source-383)) |
| 2026 | Ironwood generally available 31 March (release note); Maia 200 "deployed" in Microsoft's US Central region (26 January); Meta MTIA 300 in production (11 March), MTIA 400, 450 and 500 *expected* by Meta | Not assessed | Not assessed | E3, E4, ([379, Google Cloud, 2026](29_references.md#source-379)), ([385, Microsoft, 2026](29_references.md#source-385)), ([387, Meta, 2026](29_references.md#source-387)) |
| 2026, quarter ended 25 October | Vera Rubin NVL72 shipping, per the vendor; AMD reports first Helios racks with MI450 running at named customers (3 November) | Not assessed | L4 Facility and L5 Energy (b; Part V) | E4, ([375, NVIDIA, 2026](29_references.md#source-375)), ([390, AMD, 2026](29_references.md#source-390)) |
| 2026, second half, *expected* | Intel Crescent Island customer sampling, expected by Intel; not confirmed by 2026-12-04 | Not assessed | Not assessed | E3, ([392, Intel, 2025](29_references.md#source-392)) |


The (s) marks are few. Three documents state a next limit after arithmetic, and each says memory: AlexNet, the first TPU and GPT-3. Every other entry in the last two columns is the book's reading, because vendor documents of 2023 to 2026 describe products and do not say what binds next.

### Worked example: growth rates, doubling times and ridge points

Inputs are published values with their grades in the comments; the outputs are the book's arithmetic (E5) and can be reproduced with the script.

```python
"""Chapter 3 worked example: rates, doubling times and ridge points.
Inputs are published values (grades in comments); outputs are the book's arithmetic (E5)."""
from math import log2

def doubling_years(rate):            # annual growth rate -> years to double
    return 1 / log2(1 + rate)

def factor_per_year(months):         # doubling or halving time in months -> factor per year
    return 2 ** (12 / months)

# Hennessy and Patterson 2019, Figure 6 (single-thread SPECint, E2): printed rate and doubling time
eras = {"RISC": (0.52, 1.5), "multicore": (0.23, 3.5), "Amdahl": (0.12, 6), "end of the line": (0.03, 20)}
for name, (rate, printed) in eras.items():
    print(f"{name:16s} implied doubling {doubling_years(rate):5.1f} y, printed {printed} y")

# Epoch AI (E5): growth of training compute as a factor per year -> doubling time in months
for label, f in {"notable models 2010 to 2024": 4.1, "frontier models since 2020": 5.0}.items():
    print(f"{label}: doubling every {12 / log2(f):.1f} months")

# Ho et al. 2024 (E2, preprint): required compute halves every 8 months (95% CI 5 to 14)
for m in (8, 5, 14):
    print(f"halving every {m:2d} months = {factor_per_year(m):.2f}x less compute per year")

# Ridge point = peak operations per second / memory bandwidth (specifications, E3, dense)
chips = {"TPU v1, 8-bit, 2015": (92e12, 34e9),
         "V100, FP16 tensor, 2017": (125e12, 900e9),
         "A100, FP16 dense, 2020": (312e12, 1555e9)}
for name, (ops, bw) in chips.items():
    print(f"{name:24s} ridge point {ops / bw:6.0f} operations per byte")
print("V100 to A100: peak x%.2f, bandwidth x%.2f" % (312 / 125, 1555 / 900))

# NVIDIA Data Center revenue, USD million, fiscal 2023 to 2026 (10-K filings, E2)
rev = [15005, 47525, 115186, 193737]
print("factors on prior year:", [round(b / a, 1) for a, b in zip(rev, rev[1:])],
      "FY2026 / FY2023: %.1f" % (rev[-1] / rev[0]))
```

Running it gives the following results.

| Quantity | Result | Reading |
|---|---|---|
| Hennessy and Patterson eras, implied doubling | 1.7, 3.3, 6.1 and 23.4 years against printed 1.5, 3.5, 6 and 20 | The printed labels are rounded: 2X per 20 years compounds to 3.5 percent a year, and 3 percent a year doubles in about 23 years. Use the printed percentage with its scope, and do not quote the other as a second finding |
| Epoch growth | Doubling every 5.9 months (4.1 times a year) and 5.2 months (5 times a year) | Matches the 5.2 months on the dashboard |
| Ho et al. halving | 2.83, 5.28 and 1.81 times less compute per year for 8, 5 and 14 months | The interval is wide: the central estimate and its bounds differ by a factor of three in annual terms |
| Ridge point | About 2,706 (TPU v1, 8-bit, to weight memory), 139 (V100) and 201 (A100, dense) operations per byte | Not comparable across rows: precision and memory differ |
| V100 to A100 | Peak arithmetic × 2.50, bandwidth × 1.73 | The ridge point rose by 44 percent in one generation |
| NVIDIA Data Center revenue | Factors 3.2, 2.4 and 1.7; fiscal 2026 is 12.9 times fiscal 2023 | Revenue, not units |

The


| Quantity | Result | Reading |
|---|---|---|
| Hennessy and Patterson eras, implied doubling | 1.7, 3.3, 6.1 and 23.4 years against printed 1.5, 3.5, 6 and 20 | The printed labels are rounded: 2X per 20 years compounds to 3.5 percent a year, and 3 percent a year doubles in about 23 years. Use the printed percentage with its scope |
| Epoch growth | Doubling every 5.9 months (4.1 times a year) and 5.2 months (5 times a year) | Agrees with the 5.2 months on the dashboard |
| Ho et al. halving | 2.83, 5.28 and 1.81 times less compute per year for 8, 5 and 14 months | The interval is wide: the bounds differ by a factor of three in annual terms |
| Ridge point | About 2,706 (first TPU, 8-bit, weight memory), 139 (V100) and 201 (A100, dense) operations per byte | Not comparable across rows: precision and memory differ |
| V100 to A100 | Peak arithmetic × 2.50, bandwidth × 1.73 | The ridge point rose by 44 percent in one generation |
| NVIDIA Data Center revenue | Factors 3.2, 2.4 and 1.7; fiscal 2026 is 12.9 times fiscal 2023 | Revenue, not units |

The V100 to A100 line is the specification-level form of the L1 to L2 step. For FP16 tensor operations at dense peak, arithmetic grew 2.5 times and bandwidth 1.7 times, so a kernel needed 44 percent more operations per byte moved from memory to reach the peak. With the sparsity figure the A100 ridge point would be 401, which is why the dense figure comes first. Chapter 2 computes ridge points of 247 to 315 operations per byte for four recent data-centre accelerators, 295 for the H100 among them; read with the 139 and 201 above, the ridge point rose over three generations and then held, an observation about peaks only. These are peaks (E3), not sustained rates; Chapter 2 gives the method and Chapter 14 the workloads.

### Practical guide: dating a hardware claim

**Purpose.** Fix the date at which a statement about a hardware generation was true, so that a comparison between generations, a purchase or a risk note rests on availability and not on announcement.

**Roles.** The architect owns the record, procurement supplies the contract dates, and a second person opens the primary source and signs the record.

**Steps.**

1. Name the object: product, generation, scope (chip, package, node or rack) and precision.
2. Find the primary document and record its type (specification, filing, vendor release, paper), its date and its evidence grade E1 to E5 (Chapter 2).
3. Record three dates separately: announced, first shipped or deployed, and generally available to a customer of your kind in your region. Write "not found" where the source gives none.
4. Record who states each date. A vendor retrospective written years later, such as the November 2026 post on the CUDA announcement of 2006, is not a contemporary document.
5. Convert a fiscal date to a period: NVIDIA's fiscal 2026 ended on 25 January 2026.
6. Give a peak figure with its precision, sparsity assumption and clock, dense figure first.
7. Label every statement about the future *expected* or *speculation* and name who makes it.
8. Set a re-check date. As a default, re-check a status statement at the earlier of 90 days and any purchase decision, and adapt the default to the procurement rules and the contract.

```yaml
# Illustrative claim-dating record, kept with the decision it supports
claim: "Vera Rubin NVL72 has begun shipping"
subject: {vendor: NVIDIA, product: "Vera Rubin NVL72", scope: rack}
as_of: 2026-12-04
dates:
  announced: "unveiled in fiscal 2026 per the 10-K (source 373); day not recorded"
  first_shipped: "quarter ended 2026-10-25, per the vendor"
  generally_available: "not verified; partners' own pages not opened"
source:
  id: 375
  type: vendor earnings release
  published: 2026-11-17
  grade: E4
status_statement: vendor-reported
future_statements:
  - text: "Production shipments in the second half of fiscal 2027"
    label: expected
    stated_by: "NVIDIA, 10-K (source 373)"
    note: "Superseded by the shipping statement above"
recheck_by: 2027-03-04
decision_use: "Not evidence of availability for a delivery date; the contract states one"
```


**Definition of done.** The record holds the three dates or "not found", a primary source with its grade, an as-of date and a re-check date; every future statement is labelled; and a second person has opened the source.

## Europe's position in the history

The sentence to test is that Europe's strengths lie upstream, in lithography tools and IP, and not in AI-accelerator volume.

### Upstream: tools and research

ASML states in its Annual Report 2025 that it "is currently the world's only manufacturer of EUV lithography systems" ([354, ASML Holding N.V, 2026](29_references.md#source-354)), a company statement (E4) and not a measure of market share. A report by the Semiconductor Industry Association and the Boston Consulting Group of May 2024 says one European company makes up 87 percent of the lithography market (E5; the market definition is not in the sentence) ([365, Varadarajan et al., 2024](29_references.md#source-365)). ASML recognised 48 EUV systems in 2025 against 44 in 2024, units recognised in revenue, not shipped ([354, ASML Holding N.V, 2026](29_references.md#source-354)). Its undated history page places the first prototype in 2010, high-volume manufacturing and the 100th EUV shipment in 2020, and a first higher-numerical-aperture (High NA) system in 2023 ([355, ASML (n.d.), n.d.](29_references.md#source-355)); ASML expects its EXE platform to support high-volume manufacturing from 2027 (*expected*, by ASML) ([354, ASML Holding N.V, 2026](29_references.md#source-354)).

The capability is a European cluster with one point of dependency: ASML says its output is limited by the capacity of Carl Zeiss SMT, its sole supplier of critical optics ([354, ASML Holding N.V, 2026](29_references.md#source-354)). Imec (founded in 1984, headquartered in Leuven ([357, imec (n.d.), n.d.](29_references.md#source-357))) and ASML opened a joint High NA lithography lab in Veldhoven on 3 June 2024 ([356, imec and ASML, 2024](29_references.md#source-356)). ASML names imec, CEA-Leti, Fraunhofer, TNO and ARCNL among its key research partners ([354, ASML Holding N.V, 2026](29_references.md#source-354)). The European Court of Auditors (ECA) describes the Union as holding "a key competitive advantage in producing equipment for advanced microchip manufacturing", with logic design led by the United States, and records that its share of global manufacturing capacity across all chip types fell to "just 9 %" in 2020 and that it had no manufacturing capability below 22 nm that year ([360, European Court of Auditors, 2025](29_references.md#source-360)). Which nodes in the timeline use EUV tools is not established here; Chapter 20 follows that chain.

### IP: Arm

The Acorn RISC Machine project grew out of Berkeley RISC research, and its first silicon was operational in April 1985 (25 April according to its designer Furber ([352, Furber, 2017](29_references.md#source-352)), 26 April according to an Arm blog ([349, Walshe, 2015](29_references.md#source-349))). Arm was founded as a company in November 1990 as Advanced RISC Machines Ltd, a joint venture of Acorn, Apple and VLSI Technology, on Arm's own account ([351, Arm Editorial Team, 2026](29_references.md#source-351)). SoftBank Group took it private in 2016, and its annual report for the year to 31 March 2026 gives registration in England and Wales, a head office in Cambridge and SoftBank's holding as about 86.4 percent on 21 May 2026 ([353, Arm Holdings plc, 2026](29_references.md#source-353)). The United Kingdom left the EU on 31 January 2020, so "European" has to be read as British-origin.

Arm's IP sits in the CPUs of AI systems: NVIDIA's Grace CPU Superchip, announced on 22 March 2022 ([343, NVIDIA, 2022](29_references.md#source-343)), has 144 Neoverse V2 cores ([344, NVIDIA (n.d.), n.d.](29_references.md#source-344)). Arm also reports that its Neoverse V series cores meet US and UK export-control thresholds and need licences for the PRC ([353, Arm Holdings plc, 2026](29_references.md#source-353)), a T5 observation: IP is itself under controls. *AI Export Control*, Chapter 6, covers what is controlled ([15, Nordqvist, 2026](29_references.md#source-15)).

### Policy: the Chips Act and the 20 percent target

Regulation (EU) 2023/1781, the Chips Act, sets two general objectives in Article 1: competitiveness and innovation capacity, and a better-functioning internal market through resilience and security of supply ([358, European Union, 2023](29_references.md#source-358)). Its "pillars" are the Commission's description, not words of the regulation ([346, European Commission, 2026](29_references.md#source-346)). Three features bear on the sentence. Article 13(1) includes among first-of-a-kind facilities those "for the production of equipment or key components for such equipment", so the instrument is built around the tool chain as well as fabs, and Articles 15 and 16 set criteria for recognition and public support with no capacity target. Article 5(a)(ii) names accelerators among supportable design activities, with no volume target. Article 3 funds the Initiative from Horizon Europe and the Digital Europe Programme for 2021 to 2027 with maximum indicative amounts of EUR 1.725 billion and EUR 1.575 billion (the English text writes them with a decimal comma) ([358, European Union, 2023](29_references.md#source-358)). The ECA records announced policy-driven investments of at least EUR 43 billion, only a small part of it the Commission's responsibility ([360, European Court of Auditors, 2025](29_references.md#source-360)).

The 20 percent figure is often attributed to the Chips Act. A scan of the regulation's Articles and recitals finds no such figure ([358, European Union, 2023](29_references.md#source-358)). It is in Decision (EU) 2022/2481, Article 4(2)(b): by 2030, production of cutting-edge semiconductors in the Union at least 20 percent of world production in value ([359, European Union, 2022](29_references.md#source-359)). The ECA reports that the Commission adopted it "as the overarching objective of the Chips Act", which would need roughly four times the production capacity, and concludes that the strategy "is very unlikely to be sufficient", with a Commission-contracted forecast of 11.7 percent in 2030 (an E5 forecast quoted by an E2 report) ([360, European Court of Auditors, 2025](29_references.md#source-360)). The measures differ: the Decision speaks of production in value, the ECA's conclusion of a "share in the global market value chain by revenue", and the ECA found that the 2020 baseline referred to the revenues of EU-headquartered companies, not to production. Chipmakers and member-state authorities see the target as "a goal to be aspired to rather than something they will realistically achieve" ([360, European Court of Auditors, 2025](29_references.md#source-360)). The Commission adopted a proposal for a Chips Act 2.0 on 3 June 2026, saying the Union "remains dependent on third countries in key areas such as advanced chip manufacturing or semiconductor design" ([347, European Commission, 2026](29_references.md#source-347)). The text was not opened, so whether it keeps the target is not known, and it is a proposal, not law. One disconfirming fact: on 24 to 25 July 2025, in a memo quoted by The Register, Intel's chief executive told staff that Intel would not move forward with planned projects in Germany and Poland ([348, The Register, 2025](29_references.md#source-348)) (press, E5).

### Compute programmes: AI Factories and gigafactories

Regulation (EU) 2024/1732 added AI factories to the EuroHPC Regulation, defining one as an entity providing an AI supercomputing service infrastructure of an AI-optimised supercomputer, an associated data centre, dedicated access and AI-oriented services ([361, Council of the European Union, 2024](29_references.md#source-361)); EuroHPC reported 19 selected sites on 10 October 2025 ([363, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-363)). Regulation (EU) 2026/150 of 16 January 2026 added AI gigafactories, large-scale facilities able to handle the lifecycle of very large AI models from development to large-scale inference ([362, Council of the European Union, 2026](29_references.md#source-362)). Status as of 2026-12-04: the call for tenders, launched on 30 July 2026 for up to seven gigafactories ([350, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-350)), is open; the Lot 1 deadline is 4 February 2027, the Lot 2 deadline "remains set on 30 December 2026" after an original 12 November 2026, and no consortium is selected ([364, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-364)). EuroHPC expects selection in early 2027 (*expected*). The deadlines have moved twice and should be checked again before use. Neither regulation contains a rule on the origin of processors, so they buy and host compute and do not create accelerator volume in Europe; which accelerators the selected sites use was not established.

### European processors and accelerator companies

SiPearl powered on its Rhea1 processor on 13 May 2026 and says general availability is scheduled for the end of 2026 (*expected*, by SiPearl). Rhea1 has 80 Arm Neoverse V1 cores, and the company calls it "the most complex server CPU ever designed in Europe", a claim attributed to SiPearl ([340, SiPearl, 2026](29_references.md#source-340)). The first samples went to Bull for the JUPITER cluster on 22 September 2026; the performance figures promised for the autumn had not been found by 2026-12-04, though the search was not exhaustive ([341, SiPearl, 2026](29_references.md#source-341)). Rhea1 is a CPU, not an AI accelerator, and Chapter 5 owns the detail. Graphcore, the British accelerator company, announced on 11 July 2024 that SoftBank Group had acquired it ([342, Graphcore, 2024](29_references.md#source-342)).

### The sentence tested

For the tools the evidence is company-stated and analyst-made (E4, E5) and agrees with the public auditor's description (E2): supported. For volume the evidence is an absence. No source in the ledger names a European entity with AI-accelerator volume, and the ECA places logic design in the United States; an absence in an evidence base assembled for this chapter is weaker than a measurement, and the chapter claims no more. For IP the sentence needs two qualifiers. Arm is British-registered and Japanese-controlled, and the Arm-based CPU of an AI system that the ledger records is NVIDIA's Grace, for which no volume figure was found. The tool chain is itself exposed to controls: the ECA writes that "the export of ASML's advanced equipment to China was restricted as the outcome of discussions between the US and the Netherlands" ([360, European Court of Auditors, 2025](29_references.md#source-360)). The verdict is *supported* for tools and for volume, *weakened* for IP as a European strength unless "European" is read as British-origin, and *open* on whether the Chips Act and the compute programmes will change the picture.

## What this means

This section holds the book's own conclusions from the evidence above.

T0 is supported where the sources speak. Three documents name the next limit after arithmetic, and each names memory: capacity in AlexNet (2012), bandwidth in the first TPU (a paper of 2017 on a chip deployed from 2015) and capacity in GPT-3 (2020). The specification arithmetic agrees: from the V100 to the A100 peak arithmetic rose 2.5 times and bandwidth 1.7 times. The step to L3 Interconnect rests on one sourced observation, that TPU pods come with a custom network, and on the book's reading of GPT-3's cluster. The step to L4 Facility and L5 Energy rests on the book's reading and on a vendor's description of a liquid-cooled rack as the unit. T0 is therefore supported at L1 to L2, partly supported at L3 and open at L4 and L5; Part V tests the last. The filings give one piece of counter-evidence: the Networking share of NVIDIA's Data Center revenue fell before it rose.

The history also shows what it cannot show. Every product figure in it is a peak or a company statement, so it does not show that each generation lowered the cost of a token at constant quality, which is the other half of T0. Chapter 15 holds that evidence. The rebound that *AI Environment*, Chapter 10 analyses, total demand growing against falling unit cost, is visible here only on the demand side, in revenue and capital expenditure ([14, Nordqvist, 2026](29_references.md#source-14)).

The record carries a buying lesson. NVIDIA's filings record four production steps, H100, Blackwell, Blackwell Ultra and Vera Rubin NVL72, between fiscal 2023 and the third quarter of fiscal 2027, a span of at most four years and nine months (the book's arithmetic from fiscal dating). That is data for T3, the claim that buildings are slower than chips, whose test is Chapter 17. It also means that a claim about a generation has a date, and the date has to be recorded before the claim is used. *Expected*, on the companies' own statements and Epoch's baseline, demand for compute continues to rise into 2027: Amazon expects capital expenditure to "meaningfully increase in 2027" ([399, Amazon, 2026](29_references.md#source-399)), and the other companies state increases for 2026. The book makes no forecast of its own here.

No European-designed accelerator appears in the timeline. A European buyer reaches the generations of the table through clouds, colocation and allocations, which is where the buying position of Part VI begins.

### Across the usage modes

The usage modes are those of *AI Governance*, Chapter 2 ([2, Nordqvist, 2026](29_references.md#source-2)). The readings below are the book's inferences, not findings of a source, and none is quantified in this chapter.

| Mode | What the demand shock meant (the book's reading) | Taken up in |
|---|---|---|
| Mode 0 Ambient AI | Mostly invisible to the user; the shock matters through shared inference capacity and, where the model runs on the device, through edge silicon (W5 Perceive at the edge) | Chapter 7 |
| Mode 1 Conversational assistants | The mode of the shock itself: a free research preview on 30 November 2022 (E4) made interactive inference at consumer scale the load that revenue and capital expenditure then followed | Chapter 14 |
| Mode 2 Embedded workplace assistants | Inference per employee, bought as a feature; the buyer sees a price per seat, not an accelerator | Chapters 15 and 21 |
| Mode 3 Agentic work tools | More model calls per task, so demand is counted in tokens rather than users | Chapter 14 |
| Mode 4 Built AI applications | The mode in which the organisation chooses the model and where it runs, and so meets the build, buy or rent decision of this book | Chapters 21 and 24 |
| Mode 5 Autonomous production agents | Continuous, unattended load that sets a utilisation floor and a latency tier | Chapters 14 and 23 |


### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region has no data centre of its own and runs most of its workloads on a regional shared-services platform and a public cloud contract; its heaviest work uses a national or EuroHPC allocation. The history gives its buying position three facts. First, its demand (W2 Prefill and W3 Decode at interactive latency, W4 Retrieve and embed, W5 Perceive at the edge in hospital imaging, and small W1 Train) is bought through channels that each have their own dates. The accelerator families of its cloud contract turn over on the cadence of the timeline, so a contract should name a generation and a delivery date, not a product line. Second, the AI Factories are one route to an allocation, but the regulations are silent on processors, so a request should ask which accelerators are installed and from when. Third, public procurement and data residency are its two constraints, and the practical guide above is the minimum they require: every hardware claim in a tender document carries a claim-dating record.

Hansa Mutual runs a hybrid: agents and assistants in a commercial cloud inside the Union, a fixed-size inference estate in German colocation, and a research cluster for training and catastrophe-model work. An estate in colocation is bought into one generation, and the filings show NVIDIA's data-centre production moving through four steps in under five years, so refresh is a planning input; its economics belong to Chapter 21. A vendor statement that the newest generation is shipping is E4 and not a delivery date for a colocation order. Compute used by entities outside the Union sits in a separate arrangement under export-control review. Both the host-CPU IP and the lithography tools are themselves subject to controls, so that review should include the origin of a chip's IP as well as of its silicon; *AI Export Control* and Chapter 20 cover the rest.

## Summary

The history of AI hardware is an argument about the end of free speedup. Dennard scaling kept power density constant as dimensions fell, and between about 2004 and 2012, depending on whether the measure is a price index, the power density of processors or the physics of a transistor, it ended. Single-thread integer performance growth in the Hennessy and Patterson figure fell from 52 to about 3 percent a year, and the energy of data movement and instruction overhead explained why specialisation paid. A GPU programmable in C since 2006 and 2007 was ready when deep learning needed arithmetic, and AlexNet, the tensor cores of the V100, the first TPU and the A100 each relieved L1 Silicon.

For T0 the chapter finds the claim supported where the sources speak, partly supported at L3 Interconnect and open at L4 Facility and L5 Energy. AlexNet, the first TPU and GPT-3 each name memory (L2 Memory) as the next limit, and the specification arithmetic from V100 to A100 agrees. The fabric entered the chip design with TPU pods; the facility and the energy are the book's reading and are tested in Part V. The sources give peaks and company statements, so the token ledger, the destination of the book, cannot yet say what each step did to the cost of a token. The counter-position is conceded in part: in vision, algorithmic gains matched Moore's law, and in language modelling they are 5 to 40 percent of the gains in the best decomposition available, with compute the larger share.

For T5 the Europe test finds the sentence supported for tools and for volume and weakened for IP. ASML states that it is the only manufacturer of EUV systems, the auditors find the Chips Act very unlikely to reach its own 20 percent target, no source names a European accelerator with volume, and Arm is British-registered and controlled by SoftBank. The AI Factories and the open gigafactory call are compute-purchasing programmes that say nothing on chip origin. Dependency sits upstream and in IP as well as in silicon, and the habit this chapter teaches, to record the date and status of every hardware claim, serves every later chapter. Chapter 4 turns to the GPU and gives the specifications behind the generations that this chapter only dated.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
3. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
4. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. and Polosukhin, I. (2017).** *Attention Is All You Need.* 31st Conference on Neural Information Processing Systems (NIPS 2017); arXiv:1706.03762 (v7, 2 August 2023). ([203, Vaswani et al., 2017](29_references.md#source-203))
5. **Kaplan, J., McCandlish, S. et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361 (v1, 23 January 2020). ([208, Kaplan et al., 2020](29_references.md#source-208))
6. **Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556 (v1, 29 March 2022). ([209, Hoffmann et al., 2022](29_references.md#source-209))
7. **Dennard, R.H., Gaensslen, F.H., Yu, H.-N., Rideout, V.L., Bassous, E. and LeBlanc, A.R. (1974).** *Design of ion-implanted MOSFET's with very small physical dimensions.* IEEE Journal of Solid-State Circuits, SC-9(5), pp. 256-268. ([301, Dennard et al., 1974](29_references.md#source-301))
8. **Bohr, M. (2007).** *A 30 year retrospective on Dennard's MOSFET scaling paper.* IEEE Solid-State Circuits Society Newsletter, 12(1), pp. 11-13. ([302, Bohr, 2007](29_references.md#source-302))
9. **Moore, G.E. (1965).** *Cramming more components onto integrated circuits.* Electronics, 19 April 1965, pp. 114-117; reprinted in Proceedings of the IEEE, 86(1), January 1998, pp. 82-85. ([303, Moore, 1965](29_references.md#source-303))
10. **Moore, G.E. (1975).** *Progress in digital integrated electronics.* Technical Digest, International Electron Devices Meeting, IEEE, 1975, pp. 11-13; reprinted in IEEE Solid-State Circuits Society Newsletter, 20(3), September 2006. ([304, Moore, 1975](29_references.md#source-304))
11. **Hennessy, J.L. and Patterson, D.A. (2019).** *A new golden age for computer architecture.* Communications of the ACM, 62(2), pp. 48-60. ([305, Hennessy & J.L. and Patterson, 2019](29_references.md#source-305))
12. **Esmaeilzadeh, H., Blem, E., St. Amant, R., Sankaralingam, K. and Burger, D. (2011).** *Dark silicon and the end of multicore scaling.* Proceedings of the 38th International Symposium on Computer Architecture (ISCA '11). ([307, Esmaeilzadeh et al., 2011](29_references.md#source-307))
13. **Horowitz, M. (2014).** *Computing's energy problem (and what we can do about it).* 2014 IEEE International Solid-State Circuits Conference (ISSCC), Digest of Technical Papers, Session 1 (Plenary), 1.1, pp. 10-14. ([308, Horowitz, 2014](29_references.md#source-308))
14. **Dally, W.J., Turakhia, Y. and Han, S. (2020).** *Domain-specific hardware accelerators.* Communications of the ACM, 63(7), pp. 48-57. ([309, Dally et al., 2020](29_references.md#source-309))
15. **Thompson, N.C. and Spanuth, S. (2018).** *The decline of computers as a general purpose technology: why deep learning and the end of Moore's law are fragmenting computing.* Working paper, MIT and RWTH Aachen, November 2018 (the version later published in Communications of the ACM, 64(3), 2021, was not opened). ([310, Thompson & N.C. and Spanuth, 2018](29_references.md#source-310))
16. **Hernandez, D. and Brown, T.B. (2020).** *Measuring the algorithmic efficiency of neural networks.* arXiv:2005.04305 [cs.LG], 8 May 2020. ([311, Hernandez & D. and Brown, 2020](29_references.md#source-311))
17. **Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z.C., Atkinson, D., Thompson, N. and Sevilla, J. (2024).** *Algorithmic progress in language models.* arXiv:2403.05812 [cs.CL], 9 March 2024. ([312, Ho et al., 2024](29_references.md#source-312))
18. **Sevilla, J. and Roldán, E. (2024).** *Training compute of frontier AI models grows by 4-5x per year.* Epoch AI, report of 28 May 2024. ([314, Sevilla & J. and Roldán, 2024](29_references.md#source-314))
19. **Epoch AI (2026).** *Trends in AI* (dashboard, page marked "Updated Nov. 5, 2026"). Epoch AI. ([315, Epoch AI, 2026](29_references.md#source-315))
20. **Lindholm, E., Nickolls, J., Oberman, S. and Montrym, J. (2008).** *NVIDIA Tesla: A Unified Graphics and Computing Architecture.* IEEE Micro, 28(2), pp. 39-55 (DOI 10.1109/MM.2008.31). ([321, Lindholm et al., 2008](29_references.md#source-321))
21. **NVIDIA (2007).** *NVIDIA CUDA Compute Unified Device Architecture: Programming Guide, Version 1.0 (23 June 2007).* NVIDIA Corporation. ([322, NVIDIA, 2007](29_references.md#source-322))
22. **NVIDIA (2026).** *CUDA Toolkit Archive.* NVIDIA Developer (page as of 2026-12-04, listing CUDA Toolkit 1.0 as June 2007). ([323, NVIDIA, 2026](29_references.md#source-323))
23. **Murray, B. (2026).** *CUDA at 20: How the Platform Transformed Scientific Computing.* NVIDIA Blog, 16 November 2026. ([324, Murray, 2026](29_references.md#source-324))
24. **Raina, R., Madhavan, A. and Ng, A. Y. (2009).** *Large-scale deep unsupervised learning using graphics processors.* Proceedings of the 26th International Conference on Machine Learning (ICML), Montreal, pp. 873-880. ([326, Raina et al., 2009](29_references.md#source-326))
25. **Krizhevsky, A., Sutskever, I. and Hinton, G. E. (2012).** *ImageNet Classification with Deep Convolutional Neural Networks.* Advances in Neural Information Processing Systems 25 (NIPS 2012). ([327, Krizhevsky et al., 2012](29_references.md#source-327))
26. **Chetlur, S., Woolley, C., Vandermersch, P., Cohen, J., Tran, J., Catanzaro, B. and Shelhamer, E. (2014).** *cuDNN: Efficient Primitives for Deep Learning.* arXiv:1410.0759 (v1 3 October 2014, v3 18 December 2014). ([328, Chetlur et al., 2014](29_references.md#source-328))
27. **NVIDIA (2017).** *NVIDIA Tesla V100 GPU Architecture: The World's Most Advanced Data Center GPU.* White paper WP-08608-001_v1.1, August 2017. NVIDIA Corporation. ([329, NVIDIA, 2017](29_references.md#source-329))
28. **NVIDIA (2017).** *NVIDIA Launches Revolutionary Volta GPU Platform, Fueling Next Era of AI and High Performance Computing.* Press release, 10 May 2017. NVIDIA Newsroom. ([330, NVIDIA, 2017](29_references.md#source-330))
29. **Micikevicius, P., Narang, S., Alben, J., Diamos, G., Elsen, E., Garcia, D., Ginsburg, B., Houston, M., Kuchaiev, O., Venkatesh, G. and Wu, H. (2018).** *Mixed Precision Training.* International Conference on Learning Representations (ICLR 2018); arXiv:1710.03740 (v3 15 February 2018). ([331, Micikevicius et al., 2018](29_references.md#source-331))
30. **Jouppi, N. P., Young, C., Patil, N., Patterson, D. et al. (2017).** *In-Datacenter Performance Analysis of a Tensor Processing Unit.* Proceedings of the 44th International Symposium on Computer Architecture (ISCA), Toronto; arXiv:1704.04760. ([332, Jouppi et al., 2017](29_references.md#source-332))
31. **Dean, J. and Hölzle, U. (2017).** *Build and train machine learning models on our new Google Cloud TPUs.* Google Blog, 17 May 2017. ([333, Dean & J. and Hölzle, 2017](29_references.md#source-333))
32. **Jouppi, N. P., Kurian, G., Li, S., Ma, P., Nagarajan, R., Nai, L., Patil, N., Subramanian, S., Swing, A., Towles, B., Young, C., Zhou, X., Zhou, Z. and Patterson, D. (2023).** *TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings.* ISCA 2023; arXiv:2304.01433 (v1 4 April 2023, v3 20 April 2023). ([334, Jouppi et al., 2023](29_references.md#source-334))
33. **Wang, S. and Kanwar, P. (2019).** *BFloat16: The secret to high performance on Cloud TPUs.* Google Cloud Blog, 23 August 2019. ([335, Wang & S. and Kanwar, 2019](29_references.md#source-335))
34. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU Architecture: Unprecedented Acceleration at Every Scale.* White paper, V1.0. NVIDIA Corporation. ([337, NVIDIA, 2020](29_references.md#source-337))
35. **NVIDIA (2020).** *NVIDIA's New Ampere Data Center GPU in Full Production.* Press release, 14 May 2020. NVIDIA Newsroom. ([338, NVIDIA, 2020](29_references.md#source-338))
36. **Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J. et al. (2020).** *Language Models are Few-Shot Learners.* arXiv:2005.14165 (v1 28 May 2020). ([339, Brown et al., 2020](29_references.md#source-339))
37. **SiPearl (2026).** *Rhea1 brought to life, one giant leap for EU sovereignty.* Press release, 26 May 2026. ([340, SiPearl, 2026](29_references.md#source-340))
38. **SiPearl (2026).** *SiPearl delivers the first Rhea1 CPUs to Bull for integration into JUPITER.* Press release, 22 September 2026. ([341, SiPearl, 2026](29_references.md#source-341))
39. **Graphcore (2024).** *Graphcore joins SoftBank Group to build next generation of AI compute.* Graphcore, 11 July 2024. ([342, Graphcore, 2024](29_references.md#source-342))
40. **NVIDIA (2022).** *NVIDIA Introduces Grace CPU Superchip.* Press release, 22 March 2022. ([343, NVIDIA, 2022](29_references.md#source-343))
41. **NVIDIA (n.d.).** *NVIDIA Grace CPU Superchip.* NVIDIA product page (undated). ([344, NVIDIA (n.d.), n.d.](29_references.md#source-344))
42. **European Commission (2026).** *European Chips Act (fact page).* Digital strategy, page last updated 4 November 2026. ([346, European Commission, 2026](29_references.md#source-346))
43. **European Commission (2026).** *Proposal for the Chips Act 2.0.* Digital strategy, published 3 June 2026. ([347, European Commission, 2026](29_references.md#source-347))
44. **The Register (2025).** *Intel abandons chip plants in Germany and Poland, confirms more layoffs.* The Register, 25 July 2025. ([348, The Register, 2025](29_references.md#source-348))
45. **Walshe, B. (2015).** *A Brief History of Arm: Part 1.* Arm Community blog, 21 April 2015. ([349, Walshe, 2015](29_references.md#source-349))
46. **European High Performance Computing Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call.* Press release, 30 July 2026. ([350, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-350))
47. **Arm Editorial Team (2026).** *The official history of Arm.* Arm Newsroom (page dated 24 March 2026). ([351, Arm Editorial Team, 2026](29_references.md#source-351))
48. **Furber, S. (2017).** *Microprocessors: the engines of the digital age.* Proceedings of the Royal Society A, 473(2199), 20160893. DOI: 10.1098/rspa.2016.0893. ([352, Furber, 2017](29_references.md#source-352))
49. **Arm Holdings plc (2026).** *Annual Report on Form 20-F for the fiscal year ended 31 March 2026.* U.S. Securities and Exchange Commission, file number 001-41800. ([353, Arm Holdings plc, 2026](29_references.md#source-353))
50. **ASML Holding N.V. (2026).** *ASML Annual Report 2025: Strategic report section.* ASML (PDF created 24 February 2026). ([354, ASML Holding N.V, 2026](29_references.md#source-354))
51. **ASML (n.d.).** *Our history.* ASML (undated page). ([355, ASML (n.d.), n.d.](29_references.md#source-355))
52. **imec and ASML (2024).** *Imec and ASML open joint High NA EUV Lithography Lab offering an early development platform to the leading-edge semiconductor ecosystem.* Press release, Leuven and Veldhoven, 3 June 2024. ([356, imec and ASML, 2024](29_references.md#source-356))
53. **imec (n.d.).** *About us.* imec, Leuven (undated page). ([357, imec (n.d.), n.d.](29_references.md#source-357))
54. **European Parliament and Council of the European Union (2023).** *Regulation (EU) 2023/1781 of 13 September 2023 establishing a framework of measures for strengthening Europe's semiconductor ecosystem and amending Regulation (EU) 2021/694 (Chips Act).* Official Journal of the European Union, L 229, 18.9.2023, p. 1. ([358, European Union, 2023](29_references.md#source-358))
55. **European Parliament and Council of the European Union (2022).** *Decision (EU) 2022/2481 of 14 December 2022 establishing the Digital Decade Policy Programme 2030.* Official Journal of the European Union, L 323, 19.12.2022, p. 4. ([359, European Union, 2022](29_references.md#source-359))
56. **European Court of Auditors (2025).** *Special report 12/2025: The EU's strategy for microchips. Reasonable progress in its implementation but the Chips Act is very unlikely to be sufficient to reach the overly ambitious Digital Decade target.* Publications Office of the European Union (report adopted by Chamber II on 26 February 2025). ([360, European Court of Auditors, 2025](29_references.md#source-360))
57. **Council of the European Union (2024).** *Council Regulation (EU) 2024/1732 of 17 June 2024 amending Regulation (EU) 2021/1173 as regards a EuroHPC initiative for start-ups in order to boost European leadership in trustworthy artificial intelligence.* Official Journal of the European Union, L, 19.6.2024. ([361, Council of the European Union, 2024](29_references.md#source-361))
58. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 of 16 January 2026 amending Regulation (EU) 2021/1173 on establishing the European High Performance Computing Joint Undertaking.* Official Journal of the European Union, L, 19.1.2026. ([362, Council of the European Union, 2026](29_references.md#source-362))
59. **European High Performance Computing Joint Undertaking (2025).** *The EuroHPC JU Selects Six Additional AI Factories to Expand Europe's AI Capabilities.* Press release, 10 October 2025. ([363, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-363))
60. **European High Performance Computing Joint Undertaking (2026).** *Call for tenders for the selection of Artificial Intelligence Gigafactory Consortia and the establishment of AI Gigafactories.* EuroHPC JU call page (notices updated 5 and 25 November 2026). ([364, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-364))
61. **Varadarajan, R., Koch-Weser, I., Richard, C., Fitzgerald, J., Singh, J., Thornton, M., Casanova, R. and Isaacs, D. (2024).** *Emerging Resilience in the Semiconductor Supply Chain.* Boston Consulting Group and Semiconductor Industry Association, May 2024. ([365, Varadarajan et al., 2024](29_references.md#source-365))
62. **OpenAI (2022).** *Introducing ChatGPT.* OpenAI, 30 November 2022. ([366, OpenAI, 2022](29_references.md#source-366))
63. **Altman, S. (2022).** *Post on X: "ChatGPT launched on wednesday. today it crossed 1 million users!"* X (formerly Twitter), 5 December 2022. ([367, Altman, 2022](29_references.md#source-367))
64. **NVIDIA (2022).** *NVIDIA Announces Hopper Architecture, the Next Generation of Accelerated Computing.* NVIDIA Newsroom, press release, 22 March 2022. ([368, NVIDIA, 2022](29_references.md#source-368))
65. **NVIDIA (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform.* NVIDIA Newsroom, press release, 13 November 2023. ([369, NVIDIA, 2023](29_references.md#source-369))
66. **NVIDIA (2024).** *NVIDIA Blackwell Platform Arrives to Power a New Era of Computing.* NVIDIA Newsroom, press release, 18 March 2024. ([370, NVIDIA, 2024](29_references.md#source-370))
67. **NVIDIA Corporation (2023).** *Annual Report on Form 10-K for the fiscal year ended January 29, 2023.* U.S. Securities and Exchange Commission, filed 24 February 2023. ([371, NVIDIA Corporation, 2023](29_references.md#source-371))
68. **NVIDIA Corporation (2025).** *Annual Report on Form 10-K for the fiscal year ended January 26, 2025.* U.S. Securities and Exchange Commission, filed 26 February 2025. ([372, NVIDIA Corporation, 2025](29_references.md#source-372))
69. **NVIDIA Corporation (2026).** *Annual Report on Form 10-K for the fiscal year ended January 25, 2026.* U.S. Securities and Exchange Commission, filed 25 February 2026. ([373, NVIDIA Corporation, 2026](29_references.md#source-373))
70. **NVIDIA (2024).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2025.* NVIDIA Newsroom, press release, 28 August 2024. ([374, NVIDIA, 2024](29_references.md#source-374))
71. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027.* NVIDIA Newsroom, press release, 17 November 2026. ([375, NVIDIA, 2026](29_references.md#source-375))
72. **Vahdat, A. and Lohmeyer, M. (2023).** *Announcing Cloud TPU v5e GA for cost-efficient AI model training and inference.* Google Cloud Blog, 9 November 2023. ([377, Vahdat & A. and Lohmeyer, 2023](29_references.md#source-377))
73. **Vahdat, A. and Lohmeyer, M. (2023).** *Enabling next-generation AI workloads: Announcing TPU v5p and AI Hypercomputer.* Google Cloud Blog, 6 December 2023. ([378, Vahdat & A. and Lohmeyer, 2023](29_references.md#source-378))
74. **Google Cloud (2026).** *Cloud TPU release notes.* Google Cloud Documentation (page state as retrieved 2026-12-04). ([379, Google Cloud, 2026](29_references.md#source-379))
75. **Amazon Web Services (2019).** *Introducing Amazon EC2 Inf1 Instances, high performance and the lowest cost machine learning inference in the cloud.* AWS What's New, posted 3 December 2019. ([380, AWS, 2019](29_references.md#source-380))
76. **Amazon Web Services (2022).** *Announcing Amazon EC2 Trn1 instances for high-performance, cost-effective deep learning training.* AWS What's New, posted 10 October 2022. ([381, AWS, 2022](29_references.md#source-381))
77. **Amazon Web Services (2024).** *Amazon EC2 Trn2 instances are generally available.* AWS What's New, posted 3 December 2024. ([382, AWS, 2024](29_references.md#source-382))
78. **Amazon Web Services (2025).** *Announcing Amazon EC2 Trn3 UltraServers for faster, lower-cost generative AI training.* AWS What's New, posted 2 December 2025. ([383, AWS, 2025](29_references.md#source-383))
79. **Khan, O. (2023).** *Microsoft Azure delivers purpose-built cloud infrastructure in the era of AI.* Microsoft Azure Blog, 15 November 2023. ([384, Khan, 2023](29_references.md#source-384))
80. **Microsoft (2026).** *Maia 200: The AI accelerator built for inference.* Official Microsoft Blog, 26 January 2026. ([385, Microsoft, 2026](29_references.md#source-385))
81. **Meta (2024).** *Introducing Our Next Generation Infrastructure for AI.* Meta Newsroom, 10 April 2024. ([386, Meta, 2024](29_references.md#source-386))
82. **Meta (2026).** *Expanding Meta's Custom Silicon to Power Our AI Workloads.* Meta Newsroom, 11 March 2026. ([387, Meta, 2026](29_references.md#source-387))
83. **AMD (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series.* AMD press release, 6 December 2023. ([388, AMD, 2023](29_references.md#source-388))
84. **AMD (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025.* AMD press release, 12 June 2025 (updated 20 October 2025). ([389, AMD, 2025](29_references.md#source-389))
85. **AMD (2026).** *AMD Reports Third Quarter 2026 Financial Results.* AMD press release, 3 November 2026. ([390, AMD, 2026](29_references.md#source-390))
86. **Intel (2025).** *Intel to Expand AI Accelerator Portfolio with New GPU.* Intel Newsroom, 14 October 2025. ([392, Intel, 2025](29_references.md#source-392))
87. **European Union (2024).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), Article 51, consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union, Cellar. ([393, European Union, 2024](29_references.md#source-393))
88. **Alphabet Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission, filed 5 February 2026. ([394, Alphabet Inc, 2026](29_references.md#source-394))
89. **Amazon.com, Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission, filed 6 February 2026. ([395, Amazon, 2026](29_references.md#source-395))
90. **Meta Platforms, Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission, filed 29 January 2026. ([396, Meta, 2026](29_references.md#source-396))
91. **Microsoft Corporation (2026).** *Annual Report on Form 10-K for the fiscal year ended June 30, 2026.* U.S. Securities and Exchange Commission, filed 29 July 2026. ([397, Microsoft, 2026](29_references.md#source-397))
92. **Meta Platforms, Inc. (2026).** *Quarterly Report on Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission, filed 22 October 2026. ([398, Meta, 2026](29_references.md#source-398))
93. **Amazon.com, Inc. (2026).** *Quarterly Report on Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission, filed 30 October 2026. ([399, Amazon, 2026](29_references.md#source-399))
