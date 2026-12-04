# From CPU to accelerator: how AI hardware came about {#from-cpu-to-accelerator}

This chapter tells the history of AI hardware as an argument about the end of free speedup, and it asks whether T0, the claim that the binding constraint moves, has support in the record of the generations. Chapter 2 defines the binding constraint as the layer among L1 Silicon, L2 Memory, L3 Interconnect, L4 Facility and L5 Energy with the lowest attainable rate at a stated operating point. The history cannot run that test on 2012 hardware. It applies the idea to the leading deployment of each generation, not to a workload class, and uses the authors' own statements of what limited them as a proxy, so it supplies hypotheses for Chapters 4 to 15, not tests. The token ledger (method in Chapter 2, record in Chapter 15) is the destination: a history of peak figures cannot say what a token costs, but it can say when each figure was true. T5, the claim that dependency is an architectural risk, is touched in the section on Europe.

> *Research question:* Why did AI computing move from general-purpose processors to specialised parallel hardware, and what did the sources say limited each generation?
>
> *Answer in brief:* Power ended free speedup between about 2004 and 2012, and moving data costs far more energy than arithmetic, so specialised parallel hardware took over. Two sources (AlexNet, the first TPU) state memory as a limit beside arithmetic and a third (GPT-3) records it as a design reason; the order L1, L2, L3 is the book's reading, and coexistence fits the evidence better.

![The history of AI hardware: coexisting layers, by level of evidence](images/diagram_03_from_cpu_to_accelerator.png)

*Figure 3.1: From the end of Dennard scaling to the token ledger. The layers coexist and none hands over to the next; dashed lines are not causal. L1 and L2 are source-stated, L3 rests on one vendor post, and L4 and L5 are the book's reading, tested in Part V.*

**Scope.** The chapter covers the data-centre accelerators of NVIDIA, Google, AWS, Microsoft, Meta, AMD and Intel, the generations for which primary documents were opened, so the record is weighted towards United States suppliers. It does not cover Chinese accelerators (Chapter 5), wafer-scale and dataflow designs such as Cerebras and Groq (Chapter 6), CPUs, FPGAs and edge silicon (Chapters 6 and 7), or the GPU generations between 2012 and 2017 (Chapter 4). The timeline has no row for HBM entering the package, NVLink or InfiniBand; those belong to Chapters 9 and 11. The chapter does not apportion progress between hardware, algorithms and data: the best decomposition available separates compute scaling from algorithms, not chip efficiency from spend.

## The argument in brief

Each proposition is supported below and carries the observation that would show it wrong.

1. Free speedup ended between about 2004 and 2012, and power, not transistor count, became the limit on single-thread performance. *Wrong if* single-thread benchmark performance kept growing at its earlier rate after 2012.
2. Specialisation pays because moving data and decoding instructions cost far more energy than arithmetic. *Wrong if* accelerators spent no less energy per task than general-purpose processors at system level; the cited energies are circuit-level, and the nearest system-level datum is the builder-measured 30 to 80 times TOPS per watt of the first TPU.
3. A GPU programmable in C was available when deep learning needed arithmetic; AlexNet in 2012 is a hardware event among others, with data and network design as co-causes. *Wrong if* CPUs had reached the same result at comparable cost in 2012; this is not tested here.
4. Two sources name memory beside arithmetic and a third records it as a design reason; the order L1, L2, L3 is the book's reading, and coexistence is the better description. *Wrong if* documents of the same generations named power or the network first; no search for them was run.
5. NVIDIA Data Center revenue rose steeply from fiscal 2024 after a fiscal 2023 that is mostly pre-ChatGPT, which is consistent with a demand shock but does not prove one; the capital expenditure data begin in 2024 and cannot show one. *Wrong if* the pre-launch growth rate had continued: it was 1.4 times in fiscal 2023 against 3.2 times in fiscal 2024, so the test is not failed, but supply limits and other causes are not excluded.
6. Compute scaling (chips, money and time) outweighed algorithms in the best decomposition for language models, but no source separates chip efficiency from spend, so "hardware-driven" is not established. *Wrong if* a decomposition of modern models gave algorithms the larger share.
7. Europe's strengths lie upstream, in lithography tools, and no source in the evidence base built for this chapter shows European data-centre accelerator volume; Axelera AI accelerators appear in two documented AI Factory systems with no volume stated, so the proposition stands but is not secure. *Wrong if* one source names such volume, or a non-European supplier of leading-edge tools.

## Dennard scaling and its end

Dennard and colleagues stated the scaling rules for the MOSFET (the transistor of integrated logic) in 1974. With a dimensionless factor K, dimensions, voltage, current and circuit delay fall by 1/K, power per circuit falls by 1/K^2, and power density is unchanged ([301, Dennard et al., 1974](29_references.md#source-301)). The paper draws the consequence for heat: because area falls by K^2, "even if many more circuits are placed on a given integrated circuit chip, the cooling problem is essentially unchanged" ([301, Dennard et al., 1974](29_references.md#source-301)). "Free" is the book's gloss, not the paper's. The same paper notes that the response time of a long line is unchanged by scaling, so long signal paths cannot use faster devices, a statement about the micron-scale lines of 1974 ([301, Dennard et al., 1974](29_references.md#source-301)). Moore's law is a separate statement about components per circuit at minimum cost, and the 18 months often attributed to him appears in neither of his papers of 1965 and 1975 ([303, Moore, 1965](29_references.md#source-303)) ([304, Moore, 1975](29_references.md#source-304)).

Bohr, a process-technology leader at Intel, explained why the rules stopped. The 1974 work "ignored the impact of transistor sub-threshold leakage on overall chip power", the current that flows when a transistor is nominally off. After 30 years of scaling that leakage had risen from below 10^-10 to above 10^-7 amperes per micrometre (the source prints the lower unit as "amps/mm", read here as per micrometre), so threshold voltage, and with it operating voltage, were hard to scale further ([302, Bohr, 2007](29_references.md#source-302)). His conclusion is balanced: the letter of Dennard's law could no longer be followed, and its spirit was alive in transistor research ([302, Bohr, 2007](29_references.md#source-302)). The text is a newsletter retrospective by a party with an interest in continued scaling, on Intel's 2007 process data.

The end has more than one date, because the sources measure different things.

| Source | Where the break is placed | What is measured | Grade |
|---|---|---|---|
| Bohr ([302, Bohr, 2007](29_references.md#source-302)) | The letter of the law could no longer be followed in 2007 | Device physics: leakage and voltage on Intel processes | E2 (editorial) |
| Hennessy and Patterson ([305, Hennessy & Patterson, 2019](29_references.md#source-305)) | Slowed significantly in 2007, almost nothing by 2012 | Power per mm^2 of Intel processors (their Figure 3) | E2 |
| Thompson and Spanuth ([310, Thompson & Spanuth, 2018](29_references.md#source-310)) | 2004 to 2005 | Quality-adjusted performance per dollar of processors, from US Bureau of Labor Statistics data: 48 percent a year in 2000 to 2004, under 10 percent a year from 2008 | E5 (working paper) |

The series are not combined here: a price index, the power density of processors and the physics of a transistor are different measures. The chapter writes "2004 to 2012" and attributes each date to its measure.

## The end of the free lunch: multicore and domain-specific architecture

Hennessy and Patterson set the size of the change. Their Figure 6, single-program integer performance (SPECint, a standard single-thread benchmark, relative to the VAX-11/780), prints four eras: RISC, 52 percent a year; the end of Dennard scaling and multicore, 23 percent; Amdahl's law (the limit that a program's serial part sets on parallel speedup), 12 percent; and "End of the Line", 3 percent a year ([305, Hennessy & Patterson, 2019](29_references.md#source-305)). Read the last with its scope: about 3 percent a year in the latest period of the figure, to about 2018, for a single-thread integer benchmark, not for throughput or parallel workloads. The authors infer that with Dennard scaling gone the limit is thermal design power and that "inefficiency limits improvement in performance to only a few percent per year", and expected the roughly 15-fold gap between Moore's law and Intel's transistor counts to grow (an *expected* statement of 2018) ([305, Hennessy & Patterson, 2019](29_references.md#source-305)).

Multicore was the response from 2005, and it met a limit of its own. Esmaeilzadeh and colleagues projected in 2011, from a model fed with measurements of more than 150 processors, that at 22 nm 21 percent of a fixed-size chip must be powered off and at 8 nm more than 50 percent, leaving "a nearly 24-fold gap from a target of doubled performance per generation" through 2024 ([307, Esmaeilzadeh et al., 2011](29_references.md#source-307)). It is a projection under ITRS assumptions; its horizon has passed and the chapter does not test it.

The argument for specialisation rests on circuit-level energy. At 45 nm Horowitz puts a DRAM access at 1 to 2 nJ against about 10 pJ for a functional operation, "a couple of orders-of-magnitude", and a programmable processor at 70 pJ per instruction against a few pJ for the operation ([308, Horowitz, 2014](29_references.md#source-308)). Dally, Turakhia and Han put the energy to fetch and interpret an instruction at 10 to 4,000 times that of a simple add, and conclude that domain-specific accelerators are "one of the few remaining ways" to improve performance and efficiency now that Moore's law has ended ([309, Dally et al., 2020](29_references.md#source-309)). Horowitz's figures show that data movement already dominated energy in 2014. The two sources are not independent, their boundary is the circuit, not the board, and two authors build accelerators: Dally works at NVIDIA, and Patterson co-authored the TPU papers below.

Thompson and Spanuth's forward-looking argument, labelled *speculation* here, is that specialisation may fragment computing into a "fast lane" with customised chips and a "slow lane" on general-purpose chips whose progress fades ([310, Thompson & Spanuth, 2018](29_references.md#source-310)).

## The GPU: from graphics engine to general parallel engine

NVIDIA's Tesla architecture, "introduced in November 2006 in the GeForce 8800 GPU", unified the vertex and pixel processors into a massively multithreaded array programmable in C or through graphics APIs ([321, Lindholm et al., 2008](29_references.md#source-321)); the paper is peer reviewed and written by NVIDIA engineers. CUDA has two dates. NVIDIA says in a retrospective of November 2026 that it announced CUDA in November 2006 ([324, Murray, 2026](29_references.md#source-324)). Its archive lists CUDA Toolkit 1.0 as June 2007 ([323, NVIDIA, 2026](29_references.md#source-323)), and the Programming Guide 1.0 is dated 23 June 2007 ([322, NVIDIA, 2007](29_references.md#source-322)). The chapter writes: announced November 2006, first toolkit June 2007.

The only precursor in the ledger is Raina, Madhavan and Ng, who report a GPU implementation of deep belief network learning (an early deep-learning model) up to 70 times faster than a dual-core CPU implementation for large models, and a four-layer network with 100 million parameters learned in around a day instead of several weeks ([326, Raina et al., 2009](29_references.md#source-326)). "Up to" is a best case, the baseline is a dual-core CPU implementation, and "several weeks" is the authors' estimate. Other work of 2009 to 2011 is not in the ledger.

AlexNet is the moment the hardware limit became visible. Krizhevsky, Sutskever and Hinton trained a network of 60 million parameters and 650,000 neurons, five convolutional and three fully connected layers, on 1.2 million training images with "a very efficient GPU implementation", in five to six days on two NVIDIA GTX 580 3 GB GPUs ([327, Krizhevsky et al., 2012](29_references.md#source-327)). In ILSVRC-2012 their entry reached a top-5 test error of 15.3 percent against 26.2 percent for the second-best; the figure is self-reported and is for an ensemble, two of whose networks were pre-trained on a larger ImageNet release ([327, Krizhevsky et al., 2012](29_references.md#source-327)). Hardware was one cause; the network design and the data were others, and the ledgers do not measure the data. The authors state the hardware limit directly: "the network's size is limited mainly by the amount of memory available on current GPUs and by the amount of training time that we are willing to tolerate", which is why it was spread across two GPUs. They also expected that results "can be improved simply by waiting for faster GPUs and bigger datasets" ([327, Krizhevsky et al., 2012](29_references.md#source-327)). Memory and training time are named together, so the source supports coexisting limits rather than a hand-over. The second statement is the expectation that the counter-position below tests.

The cuDNN authors noted in 2014 that kernel work "must be repeated as new parallel processors emerge" ([328, Chetlur et al., 2014](29_references.md#source-328)); Chapter 12 develops the software cost.

## Tensor cores and mixed precision

NVIDIA announced the Tesla V100 on 10 May 2017 with "120 teraflops of deep learning performance", without a ship date ([330, NVIDIA, 2017](29_references.md#source-330)). The white paper, version 1.1 of August 2017, gives 125 Tensor TFLOPS peak "based on GPU Boost clock", with FP16 inputs and FP32 accumulation, beside 900 GB/s of HBM2 memory bandwidth ([329, NVIDIA, 2017](29_references.md#source-329)). The chapter uses 125 and names the document; 120 is the figure of the press release. Both are specifications (E3), not results. Chapter 4 holds the full specification.

Micikevicius and colleagues showed that training with half-precision weights, activations and gradients, an FP32 master copy and loss scaling "nearly halves memory requirements and, on recent GPUs, speeds up arithmetic", without loss of accuracy in their experiments ([331, Micikevicius et al., 2018](29_references.md#source-331)). Their 2 to 6 times speedups on DeepBench operations are not end-to-end. Precision is a hardware feature that changes memory as well as arithmetic; Chapter 10 owns the ladder of formats.

The constraint relieved was 16-bit matrix-multiply throughput. The white paper does not say memory is next; that is the book's reading.

## The first TPU: an inference chip

Google's first TPU has been deployed in its data centres "since 2015" to accelerate neural-network inference; the paper gives no month ([332, Jouppi et al., 2017](29_references.md#source-332)). Its peak is 92 TeraOps per second, a specification of 8-bit integer operations (E3), against 34 GB/s of bandwidth to the off-chip weight memory ([332, Jouppi et al., 2017](29_references.md#source-332)). Google's projection that voice search for three minutes a day would double its data centres prompted a chip built in 15 months, and training stayed on off-the-shelf GPUs ([332, Jouppi et al., 2017](29_references.md#source-332)).

On six production workloads, 95 percent of Google's inference demand, the TPU was on average about 15 to 30 times faster than its contemporary GPU or CPU (an NVIDIA K80 and an Intel Haswell), with TOPS per watt about 30 to 80 times higher ([332, Jouppi et al., 2017](29_references.md#source-332)). The paper is peer reviewed (E2), but it is a measurement by the chip's maker on its own workloads, against 2015 contemporaries, with the K80 run without Boost mode. It is not E1.

Four of the six applications were memory-bandwidth limited on the TPU; with the K80's GDDR5 memory the authors estimate it would be 30 to 50 times faster, a hypothetical revision ([332, Jouppi et al., 2017](29_references.md#source-332)). So the paper itself puts memory bandwidth beside arithmetic from the first day of deployment. The specifications agree: 92 TOPS against 34 GB/s is a ridge point near 2,700 operations per byte when a multiply-accumulate counts as two operations, as the 92 TOPS does and as Chapter 2 counts; the paper prints about 1,350, counting it as one (the book's arithmetic, E5; Chapter 2 defines the ridge point as the arithmetic intensity at which the bandwidth roof meets the compute roof).

## Training silicon: TPU v2, v3, bfloat16 and the A100

Google announced its second-generation TPU on 17 May 2017: devices of "up to 180 teraflops of floating-point performance" and a 64-device pod of up to 11.5 petaflops, offered through Google Cloud. Availability was "coming" and the precision basis is not stated ([333, Dean & Hölzle, 2017](29_references.md#source-333)). The post says each device includes a custom high-speed network for pods. That sentence is the only source in the ledger for the fabric becoming part of the chip design (L3), and it is a vendor blog. Google's later TPU v4 paper, peer reviewed (ISCA 2023) and by the vendor's engineers, states that v2 and v3 use a 2D torus, that on-ASIC embedding support was in v2, deployed in 2017, and that v4 has been "deployed since 2020"; it lists v3 with a 2018 date ([334, Jouppi et al., 2023](29_references.md#source-334)).

Google says it chose bfloat16 for Cloud TPUs "to improve hardware efficiency while maintaining the ability to train accurate deep learning models" ([335, Wang & Kanwar, 2019](29_references.md#source-335)); the source is a vendor blog (E4), and its reported gains are relative to earlier Cloud TPU configurations, not to GPUs.

The A100 is the next GPU step. NVIDIA's white paper lists dense peak rates per GPU of 312 TFLOPS for FP16 and BF16, doubled with 2:4 structured sparsity, which applies only to networks pruned to that pattern ([337, NVIDIA, 2020](29_references.md#source-337)). The chapter gives the dense figure first. The white paper also gives 1,555 GB/s of HBM2 bandwidth, 73 percent more than the V100 ([337, NVIDIA, 2020](29_references.md#source-337)). NVIDIA's press release of 14 May 2020 says the A100 "is in full production and shipping to customers worldwide" ([338, NVIDIA, 2020](29_references.md#source-338)), a vendor statement (E4) whose general-availability date was not independently verified.

## Scaling laws, large models and the demand shock

### Compute becomes the unit of progress

The Transformer's big model was trained on eight NVIDIA P100 GPUs in 3.5 days, at an estimated 2.3 × 10^19 FLOP (training time times GPUs times an assumed sustained 9.5 TFLOPS per P100) ([203, Vaswani et al., 2017](29_references.md#source-203)). GPT-3, three years later, is recorded at 3.14 × 10^23 FLOP (the authors' calculation). It was trained on V100 GPUs on "part of a high-bandwidth cluster provided by Microsoft", with model parallelism used "without running out of memory"; the paper gives no GPU count, duration or utilisation, so none is inferred ([339, Brown et al., 2020](29_references.md#source-339)). The ratio is about 14,000, an order of magnitude only, since the methods differ (E5). Memory is the paper's stated reason for a design choice; the book reads the cluster network as the next limit, which no source states.

Kaplan and colleagues found that loss scales as a power law with model size, data and compute ([208, Kaplan et al., 2020](29_references.md#source-208)). Hoffmann and colleagues changed the allocation: model size and training tokens should be scaled equally, and Chinchilla (70 billion parameters, 1.4 trillion tokens, the compute of Gopher) outperformed Gopher and GPT-3 ([209, Hoffmann et al., 2022](29_references.md#source-209)). Both are empirical fits recorded as preprints, for training cost only. The move from about 1.7 training tokens per parameter in GPT-3 to 20 in Chinchilla is a change of recipe, not of hardware (the book's arithmetic).

Epoch AI estimates that the training compute of notable models grew about 4.1 times a year (90 percent CI 3.7 to 4.6) from 2010 to May 2024 ([314, Sevilla & Roldán, 2024](29_references.md#source-314)), and its dashboard of 5 November 2026 gives 5 times a year for frontier language models since 2020, a doubling every 5.2 months ([315, Epoch AI, 2026](29_references.md#source-315)). Both are E5 estimates, many of the compute figures being estimated rather than reported. Epoch says the trend is likely to hold "absent new bottlenecks or large breakthroughs", an *expected* statement and not an observation.

### The demand shock in company filings

OpenAI introduced ChatGPT on 30 November 2022 as a free research preview ([366, OpenAI, 2022](29_references.md#source-366)). The hardware was already in design or build. NVIDIA announced the H100 on 22 March 2022, about eight months earlier ([368, NVIDIA, 2022](29_references.md#source-368)), and started shipping it in fiscal 2023, which ended on 29 January 2023 ([371, NVIDIA Corporation, 2023](29_references.md#source-371)); AWS made Trainium (Trn1) generally available seven weeks before the launch ([381, AWS, 2022](29_references.md#source-381)). On the dates alone the launch met an existing generation and cannot have caused it. The question is whether it changed volume.

NVIDIA's revenue is a supply-side figure: it records what was sold, not what was asked for, and the ledgers do not measure whether supply limited sales. Fiscal 2023 ended two months after the launch and is mostly pre-ChatGPT, so its USD 15.0 billion is the nearest pre-shock datum, and its factor of 1.4 on fiscal 2022 the pre-shock growth rate.

| NVIDIA fiscal year (ended) | Data Center revenue, USD million | Factor on prior year | Source, grade |
|---|---|---|---|
| 2023 (29 January 2023) | 15,005 | 1.4 (fiscal 2022: 10,613) | ([371, NVIDIA Corporation, 2023](29_references.md#source-371)), E2 |
| 2024 (28 January 2024) | 47,525 | 3.2 | ([372, NVIDIA Corporation, 2025](29_references.md#source-372)), E2 |
| 2025 (26 January 2025) | 115,186 | 2.4 | ([372, NVIDIA Corporation, 2025](29_references.md#source-372)), E2 |
| 2026 (25 January 2026) | 193,737 | 1.7 | ([373, NVIDIA Corporation, 2026](29_references.md#source-373)), E2 |

Data Center is NVIDIA's end-market line, Compute plus Networking: revenue, not units or tokens, with price and mix changing. Fiscal years end on the last Sunday in January, so fiscal 2026 is mostly calendar 2025 ([373, NVIDIA Corporation, 2026](29_references.md#source-373)). For fiscal 2026 the filing states that Data Center computing grew 59 percent and networking 142 percent ([373, NVIDIA Corporation, 2026](29_references.md#source-373)); the Compute and Networking amounts in the ledger do not sum to the printed total, so only the total and the rates are used. For the quarter ended 25 October 2026 (a 13-week quarter, inferred from the fiscal calendar) NVIDIA reports Data Center revenue of USD 107.6 billion, up 110 percent on a year earlier ([375, NVIDIA, 2026](29_references.md#source-375)). That release is unaudited (E4), and the quarter is 2.3 times the whole of fiscal 2024 (the book's arithmetic). Blackwell architectures "represented the majority of our Data Center revenue" in fiscal 2026 ([373, NVIDIA Corporation, 2026](29_references.md#source-373)), after production shipments began in the fourth quarter of fiscal 2025 ([372, NVIDIA Corporation, 2025](29_references.md#source-372)). NVIDIA's own outlook for the fourth quarter of fiscal 2027 is total revenue of USD 130.0 billion plus or minus 3 percent ([375, NVIDIA, 2026](29_references.md#source-375)), an *expected* company figure.

The steep rise from fiscal 2024 is consistent with a demand shock; it does not prove one. Rival causes are not tested: model releases other than ChatGPT, cloud roadmaps already under way, and limits on production. The split does not show a steady shift to the fabric: Networking grew 1.5 times against 2.6 times for Compute in fiscal 2025, and 142 against 59 percent in fiscal 2026. Revenue is not a limit, and Networking includes products inside racks, so the series says nothing about which layer binds.

| Company | Measure and period | Latest figures as filed, USD billion | 2026, company expectation | Definition to note | Source |
|---|---|---|---|---|---|
| Alphabet | Capital expenditures, calendar year | 52.5 (2024); 91.4 (2025) | "Significantly increase" on 2025; no figure | Cash line for property and equipment; not AI-only | ([394, Alphabet, 2026](29_references.md#source-394)) |
| Amazon | Cash capital expenditures, calendar year | 77.7 (2024); 128.3 (2025) | About 220; "meaningfully increase in 2027" | Cash, net of proceeds and incentives; includes fulfilment network; not AI-only | ([395, Amazon, 2026](29_references.md#source-395)) ([399, Amazon, 2026](29_references.md#source-399)) |

The capital expenditure data in the ledger begin in 2024, so they cannot show a shock. Alphabet's grew 1.7 times from 2024 to 2025 and Amazon's 1.7 times; both companies expect more in 2026 (*expected*). Other hyperscalers file different definitions and are not tabulated.

### Compute becomes a legal quantity

Article 51(2) of the AI Act, Regulation (EU) 2024/1689, presumes that a general-purpose AI model has high impact capabilities pursuant to Article 51(1), point (a), a criterion for classing a model as one with systemic risk (Chapters 13 and 22), when the cumulative computation used for its training is greater than 10^25 floating point operations; Article 51(3) lets the Commission amend the figure by delegated act ([393, European Union, 2024](29_references.md#source-393)). The consolidated text of 27 July 2026 shows 10^25; later amendment was not checked. The quantity of the scaling laws became a quantity in EU law, at about 32 times the GPT-3 estimate (the book's arithmetic).

## The counter-position: the story is hardware-driven

The strongest opposing view is that the history is read backwards from the chips: algorithms and data, not hardware, drove the progress. The evidence answers two of its parts and cannot answer the others. Hernandez and Brown (a preprint, not graded E2) measured that training an ImageNet classifier to AlexNet-level accuracy needed 44 times less compute in 2019 than in 2012, "algorithmic efficiency doubling every 16 months", against 11 times from Moore's law over the same period (the wording of the arXiv abstract page); hardware and algorithmic gains "multiply and can be on a similar scale" ([311, Hernandez & Brown, 2020](29_references.md#source-311)). Ho and colleagues (a preprint, not graded E2) estimate that the compute needed to reach a set performance in language-model pre-training halved about every 8 months (95 percent CI about 5 to 14 months), "substantially faster than hardware gains per Moore's Law", and put the transformer at the equivalent of 3 to 46 times compute at the time ([312, Ho et al., 2024](29_references.md#source-312)). Chinchilla shows a better recipe moving the frontier on a fixed budget ([209, Hoffmann et al., 2022](29_references.md#source-209)). The evidence cannot answer the other parts: data, which no ledger measures, and whether the available hardware shaped which algorithms succeeded.

Each answered part has limits. The 44 times is for one vision task, and the paper's footnote gives 30 times if AlexNet had trained for 62 rather than 90 epochs; the 11 times is a Moore's-law comparator, not a measured hardware gain ([311, Hernandez & Brown, 2020](29_references.md#source-311)). The 8-month halving is measured on perplexity on two small benchmarks, and the body of the paper gives a median of 8.4 months (95 percent CI 4.5 to 14.3). The same paper's decomposition goes the other way: "the increase in compute made an even larger contribution", 60 to 95 percent of the gains against 5 to 40 percent for algorithms ([312, Ho et al., 2024](29_references.md#source-312)). That compute is compute scaling: the number of chips, the money spent and the time run, as well as the efficiency of each chip, and the ledger does not separate them. Required compute falling 2.8 times a year (from the abstract's 8 months; 2.7 from the body's 8.4) and training compute rising 4 to 5 times a year (Epoch, E5) are different quantities (the book's arithmetic).

## A dated timeline of generations, 2012 to 2026

The argument table holds the rows for which a limit can be discussed, with the workload class, the constraint relieved and the next layer, marked (s) where the source states it and (b) where it is the book's reading. "Inference" and "Not stated" are outside the classes W1 to W5 as Chapter 2 scopes them. The status register holds the dated record that later chapters use and do not repeat. Specifications are held for Chapters 4 and 5.

| Year | Event | Workload | Constraint relieved | Next layer | Grade, source |
|---|---|---|---|---|---|
| 2012 | AlexNet on two GTX 580 GPUs | W1, image classification | Arithmetic throughput (b) | L2 Memory beside training time (s) | E2, ([327, Krizhevsky et al., 2012](29_references.md#source-327)) |
| 2015 | First-generation TPU deployed | Inference | Energy and cost of 8-bit inference (b) | L2 Memory (s: four of six applications bandwidth-limited) | E2 paper, E3 for 92 TOPS, ([332, Jouppi et al., 2017](29_references.md#source-332)) |
| 2017, announced | Tesla V100, tensor peak 125 TFLOPS | W1 | 16-bit matrix throughput (b) | L2 Memory (b) | E3, ([329, NVIDIA, 2017](29_references.md#source-329)) |
| 2017, announced | Cloud TPU (TPU v2) with a pod network | W1 | Training scale (b) | L3 Interconnect (b; one vendor post) | E3, ([333, Dean & Hölzle, 2017](29_references.md#source-333)) |
| 2020 | A100, dense 312 TFLOPS at FP16 or BF16, 1,555 GB/s | W1 | 16-bit throughput (b) | L2 Memory (b: the ridge point rises) | E3, ([337, NVIDIA, 2020](29_references.md#source-337)) |
| 2020 | GPT-3 trained on part of a high-bandwidth cluster | W1 | Aggregate memory and compute by parallelism (b) | L2 Memory (b: the paper's design response); L3 Interconnect (b) | E2, ([339, Brown et al., 2020](29_references.md#source-339)); the FLOP count is E5 |
| 2024, announced | GB200 NVL72, a liquid-cooled rack-scale system | Not stated | Scale-up beyond one node (b) | L4 Facility (b; Part V) | E3, ([370, NVIDIA, 2024](29_references.md#source-370)) |

Only AlexNet and the first TPU state a limit in the source's own words, and both put memory beside arithmetic. The table has no row in which L2 was shown relieved, and the L3 step rests on one vendor post and the book's reading of one paper. The rows are the generations that have a published account, not a systematic sample, and no search for documents naming a different limit was run. None of the rows is E1: the audited benchmark that Chapter 2 grades E1 (MLPerf Training ([231, Mattson et al., 2020](29_references.md#source-231))) post-dates the generations before 2017, and audited results for later generations are for Chapters 4, 14 and 15.

| Year | Product | Basis and statement | Grade, source |
|---|---|---|---|
| 2015 | First-generation TPU | Deployed "since 2015" (Google); month not given | E2, ([332, Jouppi et al., 2017](29_references.md#source-332)) |
| 2017 | Tesla V100 | Announced 10 May; first delivery not found | E3, ([330, NVIDIA, 2017](29_references.md#source-330)) |
| 2017 | Cloud TPU (TPU v2) | Announced 17 May; availability "coming" (Google) | E3, ([333, Dean & Hölzle, 2017](29_references.md#source-333)) |
| 2018 | Cloud TPU | Generally available 27 June, 180 teraflops (Google release note; it does not name v2) | E4, ([379, Google Cloud, 2026](29_references.md#source-379)) |
| 2019 | Cloud TPU v3 | Generally available 31 January (Google) | E4, ([379, Google Cloud, 2026](29_references.md#source-379)) |
| 2019 | AWS Inferentia (Inf1) | Generally available 3 December (AWS) | E4, ([380, AWS, 2019](29_references.md#source-380)) |
| 2019 | Cloud TPU v2 and v3 Pods | Generally available 5 December (Google) | E4, ([379, Google Cloud, 2026](29_references.md#source-379)) |
| 2020 | A100 | "In full production and shipping" on 14 May (NVIDIA) | E4, ([338, NVIDIA, 2020](29_references.md#source-338)) |
| 2020 | TPU v4 | "Deployed since 2020" (Google authors) | E2, ([334, Jouppi et al., 2023](29_references.md#source-334)) |
| 2022 | H100 | Announced 22 March, availability "starting in the third quarter" | E3, ([368, NVIDIA, 2022](29_references.md#source-368)) |
| 2022 | AWS Trainium (Trn1) | Generally available 10 October (AWS) | E4, ([381, AWS, 2022](29_references.md#source-381)) |
| FY2023 (to 29 January 2023) | H100 | Shipping started in the fiscal year (filing) | E2, ([371, NVIDIA Corporation, 2023](29_references.md#source-371)) |
| 2023 | H200 | Announced 13 November, shipping *expected* in the second quarter of 2024; NVIDIA's claim to be the first GPU with HBM3e | E3, ([369, NVIDIA, 2023](29_references.md#source-369)) |
| 2023 | AMD Instinct MI300X | "Announced the availability" on 6 December (AMD) | E4, ([388, AMD, 2023](29_references.md#source-388)) |
| 2024 | Blackwell | Announced 18 March | E3, ([370, NVIDIA, 2024](29_references.md#source-370)) |
| 2024 | Meta MTIA | "Deployed ... and is now serving models in production", 10 April (Meta) | E4, ([386, Meta, 2024](29_references.md#source-386)) |
| 2024 | H200 | Available at CoreWeave by 28 August (NVIDIA) | E4, ([374, NVIDIA, 2024](29_references.md#source-374)) |
| 2024 | AWS Trainium2 | Generally available 3 December (AWS) | E4, ([382, AWS, 2024](29_references.md#source-382)) |
| 2024 | Trillium (TPU v6e) | Generally available, release note of 16 December (Google) | E4, ([379, Google Cloud, 2026](29_references.md#source-379)) |
| FY2025 Q4 (to 26 January 2025) | Blackwell | Production systems shipping (filing) | E2, ([372, NVIDIA Corporation, 2025](29_references.md#source-372)) |
| 2025 | AMD MI350 Series | Unveiled 12 June; first shipment not found | E4, ([389, AMD, 2025](29_references.md#source-389)) |
| FY2026 Q2 (to 27 July 2025, derived from the fiscal calendar) | Blackwell Ultra (GB300) | Production units shipping (filing) | E2, ([373, NVIDIA Corporation, 2026](29_references.md#source-373)) |
| 2025 | AWS Trainium3 | UltraServers generally available 2 December (AWS) | E4, ([383, AWS, 2025](29_references.md#source-383)) |
| 2026 | Microsoft Maia 200 | "Deployed" in the US Central region, 26 January, per Microsoft | E4, ([385, Microsoft, 2026](29_references.md#source-385)) |
| 2026 | Meta MTIA 300 | In production, 11 March, per Meta; MTIA 400, 450 and 500 *expected* by Meta | E4, ([387, Meta, 2026](29_references.md#source-387)) |
| 2026 | Ironwood (TPU7x) | Generally available 31 March; preview from 24 November 2025 (Google release notes) | E4, ([379, Google Cloud, 2026](29_references.md#source-379)) |
| FY2027 Q3 (to 25 October 2026) | Vera Rubin NVL72 | Shipping per the vendor, unaudited release of 17 November | E4, ([375, NVIDIA, 2026](29_references.md#source-375)) |
| 2026 | AMD Helios racks with MI450 | Running at named customers, 3 November (AMD) | E4, ([390, AMD, 2026](29_references.md#source-390)) |
| 2026 | Intel Crescent Island | Customer sampling *expected* in the second half; not confirmed by 2026-12-04 | E3, ([392, Intel, 2025](29_references.md#source-392)) |

Rows are ordered by the date of the statement and, for fiscal periods, by period end. The year is that of the first dated statement of the kind named in the third column: announcement, deployment, general availability or shipping. A row that says "announced" is not availability. One rule grades vendor status statements E4, and announcements and datasheet specifications E3.

### Worked example: growth rates, doubling times and ridge points

Inputs are published values with their grades in the comments; the outputs are the book's arithmetic (E5). Other ratios in the text, such as the capital expenditure factors, are single divisions of the printed figures.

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
print("2X per 1.5 y = %.0f%% a year; 2X per 20 y = %.1f%% a year" % (100 * (2 ** (1 / 1.5) - 1), 100 * (2 ** (1 / 20) - 1)))

# Epoch AI (E5): growth of training compute as a factor per year -> doubling time in months
for label, f in {"notable models 2010 to 2024": 4.1, "frontier models since 2020": 5.0}.items():
    print(f"{label}: doubling every {12 / log2(f):.1f} months")

# Ho et al. 2024 (preprint, not graded E2): required compute halves every 8 months (95% CI 5 to 14)
for m in (8, 5, 14):
    print(f"halving every {m:2d} months = {factor_per_year(m):.2f}x less compute per year")

# Ridge point = peak operations per second / memory bandwidth (specifications, E3, dense)
chips = {"TPU v1, 8-bit, 2015": (92e12, 34e9),
         "V100, FP16 tensor, 2017": (125e12, 900e9),
         "A100, FP16 dense, 2020": (312e12, 1555e9)}
for name, (ops, bw) in chips.items():
    print(f"{name:24s} ridge point {ops / bw:6.0f} operations per byte")
print("TPU v1 with a MAC counted as one operation: %.0f" % (92e12 / 2 / 34e9))
print("V100 to A100: peak x%.2f, bandwidth x%.2f" % (312 / 125, 1555 / 900))

# Other derived figures (GPT-3 and Transformer FLOP, tokens, NVIDIA filings in USD million)
print("GPT-3 / Transformer %.0f; 1e25 / GPT-3 %.1f; tokens per parameter %.1f and %.1f"
      % (3.14e23 / 2.3e19, 1e25 / 3.14e23, 300 / 175, 1.4e12 / 70e9))
print("FY2025 Compute x%.1f, Networking x%.1f" % (102196 / 38950, 12990 / 8575))
rev = [15005, 47525, 115186, 193737]
print("revenue factors:", [round(b / a, 1) for a, b in zip(rev, rev[1:])], "FY2026 / FY2023: %.1f" % (rev[-1] / rev[0]))
```

| Quantity | Result | Reading |
|---|---|---|
| Hennessy and Patterson eras, implied doubling | 1.7, 3.3, 6.1 and 23.4 years against printed 1.5, 3.5, 6 and 20 | The printed labels are approximate. The widest gap is RISC: 2X per 1.5 years would be 59 percent a year, not 52. A doubling in 20 years compounds to 3.5 percent a year, against the printed 3. Use the printed percentage with its scope |
| Epoch growth | Doubling every 5.9 months (4.1 times a year) and 5.2 months (5 times a year) | Agrees with the 5.2 months on the dashboard |
| Ho et al. halving | 2.83, 5.28 and 1.81 times less compute per year for 8, 5 and 14 months | The interval is wide: the bounds differ by about a factor of three in annual terms |
| Ridge point | About 2,706 (first TPU, 8-bit, to weight memory, a multiply-accumulate counted as two operations; 1,353 counted as one, the paper's 1,350), 139 (V100) and 201 (A100, dense) | Not comparable across rows: precision, memory and operation counting differ |
| V100 to A100 | Peak arithmetic × 2.50, bandwidth × 1.73 | The ridge point rose by 44 percent in one generation |
| Other | GPT-3 over Transformer 13,652; threshold over GPT-3 31.8; 1.7 and 20 tokens per parameter; Networking and Compute factors for fiscal 2025 1.5 and 2.6; revenue factors 3.2, 2.4, 1.7 and 12.9 for fiscal 2026 over 2023 | Revenue, not units |

For FP16 tensor operations at dense peak, arithmetic grew 2.5 times and bandwidth 1.7 times from the V100 to the A100, so a kernel needed 44 percent more operations per byte moved from memory to reach the peak. This illustrates why memory is named beside arithmetic; it does not show it, because a ridge point against DRAM bandwidth ignores on-chip reuse. With the sparsity figure the A100 ridge point would be 401, which is why the dense figure comes first. Dense FP16 or BF16 ridge points run 139 (V100), 201 (A100) and 295 (H100, from Chapter 2), a rise of about 47 percent from the A100 to the H100, then 247 to 315 across the 2023 to 2025 parts of Chapter 2: a rise over three generations and no clear rise after. The A100 and H100 are not rows of the argument table, and FP8 is not shown and changes the comparison (Chapter 10). Chapter 2's within-vendor statement agrees: about -5 percent from the H100 to the B200 and about +28 percent from the MI300X to the MI355X. These are peaks (E3), not sustained rates.

### Practical guide: dating a hardware claim

**Purpose.** Fix the date at which a statement about a hardware generation was true, so that a comparison between generations, a purchase or a risk note rests on availability and not on announcement.

**Roles.** The architect owns the record, procurement supplies contract dates, and a second person opens the source and signs.

**Steps.**

1. Name the object: product, generation, scope (chip, package, node or rack) and precision.
2. Find the primary document and record its type (specification, filing, vendor release, paper), its date and its evidence grade E1 to E5 (Chapter 2). No E1 source exists for a status claim; say so.
3. Record three dates separately: announced, first shipped or deployed, and generally available to a customer of your kind in your region. Write "not found" where the source gives none.
4. Record who states each date; a vendor retrospective written years later is not a contemporary document.
5. Convert a fiscal date to a period: NVIDIA's fiscal 2026 ended on 25 January 2026.
6. Give a peak figure with its precision and sparsity assumption, dense figure first.
7. Label every statement about the future *expected* or *speculation* and name who makes it.
8. Set a re-check date. The book's default, not a sourced interval, is the earlier of 90 days and any purchase decision; adapt it to the procurement rules and the contract.

```yaml
# Illustrative claim-dating record, kept with the decision it supports
claim: "Vera Rubin NVL72 has begun shipping"
subject: {vendor: NVIDIA, generation: "Vera Rubin", product: "Vera Rubin NVL72", scope: rack, precision: "not applicable (rack-level claim)"}
as_of: 2026-12-04
sources:
  - {id: 375, type: vendor earnings release, published: 2026-11-17, grade: E4}
  - {id: 373, type: annual report on Form 10-K, published: 2026-02-25, grade: E2}
e1_available: false   # no independent measurement exists for a status claim
dates:
  announced:
    value: "unveiled in fiscal 2026 (27 January 2025 to 25 January 2026); day not found"
    stated_by: "NVIDIA, 10-K (source 373)"
  first_shipped:
    value: "fiscal Q3 2027 (27 July to 25 October 2026)"
    stated_by: "NVIDIA, earnings release (source 375)"
  generally_available:
    value: "not found"
    vendor_reported: "Oracle Cloud Infrastructure and Google Cloud A5X instances, source 375"
    region: "not stated"
    stated_by: "NVIDIA, earnings release (source 375), vendor-reported"
future_statements:
  - text: "Production shipments in the second half of fiscal 2027"
    label: expected
    stated_by: "NVIDIA, 10-K (source 373)"
    note: "Met inside the stated window (26 July 2026 to 31 January 2027) by the shipping statement above"
owner: "architect (role)"
verified_by: "second reviewer (role)"
source_opened: true
verified_on: 2026-12-04
recheck_by: 2027-03-04
decision_use: "Not evidence of availability for a delivery date; the contract states one"
```

**Definition of done.** The record holds the three dates or "not found", each with who states it, a primary source with its grade, an as-of date, an owner, a verifier and a re-check date; every future statement is labelled; and the verifier has opened the source.

## Europe's position in the history

The sentence to test is that Europe's strengths lie upstream, in lithography tools and IP, and not in AI-accelerator volume. "Europe" is used in two senses, kept apart: the Union, which the Chips Act, the Decision and the AI Factories concern, and the United Kingdom, where Arm and Graphcore are registered. "Volume" means data-centre AI accelerators and is the book's yardstick, not the Union's. The ECA says the Union "focuses on ASICs" in microchip production (Annex I, paragraph 06), a category it defines as chips "tailored to specific tasks in industrial applications, such as automotive and manufacturing" (paragraph 03) ([360, European Court of Auditors, 2025](29_references.md#source-360)); whether AI accelerators count among them it does not say, and the chapter does not test it. The search behind "no European accelerator volume" covered the ECA report, the Chips Act and Decision texts, EuroHPC pages for three of the 19 AI Factory sites, and SiPearl and Graphcore sources; the other 16 sites were not looked up.

### Upstream: tools and research

ASML states in its Annual Report 2025 that it "is currently the world's only manufacturer of EUV lithography systems" ([354, ASML, 2026](29_references.md#source-354)), a company statement (E4) and not a measure of market share. A report by the Semiconductor Industry Association and the Boston Consulting Group of May 2024 says one European company makes up 87 percent of the lithography market (E5; the market definition is not in the sentence) ([365, Varadarajan et al., 2024](29_references.md#source-365)). ASML recognised 48 EUV systems in 2025 against 44 in 2024 (units recognised in revenue, not shipped) and expects its EXE platform to support high-volume manufacturing from 2027 (*expected*, by ASML) ([354, ASML, 2026](29_references.md#source-354)). It says its output is limited by the capacity of Carl Zeiss SMT, its sole supplier of critical optics ([354, ASML, 2026](29_references.md#source-354)), and it opened a joint High NA lithography lab with imec in Veldhoven on 3 June 2024 ([356, imec and ASML, 2024](29_references.md#source-356)). The European Court of Auditors (ECA) describes the Union as holding "a key competitive advantage in producing equipment for advanced microchip manufacturing", with logic design led by the United States, and records that the Union's share of global manufacturing capacity across all chip types fell to "just 9 %" in 2020 and that it had no manufacturing capability below 22 nm that year ([360, European Court of Auditors, 2025](29_references.md#source-360)). Which nodes in the register use EUV tools is not established here; Chapter 20 follows that chain.

The same control test applies to tools and to IP. The ledger does not evidence ASML's dependence on United States content. It does record the ECA's sentence that "the export of ASML's advanced equipment to China was restricted as the outcome of discussions between the US and the Netherlands" ([360, European Court of Auditors, 2025](29_references.md#source-360)).

### IP: Arm

Arm is a United Kingdom company. Its first silicon was operational on 25 April 1985 ([352, Furber, 2017](29_references.md#source-352)) and the first chip was delivered to Acorn on 26 April ([349, Walshe, 2015](29_references.md#source-349)), two events; it was founded as a company in November 1990 as a joint venture of Acorn, Apple and VLSI Technology, on its own account ([351, Arm Editorial Team, 2026](29_references.md#source-351)). Its annual report for the year to 31 March 2026 gives registration in England and Wales and SoftBank's holding as about 86.4 percent on 21 May 2026 ([353, Arm Holdings plc, 2026](29_references.md#source-353)). Arm's IP sits in the CPUs of AI systems, for example NVIDIA's Grace CPU Superchip, announced on 22 March 2022 ([343, NVIDIA, 2022](29_references.md#source-343)). Arm also reports that its Neoverse V series cores meet or exceed United States and United Kingdom export-control thresholds and need licences for the PRC ([353, Arm Holdings plc, 2026](29_references.md#source-353)). *AI Export Control*, Chapter 6, covers what is controlled ([15, Nordqvist, 2026](29_references.md#source-15)).

### Policy: the Chips Act and the 20 percent target

Regulation (EU) 2023/1781, the Chips Act, sets two general objectives in Article 1: competitiveness and innovation capacity, and a better-functioning internal market through resilience and security of supply ([358, European Union, 2023](29_references.md#source-358)). Its "pillars" are the Commission's description, not words of the regulation ([346, European Commission, 2026](29_references.md#source-346)). Article 13(1) includes among first-of-a-kind facilities those "for the production of equipment or key components for such equipment", so the instrument is built around the tool chain as well as fabs. Article 5(a)(ii) names accelerators among supportable design activities beside other chip types, so the objective is not limited to data-centre accelerators and sets no volume target ([358, European Union, 2023](29_references.md#source-358)). The ECA records announced policy-driven investments of at least EUR 43 billion, only a small part the Commission's responsibility ([360, European Court of Auditors, 2025](29_references.md#source-360)).

The Chips Act contains no 20 percent figure: a scan of its Articles and recitals finds none ([358, European Union, 2023](29_references.md#source-358)). The target is in Decision (EU) 2022/2481, Article 4(1), point (2)(b): by 2030, production of cutting-edge semiconductors in the Union at least 20 percent of world production in value ([359, European Union, 2022](29_references.md#source-359)). The ECA reports that the Commission adopted it "as the overarching objective of the Chips Act", which would need roughly four times the production capacity, and concludes that the strategy "is very unlikely to be sufficient" for it, with a Commission-contracted forecast of 11.7 percent in 2030 (an E5 forecast quoted by an E2 report) ([360, European Court of Auditors, 2025](29_references.md#source-360)). The measures differ: the Decision speaks of production in value, the ECA's conclusion of a "share in the global market value chain by revenue", and the ECA found that the 2020 baseline referred to the revenues of EU-headquartered companies, not to production. Article 4(2) of the Decision required the Commission to review the targets by 30 June 2026. No report under it and no revised target were found, which is an absence of evidence from a search of three Commission pages. The Commission's page of 24 November 2026 says it will review the targets in 2027 (*expected*, by the Commission) and that the Union accounts for only 9 percent of the global semiconductor market against the target of 20 percent ([319, European Commission, 2026](29_references.md#source-319)); the Digital Decade Board advised on 29 June 2026 that the market-share metric be reconsidered. The Commission's page on its Chips Act 2.0 proposal of 3 June 2026 says the Union "remains dependent on third countries in key areas such as advanced chip manufacturing or semiconductor design" ([347, European Commission, 2026](29_references.md#source-347)); this chapter does not assess the proposal.

### Compute programmes: AI Factories and gigafactories

Regulation (EU) 2024/1732 added AI factories, entities providing AI supercomputing services, to the EuroHPC Regulation ([361, Council of the European Union, 2024](29_references.md#source-361)); EuroHPC reported 19 selected sites on 10 October 2025 ([363, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-363)). Contract announcements for three sites state their hardware (E4, contracts and not deliveries). HammerHAI in Germany is based on liquid-cooled NVIDIA GB200 NVL4 systems with an inference partition using hardware accelerators from Axelera AI, a Netherlands-based company ([316, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-316)). IT4LIA in Italy combines GB200 NVL4 with Axelera AI inference accelerators and European-designed SiPearl CPUs ([317, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-317)). MeluXina-AI in Luxembourg uses GB200 NVL4 systems with 1,008 GPUs ([318, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-318)). No volume of Axelera or SiPearl parts is stated.

Regulation (EU) 2026/150 of 16 January 2026 added AI gigafactories, large-scale facilities able to handle the lifecycle of very large AI models from development to large-scale inference ([362, Council of the European Union, 2026](29_references.md#source-362)). It contains no rule on the origin of processors. Its amended Article 3(1) says the ecosystem is to be "based as far as possible on a European supply chain", and Article 3(3) provides for safeguarding "the security of the supply chain of procured technologies and systems" and contributing to the Union's strategic autonomy. Article 12b(3) requires the call to restrict consortium participation to entities from participating states, specified associated countries and other third countries that do not contravene the security and defence interests of the Union and its Member States, and Article 12b(21) lets the Joint Undertaking establish framework contracts for "essential and high-demand components, such as advanced AI processors" ([362, Council of the European Union, 2026](29_references.md#source-362)). Status as of 2026-12-04: the call for tenders for up to seven gigafactories is open, with deadlines of 30 December 2026 (Lot 2) and 4 February 2027 (Lot 1), and no consortium is selected ([364, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-364)).

### European processors and accelerator companies

SiPearl powered on its Rhea1 processor on 13 May 2026 and says general availability is scheduled for the end of 2026 (*expected*, by SiPearl); the company calls it "the most complex server CPU ever designed in Europe", a claim attributed to SiPearl ([340, SiPearl, 2026](29_references.md#source-340)). The first samples went to Bull for the JUPITER cluster on 22 September 2026; the promised performance figures had not been found by 2026-12-04 ([341, SiPearl, 2026](29_references.md#source-341)). Rhea1 is a CPU, not an AI accelerator; Chapter 5 owns the detail. Graphcore, a British accelerator company, announced on 11 July 2024 that SoftBank Group had acquired it, with its headquarters remaining in Bristol ([342, Graphcore, 2024](29_references.md#source-342)); the ledger holds no record of its shipments.

## What this means

This section holds the book's own conclusions from the evidence above.

**On T0.** The record supports a weaker statement than the ordered sequence. Two sources state memory as a limit beside arithmetic (AlexNet: memory and training time; the first TPU: four of six applications bandwidth-limited), and a third records memory as the reason for a design choice (GPT-3). Horowitz (2014) shows that data movement already dominated energy then. The order L1, L2, L3 is therefore the book's reading, and coexistence is the better description. Chapter 2's ridge points neither confirm nor refute movement across vendors (about -5 percent for NVIDIA from the H100 to the B200, about +28 percent for AMD from the MI300X to the MI355X). The step to L3 rests on one vendor post and the book's reading of one paper, and the step to L4 and L5 on the book's reading and a vendor's description of a liquid-cooled rack. T0 is therefore open at L3, L4 and L5, for Parts III and V to test. The falsifier of Chapter 1, a generation in which the constraint did not move, was not met by any row, but the rows are not a systematic sample, none is E1, and no search for contrary documents was run. The V100 to A100 arithmetic illustrates the memory reading and does not show it. The chapter does not apportion progress between hardware, algorithms and data.

**On the counter-position.** The book accepts that on one vision task algorithmic efficiency gained 44 times against 11 times for the Moore's-law comparator over the same period, and that the algorithmic share in language modelling is real. It does not accept that this removes hardware from the explanation, because T0 concerns where limits sat, not what caused progress. A generation's peak figure is still not the cause of a model's quality, and Chapter 15 must not present it as one.

**On the demand shock.** Revenue is a supply-side figure and the capital expenditure data begin in 2024, so neither shows demand, and neither shows unit cost falling at constant quality, the other half of T0, which Chapter 15 holds; the rebound of *AI Environment*, Chapter 10 is visible here only on the demand side ([14, Nordqvist, 2026](29_references.md#source-14)).

**On Europe and T5.** As a statement about where lithography tools are made, the sentence is supported at E4 and E5, with qualitative corroboration at E2 from the ECA ("key competitive advantage", not "only"); the control and export decisions that affect the tools are not tested beyond the ECA's sentence. For IP the same standard gives the same result: Arm is a United Kingdom company controlled by SoftBank, and its cores need export licences under United States and United Kingdom controls. For data-centre accelerator volume the sentence is supported only by absence in the evidence base built for this chapter, with the search stated above, and it is not secure: Axelera AI accelerators appear in two documented AI Factory systems, with no volume stated, beside NVIDIA hardware in all three. The Chips Act has no 20 percent figure, and the ECA finds its strategy very unlikely to be sufficient for the Decision's target. Whether the Chips Act and the compute programmes will change the picture is *speculation*, since no source in the ledger estimates their effect. T5 is open here: dependencies appear as sourced facts, a sole supplier of optics, export controls on IP and tools, and public AI Factory systems built on NVIDIA hardware, and their effect on delivery time or cost is not measured.

**For buyers.** Three filed production steps (H100, Blackwell, Blackwell Ultra, the last dated by derivation) and one vendor-reported step in an unaudited release (Vera Rubin NVL72) fall between fiscal 2023 and the third quarter of fiscal 2027, at most four years and nine months (the book's arithmetic). That is data for T3, tested in Chapter 17, and it means a claim about a generation needs its date recorded before it is used. *Expected*, on Amazon's own statement, capital expenditure will "meaningfully increase in 2027" ([399, Amazon, 2026](29_references.md#source-399)); the book makes no forecast of its own.

### Across the usage modes

The usage modes are those of *AI Governance*, Chapter 2 ([2, Nordqvist, 2026](29_references.md#source-2)). As in Chapter 2, the table maps each mode to likely workload classes and the ledger term most exposed. The readings are the book's inferences, not findings of a source, and none is quantified in this chapter.

| Mode | Likely dominant classes | Ledger term most exposed | What the demand growth meant (the book's reading) |
|---|---|---|---|
| Mode 0 Ambient AI | W2 and W3 in short calls; W5 on devices | Euro per call, as a price | Absorbed inside products; the buyer sees a price, not the ledger |
| Mode 1 Conversational assistants | W3 at interactive latency | Tokens per second per user | The mode of the ChatGPT launch of 30 November 2022 (E4), a documented launch that coincides with the revenue rise |
| Mode 2 Embedded workplace assistants | W2 with long context, W4 | Time to first token and euro per million tokens | Inference per employee, bought as a feature; workforce effects are outside this book (*AI Boss* ([7, Nordqvist, 2026](29_references.md#source-7))) |
| Mode 3 Agentic work tools | W3, long context | Joules and euro per task | More model calls per task, so demand counted in tokens, not users |
| Mode 4 Built AI applications | W1 (small), W2 to W4 | The full ledger line | The organisation meets the build, buy or rent decision of this book |
| Mode 5 Autonomous production agents | W2 and W3 at volume | Euro per task and tokens per second per accelerator | Continuous load that raises the value of utilisation |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`. The inferences below are the book's reading, not rules.* Nordvik Region has no data centre of its own and runs most of its workloads on a regional shared-services platform and a public cloud contract; its heaviest work uses a national or EuroHPC allocation. First, its demand (W2 and W3 at interactive latency, W4, W5 in hospital imaging, small W1) is bought through channels with their own dates, so a contract naming a generation and a delivery date would protect it better than one naming a product line. Second, the AI Factories may be an access route to an allocation, but eligibility was not examined, and the three documented systems are NVIDIA-based with European inference accelerators in two, so a request should ask about the installed hardware of the site concerned. Third, a claim-dating record for each hardware claim in a tender would help meet its procurement and data-residency constraints.

Hansa Mutual runs a hybrid: agents and assistants in a commercial cloud inside the Union, a fixed-size inference estate in German colocation, and a research cluster for training and catastrophe-model work. An estate in colocation is bought into one generation, and NVIDIA's filings and release show four production steps in under five years, so the book reads refresh as a planning input (Chapter 21). A vendor's statement that the newest generation is shipping is E4, not a delivery date. Compute used by entities outside the Union sits in a separate arrangement under export-control review; because Arm's export-licence statement concerns the IP of host CPUs, the book suggests that the review look at a chip's IP origin as well as its silicon (*AI Export Control*; Chapter 20).

## Summary

The history of AI hardware is an argument about the end of free speedup. Dennard scaling kept power density constant as dimensions fell, and between about 2004 and 2012, depending on the measure, it ended. Single-thread integer performance growth in the Hennessy and Patterson figure fell from 52 to about 3 percent a year, and the energy of data movement explained why specialisation paid. AlexNet used the arithmetic throughput of the GPU of its day, and, in the book's reading, the V100, the first TPU and the A100 each raised arithmetic throughput at L1 Silicon.

For T0 the chapter finds support only in a weaker form. Sources put memory (L2 Memory) beside arithmetic in 2012 and 2015, and GPT-3 records memory as a design reason; the order L1, L2, L3 is the book's reading, the step to L3 Interconnect rests on one vendor post, and L4 Facility and L5 Energy are tested in Part V. The sources give peaks and company statements, so the token ledger cannot yet say what each step did to the cost of a token. The counter-position is answered only in part: on one vision task algorithmic efficiency gained 44 times against 11 times for Moore's law.

For Europe, the Chips Act has no 20 percent figure; the target is in Decision (EU) 2022/2481, Article 4(1), point (2)(b), and the ECA says the strategy is very unlikely to be sufficient for it. The sentence is supported for where lithography tools are made, qualified for IP (Arm is a United Kingdom company controlled by SoftBank), and, for data-centre accelerator volume, supported only by absence in the evidence base built for this chapter, with Axelera AI as a European accelerator in two documented AI Factory systems. T5 is open: dependencies are visible in the sources, and their effect is not measured here. Chapter 4 turns to the GPU and gives the specifications behind the generations that this chapter only dated.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Boss.* The Transformed Architecture, Book 7, published at aiboss.geon.se. ([7, Nordqvist, 2026](29_references.md#source-7))
3. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
4. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
5. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. and Polosukhin, I. (2017).** *Attention Is All You Need.* 31st Conference on Neural Information Processing Systems (NIPS 2017); arXiv:1706.03762 (v7, 2 August 2023). ([203, Vaswani et al., 2017](29_references.md#source-203))
6. **Kaplan, J., McCandlish, S. et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361 (v1, 23 January 2020). ([208, Kaplan et al., 2020](29_references.md#source-208))
7. **Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556 (v1, 29 March 2022). ([209, Hoffmann et al., 2022](29_references.md#source-209))
8. **Mattson, P., Cheng, C., Coleman, C., et al. (2020).** *MLPerf Training Benchmark.* Proceedings of the 3rd MLSys Conference, Austin, TX (arXiv:1910.01500v3). ([231, Mattson et al., 2020](29_references.md#source-231))
9. **Dennard, R.H., Gaensslen, F.H., Yu, H.-N., Rideout, V.L., Bassous, E. and LeBlanc, A.R. (1974).** *Design of ion-implanted MOSFET's with very small physical dimensions.* IEEE Journal of Solid-State Circuits, SC-9(5), pp. 256-268. ([301, Dennard et al., 1974](29_references.md#source-301))
10. **Bohr, M. (2007).** *A 30 year retrospective on Dennard's MOSFET scaling paper.* IEEE Solid-State Circuits Society Newsletter, 12(1), pp. 11-13. ([302, Bohr, 2007](29_references.md#source-302))
11. **Moore, G.E. (1965).** *Cramming more components onto integrated circuits.* Electronics, 19 April 1965, pp. 114-117; reprinted in Proceedings of the IEEE, 86(1), January 1998, pp. 82-85. ([303, Moore, 1965](29_references.md#source-303))
12. **Moore, G.E. (1975).** *Progress in digital integrated electronics.* Technical Digest, International Electron Devices Meeting, IEEE, 1975, pp. 11-13; reprinted in IEEE Solid-State Circuits Society Newsletter, 20(3), September 2006. ([304, Moore, 1975](29_references.md#source-304))
13. **Hennessy, J.L. and Patterson, D.A. (2019).** *A new golden age for computer architecture.* Communications of the ACM, 62(2), pp. 48-60. ([305, Hennessy & Patterson, 2019](29_references.md#source-305))
14. **Esmaeilzadeh, H., Blem, E., St. Amant, R., Sankaralingam, K. and Burger, D. (2011).** *Dark silicon and the end of multicore scaling.* Proceedings of the 38th International Symposium on Computer Architecture (ISCA '11). ([307, Esmaeilzadeh et al., 2011](29_references.md#source-307))
15. **Horowitz, M. (2014).** *Computing's energy problem (and what we can do about it).* 2014 IEEE International Solid-State Circuits Conference (ISSCC), Digest of Technical Papers, Session 1 (Plenary), 1.1, pp. 10-14. ([308, Horowitz, 2014](29_references.md#source-308))
16. **Dally, W.J., Turakhia, Y. and Han, S. (2020).** *Domain-specific hardware accelerators.* Communications of the ACM, 63(7), pp. 48-57. ([309, Dally et al., 2020](29_references.md#source-309))
17. **Thompson, N.C. and Spanuth, S. (2018).** *The decline of computers as a general purpose technology: why deep learning and the end of Moore's law are fragmenting computing.* Working paper, MIT and RWTH Aachen, November 2018 (the version later published in Communications of the ACM, 64(3), 2021, was not opened). ([310, Thompson & Spanuth, 2018](29_references.md#source-310))
18. **Hernandez, D. and Brown, T.B. (2020).** *Measuring the algorithmic efficiency of neural networks.* arXiv:2005.04305 [cs.LG], 8 May 2020. ([311, Hernandez & Brown, 2020](29_references.md#source-311))
19. **Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z.C., Atkinson, D., Thompson, N. and Sevilla, J. (2024).** *Algorithmic progress in language models.* arXiv:2403.05812 [cs.CL], 9 March 2024. ([312, Ho et al., 2024](29_references.md#source-312))
20. **Sevilla, J. and Roldán, E. (2024).** *Training compute of frontier AI models grows by 4-5x per year.* Epoch AI, report of 28 May 2024. ([314, Sevilla & Roldán, 2024](29_references.md#source-314))
21. **Epoch AI (2026).** *Trends in AI* (dashboard, page marked "Updated Nov. 5, 2026"). Epoch AI. ([315, Epoch AI, 2026](29_references.md#source-315))
22. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy AI Supercomputer HammerHAI.* Press release, 16 March 2026. ([316, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-316))
23. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Boost AI Capabilities with IT4LIA AI Factory.* Press release, 22 April 2026. ([317, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-317))
24. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU signs contract for MeluXina-AI, a new AI-optimised supercomputer for the Luxembourg AI Factory.* Press release, 22 July 2026. ([318, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-318))
25. **European Commission (2026).** *2026 State of the Digital Decade package.* Shaping Europe's digital future, page last updated 24 November 2026. ([319, European Commission, 2026](29_references.md#source-319))
26. **Lindholm, E., Nickolls, J., Oberman, S. and Montrym, J. (2008).** *NVIDIA Tesla: A Unified Graphics and Computing Architecture.* IEEE Micro, 28(2), pp. 39-55 (DOI 10.1109/MM.2008.31). ([321, Lindholm et al., 2008](29_references.md#source-321))
27. **NVIDIA (2007).** *NVIDIA CUDA Compute Unified Device Architecture: Programming Guide, Version 1.0 (23 June 2007).* NVIDIA Corporation. ([322, NVIDIA, 2007](29_references.md#source-322))
28. **NVIDIA (2026).** *CUDA Toolkit Archive.* NVIDIA Developer (page as of 2026-12-04, listing CUDA Toolkit 1.0 as June 2007). ([323, NVIDIA, 2026](29_references.md#source-323))
29. **Murray, B. (2026).** *CUDA at 20: How the Platform Transformed Scientific Computing.* NVIDIA Blog, 16 November 2026. ([324, Murray, 2026](29_references.md#source-324))
30. **Raina, R., Madhavan, A. and Ng, A. Y. (2009).** *Large-scale deep unsupervised learning using graphics processors.* Proceedings of the 26th International Conference on Machine Learning (ICML), Montreal, pp. 873-880. ([326, Raina et al., 2009](29_references.md#source-326))
31. **Krizhevsky, A., Sutskever, I. and Hinton, G. E. (2012).** *ImageNet Classification with Deep Convolutional Neural Networks.* Advances in Neural Information Processing Systems 25 (NIPS 2012). ([327, Krizhevsky et al., 2012](29_references.md#source-327))
32. **Chetlur, S., Woolley, C., Vandermersch, P., Cohen, J., Tran, J., Catanzaro, B. and Shelhamer, E. (2014).** *cuDNN: Efficient Primitives for Deep Learning.* arXiv:1410.0759 (v1 3 October 2014, v3 18 December 2014). ([328, Chetlur et al., 2014](29_references.md#source-328))
33. **NVIDIA (2017).** *NVIDIA Tesla V100 GPU Architecture: The World's Most Advanced Data Center GPU.* White paper WP-08608-001_v1.1, August 2017. NVIDIA Corporation. ([329, NVIDIA, 2017](29_references.md#source-329))
34. **NVIDIA (2017).** *NVIDIA Launches Revolutionary Volta GPU Platform, Fueling Next Era of AI and High Performance Computing.* Press release, 10 May 2017. NVIDIA Newsroom. ([330, NVIDIA, 2017](29_references.md#source-330))
35. **Micikevicius, P., Narang, S., Alben, J., Diamos, G., Elsen, E., Garcia, D., Ginsburg, B., Houston, M., Kuchaiev, O., Venkatesh, G. and Wu, H. (2018).** *Mixed Precision Training.* International Conference on Learning Representations (ICLR 2018); arXiv:1710.03740 (v3 15 February 2018). ([331, Micikevicius et al., 2018](29_references.md#source-331))
36. **Jouppi, N. P., Young, C., Patil, N., Patterson, D. et al. (2017).** *In-Datacenter Performance Analysis of a Tensor Processing Unit.* Proceedings of the 44th International Symposium on Computer Architecture (ISCA), Toronto; arXiv:1704.04760. ([332, Jouppi et al., 2017](29_references.md#source-332))
37. **Dean, J. and Hölzle, U. (2017).** *Build and train machine learning models on our new Google Cloud TPUs.* Google Blog, 17 May 2017. ([333, Dean & Hölzle, 2017](29_references.md#source-333))
38. **Jouppi, N. P., Kurian, G., Li, S., Ma, P., Nagarajan, R., Nai, L., Patil, N., Subramanian, S., Swing, A., Towles, B., Young, C., Zhou, X., Zhou, Z. and Patterson, D. (2023).** *TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings.* ISCA 2023; arXiv:2304.01433 (v1 4 April 2023, v3 20 April 2023). ([334, Jouppi et al., 2023](29_references.md#source-334))
39. **Wang, S. and Kanwar, P. (2019).** *BFloat16: The secret to high performance on Cloud TPUs.* Google Cloud Blog, 23 August 2019. ([335, Wang & Kanwar, 2019](29_references.md#source-335))
40. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU Architecture: Unprecedented Acceleration at Every Scale.* White paper, V1.0. NVIDIA Corporation. ([337, NVIDIA, 2020](29_references.md#source-337))
41. **NVIDIA (2020).** *NVIDIA's New Ampere Data Center GPU in Full Production.* Press release, 14 May 2020. NVIDIA Newsroom. ([338, NVIDIA, 2020](29_references.md#source-338))
42. **Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J. et al. (2020).** *Language Models are Few-Shot Learners.* arXiv:2005.14165 (v1 28 May 2020). ([339, Brown et al., 2020](29_references.md#source-339))
43. **SiPearl (2026).** *Rhea1 brought to life, one giant leap for EU sovereignty.* Press release, 26 May 2026. ([340, SiPearl, 2026](29_references.md#source-340))
44. **SiPearl (2026).** *SiPearl delivers the first Rhea1 CPUs to Bull for integration into JUPITER.* Press release, 22 September 2026. ([341, SiPearl, 2026](29_references.md#source-341))
45. **Graphcore (2024).** *Graphcore joins SoftBank Group to build next generation of AI compute.* Graphcore, 11 July 2024. ([342, Graphcore, 2024](29_references.md#source-342))
46. **NVIDIA (2022).** *NVIDIA Introduces Grace CPU Superchip.* Press release, 22 March 2022. ([343, NVIDIA, 2022](29_references.md#source-343))
47. **European Commission (2026).** *European Chips Act (fact page).* Digital strategy, page last updated 4 November 2026. ([346, European Commission, 2026](29_references.md#source-346))
48. **European Commission (2026).** *Proposal for the Chips Act 2.0.* Digital strategy, published 3 June 2026. ([347, European Commission, 2026](29_references.md#source-347))
49. **Walshe, B. (2015).** *A Brief History of Arm: Part 1.* Arm Community blog, 21 April 2015. ([349, Walshe, 2015](29_references.md#source-349))
50. **Arm Editorial Team (2026).** *The official history of Arm.* Arm Newsroom (page dated 24 March 2026). ([351, Arm Editorial Team, 2026](29_references.md#source-351))
51. **Furber, S. (2017).** *Microprocessors: the engines of the digital age.* Proceedings of the Royal Society A, 473(2199), 20160893. DOI: 10.1098/rspa.2016.0893. ([352, Furber, 2017](29_references.md#source-352))
52. **Arm Holdings plc (2026).** *Annual Report on Form 20-F for the fiscal year ended 31 March 2026.* U.S. Securities and Exchange Commission, file number 001-41800. ([353, Arm Holdings plc, 2026](29_references.md#source-353))
53. **ASML Holding N.V. (2026).** *ASML Annual Report 2025: Strategic report section.* ASML (PDF created 24 February 2026). ([354, ASML, 2026](29_references.md#source-354))
54. **imec and ASML (2024).** *Imec and ASML open joint High NA EUV Lithography Lab offering an early development platform to the leading-edge semiconductor ecosystem.* Press release, Leuven and Veldhoven, 3 June 2024. ([356, imec and ASML, 2024](29_references.md#source-356))
55. **European Parliament and Council of the European Union (2023).** *Regulation (EU) 2023/1781 of 13 September 2023 establishing a framework of measures for strengthening Europe's semiconductor ecosystem and amending Regulation (EU) 2021/694 (Chips Act).* Official Journal of the European Union, L 229, 18.9.2023, p. 1. ([358, European Union, 2023](29_references.md#source-358))
56. **European Parliament and Council of the European Union (2022).** *Decision (EU) 2022/2481 of 14 December 2022 establishing the Digital Decade Policy Programme 2030.* Official Journal of the European Union, L 323, 19.12.2022, p. 4. ([359, European Union, 2022](29_references.md#source-359))
57. **European Court of Auditors (2025).** *Special report 12/2025: The EU's strategy for microchips. Reasonable progress in its implementation but the Chips Act is very unlikely to be sufficient to reach the overly ambitious Digital Decade target.* Publications Office of the European Union (report adopted by Chamber II on 26 February 2025). ([360, European Court of Auditors, 2025](29_references.md#source-360))
58. **Council of the European Union (2024).** *Council Regulation (EU) 2024/1732 of 17 June 2024 amending Regulation (EU) 2021/1173 as regards a EuroHPC initiative for start-ups in order to boost European leadership in trustworthy artificial intelligence.* Official Journal of the European Union, L, 19.6.2024. ([361, Council of the European Union, 2024](29_references.md#source-361))
59. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 of 16 January 2026 amending Regulation (EU) 2021/1173 on establishing the European High Performance Computing Joint Undertaking.* Official Journal of the European Union, L, 19.1.2026. ([362, Council of the European Union, 2026](29_references.md#source-362))
60. **European High Performance Computing Joint Undertaking (2025).** *The EuroHPC JU Selects Six Additional AI Factories to Expand Europe's AI Capabilities.* Press release, 10 October 2025. ([363, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-363))
61. **European High Performance Computing Joint Undertaking (2026).** *Call for tenders for the selection of Artificial Intelligence Gigafactory Consortia and the establishment of AI Gigafactories.* EuroHPC JU call page (notices updated 5 and 25 November 2026). ([364, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-364))
62. **Varadarajan, R., Koch-Weser, I., Richard, C., Fitzgerald, J., Singh, J., Thornton, M., Casanova, R. and Isaacs, D. (2024).** *Emerging Resilience in the Semiconductor Supply Chain.* Boston Consulting Group and Semiconductor Industry Association, May 2024. ([365, Varadarajan et al., 2024](29_references.md#source-365))
63. **OpenAI (2022).** *Introducing ChatGPT.* OpenAI, 30 November 2022. ([366, OpenAI, 2022](29_references.md#source-366))
64. **NVIDIA (2022).** *NVIDIA Announces Hopper Architecture, the Next Generation of Accelerated Computing.* NVIDIA Newsroom, press release, 22 March 2022. ([368, NVIDIA, 2022](29_references.md#source-368))
65. **NVIDIA (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform.* NVIDIA Newsroom, press release, 13 November 2023. ([369, NVIDIA, 2023](29_references.md#source-369))
66. **NVIDIA (2024).** *NVIDIA Blackwell Platform Arrives to Power a New Era of Computing.* NVIDIA Newsroom, press release, 18 March 2024. ([370, NVIDIA, 2024](29_references.md#source-370))
67. **NVIDIA Corporation (2023).** *Annual Report on Form 10-K for the fiscal year ended January 29, 2023.* U.S. Securities and Exchange Commission, filed 24 February 2023. ([371, NVIDIA Corporation, 2023](29_references.md#source-371))
68. **NVIDIA Corporation (2025).** *Annual Report on Form 10-K for the fiscal year ended January 26, 2025.* U.S. Securities and Exchange Commission, filed 26 February 2025. ([372, NVIDIA Corporation, 2025](29_references.md#source-372))
69. **NVIDIA Corporation (2026).** *Annual Report on Form 10-K for the fiscal year ended January 25, 2026.* U.S. Securities and Exchange Commission, filed 25 February 2026. ([373, NVIDIA Corporation, 2026](29_references.md#source-373))
70. **NVIDIA (2024).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2025.* NVIDIA Newsroom, press release, 28 August 2024. ([374, NVIDIA, 2024](29_references.md#source-374))
71. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027.* NVIDIA Newsroom, press release, 17 November 2026. ([375, NVIDIA, 2026](29_references.md#source-375))
72. **Google Cloud (2026).** *Cloud TPU release notes.* Google Cloud Documentation (page state as retrieved 2026-12-04). ([379, Google Cloud, 2026](29_references.md#source-379))
73. **Amazon Web Services (2019).** *Introducing Amazon EC2 Inf1 Instances, high performance and the lowest cost machine learning inference in the cloud.* AWS What's New, posted 3 December 2019. ([380, AWS, 2019](29_references.md#source-380))
74. **Amazon Web Services (2022).** *Announcing Amazon EC2 Trn1 instances for high-performance, cost-effective deep learning training.* AWS What's New, posted 10 October 2022. ([381, AWS, 2022](29_references.md#source-381))
75. **Amazon Web Services (2024).** *Amazon EC2 Trn2 instances are generally available.* AWS What's New, posted 3 December 2024. ([382, AWS, 2024](29_references.md#source-382))
76. **Amazon Web Services (2025).** *Announcing Amazon EC2 Trn3 UltraServers for faster, lower-cost generative AI training.* AWS What's New, posted 2 December 2025. ([383, AWS, 2025](29_references.md#source-383))
77. **Microsoft (2026).** *Maia 200: The AI accelerator built for inference.* Official Microsoft Blog, 26 January 2026. ([385, Microsoft, 2026](29_references.md#source-385))
78. **Meta (2024).** *Introducing Our Next Generation Infrastructure for AI.* Meta Newsroom, 10 April 2024. ([386, Meta, 2024](29_references.md#source-386))
79. **Meta (2026).** *Expanding Meta's Custom Silicon to Power Our AI Workloads.* Meta Newsroom, 11 March 2026. ([387, Meta, 2026](29_references.md#source-387))
80. **AMD (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series.* AMD press release, 6 December 2023. ([388, AMD, 2023](29_references.md#source-388))
81. **AMD (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025.* AMD press release, 12 June 2025 (updated 20 October 2025). ([389, AMD, 2025](29_references.md#source-389))
82. **AMD (2026).** *AMD Reports Third Quarter 2026 Financial Results.* AMD press release, 3 November 2026. ([390, AMD, 2026](29_references.md#source-390))
83. **Intel (2025).** *Intel to Expand AI Accelerator Portfolio with New GPU.* Intel Newsroom, 14 October 2025. ([392, Intel, 2025](29_references.md#source-392))
84. **European Union (2024).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), Article 51, consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union, Cellar. ([393, European Union, 2024](29_references.md#source-393))
85. **Alphabet Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission, filed 5 February 2026. ([394, Alphabet, 2026](29_references.md#source-394))
86. **Amazon.com, Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission, filed 6 February 2026. ([395, Amazon, 2026](29_references.md#source-395))
87. **Amazon.com, Inc. (2026).** *Quarterly Report on Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission, filed 30 October 2026. ([399, Amazon, 2026](29_references.md#source-399))
