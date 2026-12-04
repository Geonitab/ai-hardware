# Operating, securing and retiring AI hardware {#operating-securing-and-retiring-ai-hardware}

Hardware that has been chosen, housed and powered still has to be run, defended and taken out of service, and each activity puts a different part of the token ledger at risk. This chapter concerns **L1 Silicon** and **L2 Memory**, where interruptions, silent corruption and residual data originate, and **L4 Facility** and **L5 Energy**, where power events, water use and the end of a rack's life land. It concerns the **token ledger** in operation (Chapter 2 defines it: tokens per second per user, per accelerator and per rack, joules per token at the wall and at the meter, and euro per million tokens, each at a stated model, precision, context length and latency), the evidence grades **E1** to **E5**, and the **binding constraint**, which at operating scale is often the failure rate of the fleet and the behaviour of the grid connection and not the arithmetic of the chip. It tests **T3** (the replacement cycle against the building) and **T5** (dependency: firmware, attestation and vendor-run services as architectural risk), and touches **T2**. Everything is defensive: attacks appear by class and are met by control, and no step, payload or proof of concept is given.

*Research question: Which operating, security and retirement controls does AI hardware need at the scale and tenancy a European organisation runs it, and which of them rest on evidence too thin to build on?*

*Answer in brief: At scale interruption is the normal state, so the ledger counts goodput and names its definition; silent data corruption is a defect of the ledger that benchmarks miss; the attack surface is layered and each layer has a class and a control; confidential computing on accelerators is mature for some threat models and workloads and not for others; isolation is a ladder climbed by tenant trust; and retirement is a security, export and circularity event with a thin public record. For T3 the operating side is supported and the replacement cycle is open; for T5 dependency is supported at firmware and attestation and open for AMD.*

![Lifecycle of AI hardware from procurement to retirement, with the control at each stage](images/diagram_23_operating_lifecycle.png)

*Figure 23.1: The lifecycle of an accelerator estate from procurement to retirement, with the control that belongs to each stage.*

## The argument in eight propositions

1. At scale interruption is the normal state, so the useful unit is goodput and not utilisation, and the ledger must say which definition it uses.
2. Silent data corruption is a defect of the ledger and not only of reliability; accelerator evidence is thin and benchmarks miss defective devices.
3. The ledger in operation can be observed from tokens at the API, power at the device and the facility meter, and job state, but no source gives wall-level joules per token for a fleet, so every term needs a stated boundary.
4. The attack surface is layered, and each layer has a class of weakness and a control that maps to NIS 2, the Cyber Resilience Act and, for Hansa Mutual, DORA.
5. Confidential computing on accelerators is mature for some threat models and workloads and not for others.
6. Multi-tenant isolation is a ladder and not a switch; the rung is chosen by tenant trust.
7. Retirement is a security, export and circularity event, and the public record on all three is thin.
8. Power and water events are operating risks of the facility.

## Interruption is the normal state (Proposition 1)

The best-documented large run is Meta's pre-training of Llama 3 405B on up to 16,000 H100 GPUs. In a 54-day snapshot the operator recorded 466 job interruptions, 47 planned and 419 unexpected ([2301, Llama Team & AI @ Meta, 2024](29_references.md#source-2301)). The unexpected ones average 7.8 a day, one every 3.1 hours (the book's arithmetic, E5; the paper gives no per-day figure). The operator attributes about 78 per cent to confirmed or suspected hardware issues and reports that manual intervention was needed only three times: the run survived because recovery was automated, not because failure was rare. Its Table 5 counts 148 faulty GPUs, 72 HBM3 memory events, 54 software bugs and 35 network switch or cable events as the largest causes; the six GPU-related categories sum to 268, or 64.0 per cent of 419 (derived). The printed percentage column is inconsistent with the counts (148 of 419 is 35.3 per cent, printed as 30.1), so this chapter uses counts. The source is an operator-reported result in a preprint-grade model paper (E4) for one run and one window, not a fleet-independent failure rate; no source opened for this chapter gives one.

Peer-reviewed cluster data show the dependence on job size. Meta's research clusters (11 months, about four million jobs, over 150 million A100 GPU hours) give a mean time to failure of 7.9 hours for 1,024-GPU jobs against 47.7 days for 8-GPU jobs, about two orders of magnitude lower. The authors project 1.8 hours for 16,384-GPU jobs and 0.23 hours for 131,072-GPU jobs from a model validated only to 512 servers on one cluster: both are projections, and the second is an extrapolation (E2) ([2302, Kokolis et al., 2025](29_references.md#source-2302)). Their cluster failure rate moves between about 2.5 and 17.5 failures per 1,000 node-days as drivers and health checks change; that basis differs from job-level MTTF and is not converted here.

| Source | Scale and period | Finding | Grade |
|---|---|---|---|
| Acme, Shanghai AI Laboratory ([2303, Hu et al., 2024](29_references.md#source-2303)) | 4,704 A100, six months | Infrastructure failures took over 82% of GPU time of failed jobs but 11% of their count | E2, venue unconfirmed |
| MegaScale, ByteDance ([2304, Jiang et al., 2024](29_references.md#source-2304)) | Over 10,000 GPUs, weeks | More than 100 restarts; over 90% of faults recovered automatically | E4 |
| OPT-175B team notes ([2306, Meta AI & metaseq team, 2022](29_references.md#source-2306)) | 1,024 A100 | About 90 restarts; about two machines down a day | E4 |
| Delta, NCSA ([2305, Cui et al., 2025](29_references.md#source-2305)) | 1,056 A100 and H100, 2.5 years | Node availability 99.4% (A100) and 99.3% (H100), 9 to 10 minutes down a day; H100 memory errors 3.2 times more frequent per GPU but only 24% per GB; about 5% overprovisioning needed for 99.9% job availability (emulation) | E2 |

Each row is one operator, one generation and one period. What carries across them is qualitative: failure scales with job size, one GPU failure can restart a synchronous job, and one straggler can slow thousands of GPUs ([2301, Llama Team & AI @ Meta, 2024](29_references.md#source-2301)).

### Goodput is not utilisation

If interruption is normal, utilisation cannot anchor the ledger. The sources define the productive fraction in five non-equivalent ways, and utilisation is itself at least three quantities:

| Measure | Definition as the authors give it | Grade |
|---|---|---|
| Effective training time, Meta ([2301, Llama Team & AI @ Meta, 2024](29_references.md#source-2301)) | Useful training time over elapsed time; above 90% reported | E4 |
| ETTR, Meta clusters ([2302, Kokolis et al., 2025](29_references.md#source-2302)) | Productive runtime over wallclock of a job run; includes queue time in a multi-tenant cluster | E2 |
| Effective training time, ByteDance ([2304, Jiang et al., 2024](29_references.md#source-2304)) | Iterations times iteration time over total training time | E4 |
| ML Productivity Goodput, Google ([2317, Wongpanich et al., 2025](29_references.md#source-2317)) | Scheduling times Runtime times Program Goodput; work since the last checkpoint does not count | E4 |
| MFU, PaLM ([2318, Chowdhery et al., 2022](29_references.md#source-2318)) | Observed tokens per second over the theoretical maximum at peak FLOPs, forward and backward only; 46.2% for PaLM 540B | E2 (definition), E4 (result) |
| Scheduler allocation ([2302, Kokolis et al., 2025](29_references.md#source-2302)) | 83% and 85% on two clusters | E2 |
| Driver-reported GPU utilisation ([2303, Hu et al., 2024](29_references.md#source-2303)) | Share of time a kernel runs; median 97% and 99% in Acme, against 48% and 4% in two other traces; the authors call it a weak indicator | E2 |
| Hardware utilisation of GPUs in use ([2319, Jeon et al., 2019](29_references.md#source-2319)) | About 52% in a 2017-era trace, where about 30% of jobs were killed or failed | E2 |

The ledger therefore names its goodput definition, states what counts as productive and as elapsed, and never compares figures across definitions.

## Silent data corruption is a defect of the ledger (Proposition 2)

A silent data corruption is a fault that produces erroneous output without triggering hardware detection (E3) ([2311, George et al., 2025](29_references.md#source-2311)). In the ledger it is a defect and not an interruption: a failed job stops and is counted, whereas a corrupted one keeps producing tokens that are billed, reported and trusted. Production evidence is mostly from CPUs. Google reports "mercurial cores" at the order of a few per several thousand machines, declines to give exact rates, and expects accelerators to show the same problem (E2) ([2307, Hochschild et al., 2021](29_references.md#source-2307)). Meta's testing across hundreds of thousands of machines detected hundreds of faulty CPUs (E4) ([2308, Dixit et al., 2021](29_references.md#source-2308)).

On accelerators the evidence is recent and from one operator. ByteDance's OSDI 2026 study of 23 defective GPUs found that standard microbenchmark isolation misses over 60 per cent of defective devices, that corruption often arises later with ageing and is data-dependent and unit-specific, and that ECC and thermal protections do not capture these logic-level flips (E2) ([2309, Zheng et al., 2026](29_references.md#source-2309)). An online detector in a production deployment of 3.5 times 10^7 GPU-hours identified 18 incidents and 13 faulty GPUs at 0.86 per cent overhead (E2) ([2310, Lei et al., 2026](29_references.md#source-2310)). Thirteen in 35 million GPU-hours is about 0.37 per million GPU-hours (E5), a detected count and so a lower bound from one operator. Six of Llama 3's 419 interruptions were attributed to it; undetected corruption is by definition not counted.

Two consequences follow. The OCP white paper notes that inference under tight correctness requirements is susceptible through faults in parameters or computation, and that in training a numerical fault may appear as loss divergence only after many iterations ([2311, George et al., 2025](29_references.md#source-2311)); no inference-specific rate exists in what was opened, and none is offered here. And the control is a combination: screening at acceptance and periodically, redundancy by replaying the workload that triggered a suspicion (which mitigated 40 production incidents in the ByteDance system), and end-to-end checks on results. Screening is necessary and not sufficient, since the same evidence shows that benchmarks miss defective devices.

## Observing the token ledger in operation (Proposition 3)

Chapter 2 defines the token ledger and Chapter 15 holds the record; this section concerns the instruments that feed it once a system runs. Three observation points exist.

**Tokens at the API.** OpenTelemetry's generative-AI conventions define token counts as monotonic counters of input and output tokens, where output includes reasoning tokens and input includes cached tokens. They warn that per-operation histograms are for percentiles and not for total usage or cost, and that summing token attributes over all spans double counts ([2315, OpenTelemetry, 2026](29_references.md#source-2315)). Decode latency is defined from request duration, time to first token and output tokens ([2314, OpenTelemetry, 2026](29_references.md#source-2314)). Both documents have the status Development, and names have moved: the earlier histogram `gen_ai.client.token.usage` is superseded by counters named `gen_ai.client.inference.usage.input_tokens` and `...output_tokens`, so a ledger that names the earlier metric as standard is out of date as of 2026-12-04.

**Power at the device and the meter.** NVIDIA's DCGM exposes board power (field 155), cumulative energy in millijoules (156), a GPU utilisation ratio (203), XID errors (230), ECC counts and row remapping, and profiling ratios such as tensor-pipe activity. Current field names differ from those of earlier releases and many dashboards (`DCGM_FI_DEV_BOARD_POWER_WATTS` against `DCGM_FI_DEV_POWER_USAGE`), and every value is GPU-reported and not wall power (E3) ([2312, NVIDIA, 2026](29_references.md#source-2312)). At the facility meter, ISO/IEC 30134-2 specifies PUE with three measurement categories, but the preview opened does not show where each measures, and a newer edition may have replaced the 2016 text ([2324, ISO/IEC, 2016](29_references.md#source-2324)).

**Job state.** Interruptions, restarts, queue time and checkpoint loss come from the scheduler; the dcgm-exporter publishes the device fields in the Prometheus format ([2313, NVIDIA, 2026](29_references.md#source-2313)).

What no source supplies is the join. MLPerf Power (more than 20 organisations, 1,841 measurements from 60 systems) counts compute, interconnect and cooling in principle, but at the 10,000-GPU scale estimates switches, states that measuring cooling power remains future work, and rejects PUE as a metric of ML system efficiency (E2) ([2316, Tschand et al., 2025](29_references.md#source-2316)). No source opened gives joules per token at the wall under a published method for an operating fleet; that is the researcher's finding from one pass (E5). A figure must therefore carry its boundary. With assumed inputs: if a node's GPUs report 5.0 kWh in an hour (18 MJ) and the gateway counts 9.0 million output tokens in that hour, the GPU-boundary figure is 2.0 J per token. Host CPUs, memory, network, conversion and cooling lie outside it, and multiplying by a facility PUE does not repair that, because PUE is a facility ratio and not a property of the GPU boundary.

The artefact for version control is a metrics definition: each ledger term mapped to a metric, a definer, a boundary and a maturity status. The long version is in Appendix A.

```yaml
metrics_definition:
  version: "2026-12-04"
  review: "quarterly, and at any driver, DCGM or OpenTelemetry version change"
  terms:
    - term: tokens_counted
      metric: gen_ai.client.inference.usage.output_tokens
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway; tokens as reported by software"
      maturity: "Development; names have changed"
    - term: decode_latency
      metric: "time per output token (histogram, seconds)"
      defined_by: "OpenTelemetry GenAI conventions [2314]"
      boundary: "request, decode phase"
      maturity: "Development"
    - term: tokens_per_second_per_accelerator
      metric: "tokens_counted / window_seconds / accelerator_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the accelerator count and whether idle devices are counted"
      maturity: "derived"
    - term: joules_per_token_gpu
      metric: "DCGM total energy (mJ) delta / tokens_counted delta"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "GPU board only; excludes host, network, conversion, cooling"
      maturity: "vendor documentation; field names differ by DCGM version"
    - term: joules_per_token_system
      metric: "system energy under the MLPerf Power method / tokens"
      defined_by: "MLPerf Power [2316]"
      boundary: "system as submitted; cooling excluded"
      maturity: "published method"
    - term: joules_per_token_meter
      metric: "facility energy at a named meter / tokens"
      defined_by: "ISO/IEC 30134-2 for PUE [2324]"
      boundary: "state meter, PUE category and share of the building it serves"
      maturity: "no source gives a published fleet method"
    - term: goodput
      metric: "one of: Meta ETTR, ByteDance effective time, Google MPG"
      defined_by: "[2302], [2304], [2317]"
      boundary: "name the definition; never compare across definitions"
      maturity: "authors' definitions; not interchangeable"
    - term: interruption_rate
      metric: "unexpected interruptions per day; MTTF by job size"
      defined_by: "[2301], [2302]"
      boundary: "one fleet and one health-check policy"
      maturity: "operator-defined"
    - term: euro_per_million_tokens
      metric: "cost model of Chapter 21 / tokens_counted"
      defined_by: "Chapter 21"
      boundary: "cost basis stated there"
      maturity: "derived"
```

## A layered attack surface (Proposition 4)

The attack surface of an AI host is the sum of layers that different suppliers own and different teams patch. Vendor bulletins are E3, discoverers' write-ups E4 and academic papers E2.

| Layer and class | Evidence found | Control | Hook |
|---|---|---|---|
| Container runtime and toolkit: a crafted image reaching the host | CVE-2024-0132 (bulletin 2024-09-25, CVSS 9.0 Critical, fixed in 1.16.2) and CVE-2025-23266 (bulletin 2025-07-15, 9.0 Critical, fixed in 1.17.8): two Critical flaws in one toolkit in ten months ([2325, NVIDIA Corporation, 2024](29_references.md#source-2325)), ([2327, NVIDIA Corporation, 2025](29_references.md#source-2327)), ([2328, Wiz Research, 2025](29_references.md#source-2328)); Intel's Gaudi runtime advisory INTEL-SA-01489 shows the class is not NVIDIA-specific ([2333, Intel Corporation, 2026](29_references.md#source-2333)) | Patch with evidence; no untrusted images on shared hosts; reassess vendor scores locally | NIS 2 Art 21(2)(e); DORA Art 9(4)(f) |
| Drivers | Three NVIDIA driver bulletins in 2026 (January, May, September) listing 5, 15 and 114 CVEs, none Critical in May or September; cause of the rise not stated ([2330, NVIDIA Corporation, 2026](29_references.md#source-2330)), ([2331, NVIDIA Corporation, 2026](29_references.md#source-2331)), ([2332, NVIDIA Corporation, 2026](29_references.md#source-2332)) | Machine-readable intake (CSAF, on GitHub from 2026-10-01); inventory-driven matching | NIS 2 Art 21(2)(e); DORA Art 9(4)(e), (f) |
| BMC and firmware: signature-verification bypass | Supermicro CVE-2025-7937 and CVE-2025-6198 (High, 7.2); no exploitation known to the vendor; needs high privileges, so exposure depends on who reaches the update path ([2340, Supermicro, 2025](29_references.md#source-2340)) | Segment management planes; hardened credentials ([2343, CISA and NSA, 2023](29_references.md#source-2343)); firmware resiliency ([2342, NIST, 2018](29_references.md#source-2342)); attestation standards ([2344, DMTF, 2025](29_references.md#source-2344)), ([2345, Trusted Computing Group, 2026](29_references.md#source-2345)) | NIS 2 Art 21(2)(d), (e), (i); CRA Art 13 (manufacturer) |
| Memory and side channels | GPUHammer flips in GDDR6 on an RTX A6000, none reported on an A100 or RTX 3080 ([2336, University of Toronto & SITH Lab, 2025](29_references.md#source-2336)); LeftoverLocals (CVE-2023-4969) on AMD, Apple and Qualcomm GPUs ([2334, Trail of Bits, 2024](29_references.md#source-2334)); GPU.zip through a browser graphics path, relevance to AI compute unproven ([2335, Wang et al., 2024](29_references.md#source-2335)) | System-level ECC (up to 10% slowdown, about 6% capacity on the A6000) ([2337, BleepingComputer, 2025](29_references.md#source-2337)); clear local memory; do not mix tenants of different trust on a device | NIS 2 Art 21(2)(e), (h) |
| Supply chain | Tampered, counterfeit or poorly built products ([2348, Boyens et al., 2022](29_references.md#source-2348)); ATLAS technique AML.T0010.000 ([2329, MITRE, 2025](29_references.md#source-2329)); 38 attack vectors against model weights ([2349, Nevo et al., 2024](29_references.md#source-2349)) | SBOM and hardware inventory; supplier criteria that include diversifying sources; firmware provenance | NIS 2 Art 21(2)(d), 21(3); CRA Annex I Part II |

The limits matter as much as the rows. Two Critical flaws in ten months are two data points and not a rate. The 2026 driver counts may be low, and NVIDIA states that its scores are averages to be reassessed locally. Container Device Interface mode, which avoided the 2024 flaws, was itself affected in 2025 before toolkit 1.17.5, and the choice of low-level runtime changes exposure to CVE-2025-23266, so neither is a standing mitigation. Wiz, the discoverer, warns that on multi-tenant infrastructure an escaped container could reach other customers' data and models; that is a reported consequence and not a measured incident. A secondary report of GPUThor says ECC does not remove the risk on four RTX workstation cards; the paper was not read, the data-centre parts tested showed no flips, and A100 and H100 were not tested ([2338, The Hacker News, 2026](29_references.md#source-2338)).

**A gap on AMD.** AMD's security-bulletin pages returned errors on every attempt, so no Instinct advisory was opened and this chapter says nothing about AMD patch cadence or firmware advisories. AMD appears only in vendor documentation and in LeftoverLocals, where AMD devices remained impacted at publication. A buyer should obtain AMD's advisory history directly before comparing it with NVIDIA's.

### What the law attaches to these controls

Chapter 22 owns the scope and dates of the instruments; here they serve as controls. NIS 2 Article 21(1) requires proportionate measures with an all-hazards approach, and Article 21(2) lists ten minimum measures, including supply chain security (d), security in acquisition, development and maintenance with vulnerability handling (e), effectiveness assessment (f), cryptography (h) and asset management (i) ([2275, European Union, 2022](29_references.md#source-2275)). Point (d) is limited to direct suppliers and the Directive names no accelerator vendors; that application is the book's reading. Article 22 lets the Cooperation Group, the Commission and ENISA assess critical ICT supply chains, and Article 21(3) requires entities to take results into account; the power is permissive, and no assessment of AI accelerators or semiconductors was found in this research, which is not proof that none exists. Article 23(4) sets the clocks: early warning in 24 hours, notification in 72 hours, a final report within one month. Sweden's Cybersäkerhetslag (2025:1506), in force since 15 January 2026, repeats the measures in 2 kap. 3 § and the clocks in 2 kap. 5, 6 and 8 §§ ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)). Implementing Regulation (EU) 2024/2690 asks cloud and data-centre providers for supplier criteria that include the ability to diversify sources ([2278, European Commission, 2024](29_references.md#source-2278)). A January 2026 simplification proposal is "Awaiting committee decision" (*observable*, 2026-12-04), so Articles 21 and 23 stand as adopted ([2293, European Parliament, 2026](29_references.md#source-2293)).

For the product, the Cyber Resilience Act places duties on the manufacturer: a support period of at least five years (Article 13(8)), security updates for at least ten years or the remaining support period, whichever is longer (Article 13(9)), vulnerability handling with a bill of materials (Annex I Part II), and 24-hour, 72-hour and final reporting under Article 14 ([2280, European Union, 2024](29_references.md#source-2280)). Under Article 71(2) reporting applies from 11 September 2026 and the main obligations from 11 December 2027; Article 69(2) leaves earlier products outside them unless substantially modified, and Article 69(3) applies Article 14 to them. Whether the Digital Omnibus alters these dates was not settled. Servers and accelerators are not listed categories in Annexes III and IV, which name microprocessors and ASICs with security-related functionality, hypervisors and container runtimes; whether a given data-centre processor with a trusted execution environment is listed is a classification question for the manufacturer ([2281, European Commission, 2025](29_references.md#source-2281)). The buyer's implication, the book's reading, is to ask each vendor now for the support-period end date, the bill of materials and the vulnerability policy, because the main obligations bind products placed from December 2027 (*expected*, on Article 71(2)) and hardware bought today mostly falls outside them.

For Hansa Mutual as an insurer, DORA (applying since 17 January 2025) gives the equivalent hooks ([2398, European Union, 2022](29_references.md#source-2398)). Article 8(4) and (6) require an inventory of ICT assets including hardware, updated on every major change, which is the legal basis for an accelerator inventory. Article 9(4)(e) and (f) require change management covering hardware and firmware and patch policies. Article 28(3) requires a register of information on ICT third-party arrangements and Article 28(8) exit strategies for critical or important functions; The authorities' first list of 19 designated critical providers (18 November 2025) names cloud and colocation providers and omits CoreWeave and NVIDIA, so a GPU cloud outside the list is not under direct oversight ([2399, ESAs, 2025](29_references.md#source-2399)). German national rules were not opened.

## Confidential computing on accelerators (Proposition 5)

The counter-position is that confidential computing on accelerators is mature enough for regulated workloads. It deserves its best statement first.

### The case for maturity

NVIDIA documents Hopper and Blackwell confidential computing as an extension of a confidential virtual machine on the CPU (AMD SEV-SNP or Intel TDX). CPU-to-GPU traffic crosses PCIe through encrypted bounce buffers, and keys sit where the hypervisor cannot read them and are destroyed at teardown or reset (E3) ([2350, NVIDIA, 2025](29_references.md#source-2350)). Blackwell adds encrypted NVLink for up to eight GPUs per virtual machine, and a standardised route (TDISP and IDE) removes the bounce buffer where CPU, GPU, switch and firmware support it ([2351, NVIDIA (n.d.), n.d.](29_references.md#source-2351)). These are vendor design statements and not independent tests. Microsoft announced general availability of Azure confidential virtual machines with H100 GPUs on 24 September 2024, initially in East US 2 and West Europe (E3) ([2357, Microsoft, 2024](29_references.md#source-2357)). Google Cloud documents confidential virtual machines with GPUs, but its page carries no general-availability label or date, so that status is unverified ([2358, Google Cloud, n.d.](29_references.md#source-2358)).

The measured cost can be low. A benchmark study on H100 and H200 GPUs reports average throughput overhead below 9 per cent (below 7 in its abstract) and near zero for the largest model, attributing it to encrypted CPU-GPU transfers and not to computation on the GPU: time to first token rose by 18.02 per cent on one model on H100 and 25.60 per cent on H200, against about 5 per cent for inter-token latency (E1 as a measurement under a described method, though a preprint and not a replication) ([2353, Zhu et al., 2024](29_references.md#source-2353)). The Commission's code of practice for general-purpose AI models with systemic risk lists confidential computing on attested hardware among measures "as appropriate" for the model and its physical infrastructure ([2204, European Commission, 2025](29_references.md#source-2204)), and Article 55(1)(d) of the AI Act requires adequate cybersecurity protection for both without naming a technique ([2201, European Union (2024 & consolidated 2026-07-27), 2024](29_references.md#source-2201)).

### The case against, and the limits

*Workload dependence.* A workload that swaps models in and out of one H100 virtual machine had latency about 20 to 30 per cent lower and throughput 45 to 70 per cent higher without protection, because model loading is the worst case for encrypted transfer (E2, abstract only) ([2354, Martínez Ibarra et al., 2025](29_references.md#source-2354)). A 2026 preprint on one H100 under Intel TDX reports throughput falling 17.7 and 21.1 per cent for two models at a fixed request rate, with time to first token up 21.8 and 27.8 per cent ([2355, Wang et al., 2026](29_references.md#source-2355)). Reported differences run from near zero to 45 to 70 per cent more throughput without protection: a property of workload, hardware and software version, quoted as the authors state it and not converted to one overhead.

*Threat model.* NVIDIA lists protection against PCIe and DDR interposers as a goal and basic physical attacks as in scope, and puts sophisticated physical attacks and denial of service out of scope ([2350, NVIDIA, 2025](29_references.md#source-2350)). The GPU mode depends on the CPU environment, and Intel and AMD say DRAM-interposer attacks lie outside the threat models of those environments. Three papers show what that scoping means: WireTap extracted an SGX attestation key on DDR4; Battering RAM, with a low-cost interposer on DDR4, reports breaking SEV-SNP attestation on fully patched systems; TEE.fail targets DDR5 and reports that extracted Intel attestation keys can relay NVIDIA GPU attestations from other devices, without breaking the GPU itself (E2, from the authors' project pages and not the papers) ([2361, Seto et al., 2025](29_references.md#source-2361)), ([2360, De Meulemeester et al., 2026](29_references.md#source-2360)), ([2359, Chuang et al., 2026](29_references.md#source-2359)). Battering RAM's page does not confirm that TDX is affected, and the chapter does not say it is. That a vendor treats basic physical attacks as in scope while its CPU dependency treats DRAM interposers as out of scope is the book's own synthesis of two sets of documents, each individually sourced, and the Confidential Computing Consortium's model counts bus monitoring as an in-scope basic physical attack ([2368, Confidential Computing Consortium, 2022](29_references.md#source-2368)).

*Interconnect.* In the Hopper multi-GPU mode, GPU-to-GPU NVLink traffic is not encrypted, and the mode is limited to eight-GPU, four-NVSwitch HGX systems; NVIDIA's release notes list no key rotation and an application crash on initialisation-vector exhaustion, so the feature set is still moving ([2351, NVIDIA (n.d.), n.d.](29_references.md#source-2351)).

*Assurance.* GPU attestation is offered as NRAS, a cloud service run by NVIDIA that logs the requester's IP address and GPU identity ([2352, NVIDIA (n.d.), n.d.](29_references.md#source-2352)); whether local verification can run without NVIDIA's reference and revocation services was not confirmed. RFC 9334 describes a processor-independent attestation architecture that in principle separates the verifier from the vendor ([2371, Birkholz et al., 2023](29_references.md#source-2371)), but that is an architecture and not a statement about any product. A peer-reviewed analysis of H100 confidential computing (MLSys 2026) found data paths that are not fully protected, among them metadata in plaintext shared memory, scrub pushbuffers signed but not encrypted and a possible transfer-size timing channel; it reports no demonstrated breach, tested one passed-through H100, and calls the system proprietary and difficult to inspect (E2) ([2356, Gu et al., 2026](29_references.md#source-2356)). RAND's 2024 report called GPU confidential computing "still nascent" and said that current implementations did not protect against physical attacks ([2349, Nevo et al., 2024](29_references.md#source-2349)); that is a mid-2024 position, over two years old, cited as history and not as the present state. The Bank for International Settlements' 2026 paper on trusted execution environments (which does not discuss GPUs) warns that vendor-specific attestation can create operational dependencies and that an outdated image left on an allow list can give a false sense of assurance ([2370, Fetzer et al., 2026](29_references.md#source-2370)).

*Sovereignty.* The Commission's Cloud Sovereignty Framework (levels SEAL-0 to SEAL-4) speaks of full control of data including encryption control, but the guidance read does not mention attestation or trusted execution, and the EU cloud certification scheme EUCS had not been adopted on 3 November 2025 ([2372, European Commission, 2026](29_references.md#source-2372)), ([2373, Bômont, 2025](29_references.md#source-2373)). A vendor-run attestation service would be a non-EU dependency to assess under those criteria; the inference is the book's. No GPU-level confidential computing for AMD Instinct was found, but AMD's primary pages were not opened, so that is an open question and not a finding.

### Conclusions: a decision rule for confidential computing on accelerators

The verdict is that the technique is mature for some threat models and workloads and not for others. The rule below is the book's own conclusion from the evidence.

1. Write the threat model first. If the adversary is software and logical access the operator does not control (a hypervisor, a host administrator, a co-tenant), the technique addresses it, and the evidence supports a pilot for regulated workloads.
2. If the adversary can reach the memory bus or interconnect physically (an insider at the facility, a compromised colocation tenant, a state with physical access), do not rely on the technique alone. Add physical controls and treat attestation as evidence to weigh, because the CPU dependency excludes that class in the vendors' own documents.
3. Do not use the Hopper multi-GPU mode where traffic between GPUs must stay confidential. For Blackwell's encrypted mode, confirm that the platform is on the supported list.
4. Decide who verifies. If the verifier is the vendor's service, record it as a dependency (T5) with an exit path, and count its availability in the service level.
5. Measure on the organisation's own workload, including time to first token and model-loading time, since the published range is wide.
6. Re-test at every driver and firmware release, and review the decision when a new peer-reviewed analysis appears.

Confidential computing is not a legal requirement. GDPR Article 32(1) names pseudonymisation and encryption of personal data among appropriate measures, chosen with regard to the state of the art, cost and risk ([2374, European Union, 2016](29_references.md#source-2374)); protecting data in use is therefore an architectural measure to justify in a risk assessment. This is an implication and not legal advice.

## Isolation is a ladder (Proposition 6)

Sharing an accelerator is a choice among mechanisms with different guarantees, and the documentation does not rank them. The order below, from least to most sharing, is the book's reading and not a measured ranking.

| Rung | What the vendor documents | What research or documentation adds |
|---|---|---|
| Dedicated device or node | One tenant per device | Removes device-level channels; host, BMC and network stay shared concerns |
| NVIDIA MIG | Up to seven instances; memory controllers, DRAM address buses, L2 cache banks and crossbar ports assigned uniquely to each; fault isolation and quality of service ([2363, NVIDIA (n.d.), n.d.](29_references.md#source-2363)) | In 2026, timing leakage across instances: an attacker in one can infer a victim's kernel launch patterns, not read its memory ([2367, Gu et al., 2026](29_references.md#source-2367)). Combination with confidential-computing mode not verified |
| AMD Instinct partitions | Partitions appear as independent GPUs, but all partitions in a socket share HBM, power and thermal budget and PCIe bandwidth ([2365, AMD (n.d.), n.d.](29_references.md#source-2365)) | No cache or fault isolation guarantee in the text read; marketing claims of full isolation were not opened |
| NVIDIA MPS | Fully isolated client address spaces, limited error containment (a fatal fault notifies all clients on those GPUs), same-user clients, a multiuser mode that drops isolation between users ([2364, NVIDIA (n.d.), n.d.](29_references.md#source-2364)) | Address isolation does not cover timing or fault effects |
| Time-slicing and vGPU | Not opened | Documentation not read, so not ranked; a vGPU Manager appears in the 2026 driver bulletins and is part of the patch surface |

Residual memory is a separate cross-tenant class: LeftoverLocals let a kernel read local memory left by another process on AMD, Apple and Qualcomm GPUs, with NVIDIA reporting itself not affected and vendor status given as of January 2024 only ([2334, Trail of Bits, 2024](29_references.md#source-2334)), ([2366, CERT Coordination Center, 2024](29_references.md#source-2366)). Earlier work showed that a spy sharing a GPU at fine granularity could infer a network's structure ([2339, Naghibijouybari et al., 2018](29_references.md#source-2339)).

The rung follows tenant trust, the book's rule. Workloads of one team under one data classification can share under MPS or time-slicing with patching and logging. Units of one organisation with different data classes belong on hardware partitions with residual-memory clearing and a patch policy that counts the toolkit and driver as part of the isolation. Tenants who are external or of unknown trust belong on dedicated devices or nodes, with confidential computing added where the threat model of the previous section applies.

## Retirement as a security, export and circularity event (Proposition 7)

### Sanitisation, and why the public record is thin

NIST SP 800-88 Revision 2 (September 2025) defines media sanitisation as rendering access to target data infeasible for a given level of effort, with three methods: clear, purge and destroy. For flash media overwriting is insufficient; cryptographic erase is a purge technique whose assurance depends on key strength and the absence of recoverable key copies. The scope includes volatile media, and for items with several memory types the guideline tells the reader to ask the vendor for a statement of volatility (E2) ([2375, Chandramouli & R. and Hibbard, 2025](29_references.md#source-2375)). It does not name high-bandwidth memory or accelerator boards, so applying it to them is the book's inference. No statement of volatility for a data-centre accelerator was found, and no vendor document found lists the persistent state of a GPU baseboard, a network card or a data-processing unit; that those hold persistent state is the book's inference.

| Item | What is documented | Limit |
|---|---|---|
| Hopper H100 ([2376, NVIDIA, 2023](29_references.md#source-2376)) | Firmware scrubs memory, registers and SRAM on function-level reset before handover; confidential-mode keys are ephemeral and wiped at teardown or reset | A mode transition, not a decommissioning guarantee in NIST's terms (E3) |
| DGX H100 and H200 ([2377, NVIDIA (n.d.), n.d.](29_references.md#source-2377)) | Secure deletion documented for the system SSDs; Secure Flash prevents unsigned firmware, it does not erase | Nothing on other persistent state on the page read |
| Dell PowerEdge ([2378, Dell Technologies, 2026](29_references.md#source-2378)) | System Erase covers BIOS, iDRAC, Lifecycle Controller data, vFlash, NVDIMM, controller cache and drives | One option leaves iDRAC rollback firmware in place; servers, not GPU baseboards |
| HPE ProLiant Gen11 ([2379, Hewlett Packard Enterprise (n.d.), n.d.](29_references.md#source-2379)) | Secure erase resets iLO, erases key NVRAM and NAND, removes TPM keys and, optionally, user data | Gen11 servers only |
| Drives, OCP white paper ([2380, Hands et al., 2022](29_references.md#source-2380)) | Most drives are destroyed at end of first use; purge enables a second use | E4; authors have a commercial interest in reuse |

For a regulated entity the contract carries the weight. DORA Article 30(2) requires contracts to state the locations of services and data processing and to ensure access, recovery and return of data on termination, and Article 30(3)(f) requires exit strategies with a transition period for critical or important functions ([2398, European Union, 2022](29_references.md#source-2398)). The text does not mention sanitisation; a deletion-evidence clause on exit is the book's inference.

### Resale is export

A retired accelerator sold outside the Union is an export. Under Regulation (EU) 2021/821 Article 2(2), "export" includes re-export within the meaning of the Union Customs Code, and Article 3(1) requires authorisation for dual-use items listed in Annex I ([2389, European Union, 2021](29_references.md#source-2389)). A text search of the consolidated Annex I (21 September 2026) found no entries 3A090 or 4A090, which are classification numbers of the United States regulations that *AI Export Control*, Chapter 6 treats. The EU entry that can catch computing hardware is 4A003.b, digital computers with an Adjusted Peak Performance above 70 Weighted TeraFLOPS; whether an accelerator board is a "digital computer" is a classification question for the exporter, and the search is the researcher's and not a legal opinion. Annex I is replaced by delegated act at intervals (Delegated Regulations (EU) 2025/2003 and 2026/1405 appear in the consolidated version), so a further update is *expected* and the current text must be checked before each sale. Cloud compute as an export is treated in *AI Export Control*, Chapter 8.

### Ecodesign, WEEE and the lives of machines

The Ecodesign servers Regulation (EU) 2019/424, Annex II point 1.2, requires joining techniques that allow disassembly of storage, memory, processors, expansion and graphics cards (from 1 March 2020), a secure data deletion functionality for all storage devices (from 1 March 2020), and the latest firmware available for at least eight years after the last unit is placed on the market, with free security updates for at least eight years (from 1 March 2021) ([2259, European Commission, 2019](29_references.md#source-2259)). Scope qualifies this. Servers with more than four sockets are excluded; servers with integrated accelerators and high-performance computing servers stay in scope but are excluded from the idle and active-state limits, and whether a given eight-GPU server is in scope turns on its configuration. The review due in March 2022 was late and no revision was found (absence of evidence, not proof of absence). Ecodesign Directive provisions continue for servers until 31 December 2026 under ESPR Article 79(1)(a)(i); the legal effect after that date is unresolved and the book does not say the Regulation lapses ([2260, European Union, 2024](29_references.md#source-2260)). A product passport for servers is *expected* only after a product-specific delegated act, and the 2025 working plan as read schedules none ([2261, European Commission, 2025](29_references.md#source-2261)). The WEEE Directive has applied to all electrical and electronic equipment since 15 August 2018, and Article 13 puts financing of treatment for non-household users on producers of equipment placed on the market from that date, unless agreements set other methods ([2262, European Union, 2012](29_references.md#source-2262)); whether data-centre equipment falls within the exclusion for large-scale fixed installations in Article 2(4) the text does not answer.

The figures in circulation have different boundaries:

| Figure | Boundary | Grade |
|---|---|---|
| 62 million tonnes e-waste worldwide in 2022; 22.3% documented as formally collected and recycled; 82 million tonnes and 20% projected for 2030 ([2390, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-2390)) | All e-waste, not data-centre equipment; the 2030 figures are a business-as-usual projection (*expected*, on the Monitor's basis) | E2 |
| EU WEEE collection rate 39% in 2024 against a 65% target, down from 48.6% in 2019 ([2391, European Environment Agency, 2026](29_references.md#source-2391)) | Other series and vintages differ | E2 |
| Microsoft met a 90% reuse-or-recycle goal in 2024 ([2392, Microsoft, 2025](29_references.md#source-2392)) | Weight-based: reuse counts 100% of weight, recycling is multiplied by an efficiency factor; not a share of servers redeployed | E4 |
| Google harvested over 7.5 million components in 2025 ([2393, Google, 2026](29_references.md#source-2393)) | A count of components; not comparable with the mass measure above | E4 |

No analysis specific to data-centre equipment waste was found, and national producer-responsibility rules were not opened.

How long a machine is kept is T3's question, and the sources give accounting estimates and not measured service lives. Chapter 21 owns the depreciation economics; the estimates are:

| Filer | Servers and network equipment, latest 10-K |
|---|---|
| Alphabet ([2381, Alphabet Inc, 2026](29_references.md#source-2381)) | Generally six years |
| Microsoft ([2382, Microsoft, 2026](29_references.md#source-2382)) | Two to six years |
| Meta ([2383, Meta, 2026](29_references.md#source-2383)) | 5.5 years for most, extended from 1 January 2025 |
| Amazon ([2384, Amazon, 2026](29_references.md#source-2384)) | A subset shortened from six to five years from 1 January 2025 |
| Oracle ([2385, Oracle Corporation, 2026](29_references.md#source-2385)) | One to six years, primarily six |
| CoreWeave ([2386, CoreWeave & Inc, 2026](29_references.md#source-2386)) | Six years, moved from five in 2023; warns that inability to redeploy older GPUs beyond contracted life could significantly affect results |

The 2025 changes ran in both directions. The one measured lifetime study is of Oak Ridge's Titan: over six years its GPUs began to fail from silver sulfide corrosion of a resistor, and failures correlated with heat dissipation and cooling-air transport (E2) ([2387, Shankar et al., 2020](29_references.md#source-2387)), ([2388, Oak Ridge National Laboratory, 2020](29_references.md#source-2388)). Those were Kepler-generation GPUs in one machine and do not transfer to current accelerators; they show only that service life can be shaped by a component and by the cooling design. For embodied carbon, a study by Google staff assumes a six-year life and finds embodied emissions about 10 per cent and operational about 90 per cent of an AI system's life-cycle emissions (operational about 70 per cent under market-based accounting), with embodied covering manufacturing and end of life (E4) ([2394, Schneider et al., 2025](29_references.md#source-2394)). The ratio depends on the assumed life.

## Power and water events (Proposition 8)

Training and inference estates are loads the grid can notice. Meta describes synchronous training as causing instant power fluctuations across the data centre on the order of tens of megawatts, and a diurnal 1 to 2 per cent throughput variation it attributes to mid-day temperatures; both are operator statements of magnitude ([2301, Llama Team & AI @ Meta, 2024](29_references.md#source-2301)). The North American Electric Reliability Corporation's review of 10 July 2024 reports that a 230 kV line fault led to customer-initiated loss of about 1,500 MW of voltage-sensitive load, exclusively of data-centre type, which operators had not anticipated. The mechanism was the data centres' own protection: they moved load to backup systems after six faults in 82 seconds, and a typical scheme counts three voltage disturbances in about a minute and holds the load off until manual reconnection; about 1,260 MW did not return for hours (E2) ([2321, North American Electric Reliability Corporation, 2025](29_references.md#source-2321)). The review does not name the state in the passages read, so only the Eastern Interconnection is named, and the share that was AI training is not stated. NERC's Level 3 alert (initial distribution 4 May 2026) asks transmission owners to use facility ride-through up to equipment capability, to install dynamic fault recorders and to obtain each facility's expected ramp rate in megawatts per minute and its use, for example AI training or inference; it concerns the United States bulk power system and is an alert and not a standard ([2322, North American Electric Reliability Corporation, 2026](29_references.md#source-2322)).

In Europe, ENTSO-E's position paper of 11 December 2025 describes data-centre demand with sudden spikes, drops and oscillatory patterns linked to AI training cycles and a tendency to disconnect in minor disturbances that may potentially remove several gigawatts; it recommends national connection requirements (ride-through, limits on load-induced oscillations, ramp limits) for data centres above 1 kV. It is a position paper and not law or a network code, and the requirement values were not read (E2) ([2323, ENTSO-E, 2025](29_references.md#source-2323)). The operating implication, the book's reading, is that the facility's protection settings, the scheduler's checkpoint behaviour and the connection agreement are one system; Chapter 18 treats the supply side.

Water is accounted by scope. Li and co-authors separate on-site cooling water (scope 1), off-site water for electricity (scope 2) and supply-chain water (scope 3), and estimate GPT-3 training in Microsoft's United States data centres at 5.4 million litres, 700,000 on site, an estimate excluding scope 3 and not a measurement. On-site evaporation is about 1 to 9 litres per kWh of server energy and off-site consumption about 3.1 litres per kWh of electricity (United States average), so the parts can be of similar size, and dry coolers use no on-site water but usually more cooling energy and so more scope-2 water (E2) ([2395, Li et al., 2025](29_references.md#source-2395)). These denominators differ from the WUE operators report, which Chapter 19 defines. In the 2025 Uptime Institute survey only 47 per cent of operators collect water-consumption data (E5, a self-reported survey) ([2396, Uptime Institute, 2025](29_references.md#source-2396)). Microsoft states that since August 2024 its new designs use closed-loop chip-level cooling that "consumes zero water for cooling", projecting over 125 million litres a year avoided per data centre against an evaporative design, with pilot sites in late 2027 (E4) ([2397, Microsoft, 2024](29_references.md#source-2397)). That is a vendor claim and projection (*expected*, on Microsoft's statement); the post notes a nominal rise in annual energy use, and zero cooling water on site does not remove scope-2 and scope-3 water. Chapters 16 and 19 own the cooling designs and Chapter 22 the reporting duties.

## From evidence to practice

### Across the usage modes

The table is the book's reading of the demand each mode places on operations and isolation, not a finding of a source.

| Usage mode | Operating demand | Isolation and security demand |
|---|---|---|
| Mode 0 Ambient AI | Small models and shared services; the provider absorbs interruptions | Dependency on the provider's firmware and attestation practice; little the buyer operates |
| Mode 1 Conversational assistants | Interactive latency; decode (W3) dominates; goodput counted at the API | Tenant separation in a shared service; residual-memory questions sit with the provider |
| Mode 2 Embedded workplace assistants | Steady, document-heavy prefill (W2) at modest scale | Data-classification boundaries between units; partition-level or dedicated separation for restricted data |
| Mode 3 Agentic work tools | Long contexts and bursty tool-driven calls; a restart appears to the user as a failed task | Code and tool execution next to GPU hosts; container-runtime patch level matters |
| Mode 4 Built AI applications | Fixed-size estates with measured ledgers; the metrics definition is a deliverable | Own hosts, BMCs and retirement duties; NIS 2 and, for insurers, DORA inventories |
| Mode 5 Autonomous production agents | High volume, continuous load, little human slack to catch a failed or corrupted result | Many concurrent agent sandboxes and tenants on shared accelerators; the isolation rung and reporting clocks are design inputs |

### Practical guide: operate the ledger and retire a rack

**Purpose.** Keep the token ledger honest while an estate runs, and retire a rack without leaving data, evidence gaps or an unlawful export behind.

**Roles.** Platform operations lead (runs the estate, owns the metrics definition); head of security (patching, management planes, isolation); asset manager (inventory); third-party risk manager (registers and exit plans, where DORA applies); legal counsel (export classification, contract clauses); procurement (vendor statements and clauses); the facility or colocation operator (physical access and power).

**Steps.** Numeric defaults are starting points to adapt to the contract, risk appetite and any works agreement; none comes from a source.

1. Fix the definitions. Keep the metrics definition in version control, with one goodput definition and a boundary for every energy term; review it quarterly and at every driver, DCGM or OpenTelemetry version change.
2. Collect three streams: gateway token counters, DCGM power and energy (default scrape 15 seconds) and facility energy from a named meter (default 15-minute resolution). Compute joules per token per window with its boundary.
3. Log every interruption with class, cause, job size and lost work; report interruptions per day and mean time to failure by job size weekly.
4. Screen for silent corruption at acceptance and on a schedule (default every 90 days), replay a sample of critical jobs on a second device, and quarantine on any mismatch.
5. Patch with evidence: take bulletins in machine-readable form, match them to the inventory and record the fix date and the verifying check. Default targets: Critical on hosts running third-party images within 7 days, High within 30, firmware within 90.
6. Segment management planes: keep the BMC and firmware update path off tenant networks, harden credentials, accept signed firmware only.
7. Choose the isolation rung per tenant trust and record it, with the reason, in a tenant register.
8. Decide on confidential computing by the rule in the conclusions of Proposition 5, and record decision, verifier and exit path in an AI Decision Record of the organisation's own range.
9. Start a retirement review at the planned refresh, the end of the vendor's support or firmware period, or repeated failure; check the contract for return, deletion and exit terms.
10. List every component with persistent state (accelerator baseboard, BMC, network card and data-processing unit, drives, host firmware, TPM), ask the vendor for a statement of volatility for each, and record "not provided" as a finding.
11. Choose the sanitisation method per component under NIST SP 800-88 Revision 2, verify it and keep the evidence.
12. Run the export and resale check with legal counsel: classification, destination, re-export and the current text of Annex I.
13. Update the registers (asset inventory, register of information, tenant register, ledger target) and confirm the treatment channel and producer financing under the WEEE rules.
14. Close the record and file the evidence.

**Definition of done.** Each retired asset has a signed record with a method and verification per component, a vendor volatility statement or a documented gap, an export decision and updated registers; the ledger target no longer counts its capacity; and the metrics definition in version control matches what the dashboards report.

### Worked example: retirement record and shared GPU service

*Illustrative. The scenario extends the profiles of Nordvik Region and Hansa Mutual and states nothing about a real organisation.*

**Hansa Mutual retires part of a fixed-size inference estate.** Suppose Hansa retires one tranche of the estate it runs in German colocation space in 2027. Its DORA position (Article 2(1)(n), unless Article 2(3) removes it) brings the inventory, change-management and third-party provisions above into play, and German rules were not opened. The record shows fields in the chapter's own illustrative format and gives no instruction for performing any step.

```yaml
retirement_record:
  record: RDR-HM-2301          # illustrative format of this chapter
  ledger_target: TKL-HM-2301   # capacity removed from the token ledger
  site: "German colocation, tranche 1"
  trigger: "planned refresh"
  assets:
    - asset: ACC-BASEBOARD-0001
      persistent_state: "firmware, vendor to state"
      volatility_statement: "requested; status not provided"
      method: "pending vendor statement"
      verified_by: ""
    - asset: BMC-0001
      persistent_state: "credentials, logs, firmware"
      method: "vendor reset and erase procedure"
      verified_by: "head of security delegate"
    - asset: SSD-0001
      persistent_state: "model weights, prompts, caches"
      method: "purge by cryptographic erase"
      verified_by: "asset manager"
  export_check:
    destination: "inside the Union"
    classification_reviewed: true
    authorisation_needed: "not if the item stays inside the Union"
  dora:
    inventory_updated: true         # Art 8(4), 8(6)
    change_record: "CHG-2027-0007"  # Art 9(4)(e)
    register_entry_updated: true    # Art 28(3)
    exit_data_return_clause: "applied"  # Art 30(2)(d)
  disposition: "resale to a reseller inside the Union"
  status: open
```

The baseboard row stays open because the vendor statement has not been given, and the example does not close it by assumption.

**Nordvik Region operates a shared-platform GPU service.** Nordvik has no data centre of its own. Suppose its regional shared-services platform offers a GPU service to the region's units: a citizen-facing assistant (W2 and W3), case-handling assistants and retrieval over records (W4), and occasional small fine-tuning (W1). The Cybersäkerhetslag (2025:1506), which the profile treats as applying to Nordvik as a region, brings the measures of 2 kap. 3 § (supply chain, acquisition and maintenance, cryptography) and the 24-hour, 72-hour and one-month clocks ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)). Whether an internal shared platform is a "cloud computing service" in the Directive's sense the text does not settle, and the supervisory authority for a region was not covered by what was read, so none is named. Under the Cybersäkerhetsförordning (2025:1507) the supervisor of digital infrastructure moves from the Post- och telestyrelsen to the Digitaliseringsmyndigheten on 1 January 2027 (*expected*, on the ordinance's dates) ([2277, Sveriges regering, 2025](29_references.md#source-2277)). The operating choices follow the chapter: the citizen-facing assistant and units with restricted health and social-care records sit on separate partitions or dedicated nodes, fine-tuning shares under MPS with logging, the toolkit and driver patch policy counts as part of the isolation, the BMC network is separate, and the metrics definition names the GPU boundary and the facility meter. A confidential-computing pilot is considered only for the restricted-records tenant, and only once the threat model confirms that the adversary is not physical.

### Nordvik Region and Hansa Mutual

Nordvik Region (about 6,000 employees, about 450,000 residents, Sweden) runs most workloads on a regional shared-services platform and a public cloud contract, so its exposure here is the platform it shares and the vendors behind it: isolation between units, patch policy, vendor attestation and the Cybersäkerhetslag. Hansa Mutual (about 9,500 employees, seven countries, Hamburg) runs a fixed-size inference estate in German colocation, a commercial cloud inside the Union and a research cluster, so its exposure is the DORA inventory, register and exit duties, the sanitisation and export check when hardware leaves a site, and attestation as a third-party dependency. Compute used by entities outside the Union sits in a separate arrangement under export-control review, to which the resale check applies. Both are illustrative, and the retirement scenario extends the profile of Hansa Mutual.

## Summary

This chapter concerned **L1 Silicon**, **L2 Memory**, **L4 Facility** and **L5 Energy**, the **token ledger** in operation, the evidence grades **E1** to **E5** and the **binding constraint**. At operating scale interruption is the normal state: Meta's Llama 3 snapshot recorded 419 unexpected interruptions in 54 days, and job-level mean time to failure falls with job size in peer-reviewed cluster data, so the ledger counts goodput and names its definition, of which the sources use at least five. Silent data corruption is a defect that benchmarks miss, with thin accelerator evidence and no inference-specific rate. The metrics definition gives every ledger term a boundary because no source gives wall-level joules per token for a fleet.

The attack surface is layered, and each layer has a class and a control tied to NIS 2 Article 21(2), the Cyber Resilience Act's Articles 13 and 14 for the manufacturer and, for Hansa Mutual, DORA Articles 8, 9 and 28. Confidential computing on accelerators is mature for software and logical-access threats on supported platforms and not for physical-access threats, for Hopper multi-GPU traffic or where an independent verifier is required. Isolation is a ladder whose rung follows tenant trust. Retirement has a thin public record: no statement of volatility for a data-centre accelerator was found, resale outside the Union is an export, and circularity figures use different units. Power and water events are operating risks, from the 1,500 MW load loss that NERC reviewed to water accounted by scope.

For T3, the replacement cycle against the building, the chapter supports one half and leaves the other open. It is supported that running the building and the grid connection is an operating risk a faster chip does not remove: the power event originated in the facility's own protection, synchronous load swings by tens of megawatts, and in the one measured lifetime study failures correlated with heat dissipation and cooling-air transport. It is open whether the replacement cycle is shorter than the building's life, because the sources give accounting lives of 5.5 to 6 years that moved in both directions in 2025 and are estimates and not service lives, and the one measured study concerns an old GPU generation. For T5, dependency as an architectural risk, the thesis is supported at firmware, attestation and the container toolkit: the buyer depends on vendor patch cadence, on a vendor-run attestation service whose local alternative is unconfirmed, and on a volatility statement that was not found. It is open for AMD, whose advisories and confidential-computing position were not opened, and open on whether the architecture of RFC 9334 can remove the dependency in a product. Chapter 24 takes the decision method that uses these controls as inputs.

## Sources

1. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models* (arXiv:2407.21783, v3, 23 November 2024). arXiv. ([2301, Llama Team & AI @ Meta, 2024](29_references.md#source-2301))
2. **Kokolis, A., Kuchnik, M., Hoffman, J., Kumar, A., Malani, P., Ma, F., DeVito, Z., Sengupta, S., Saladi, K. and Wu, C.-J. (2025).** *Revisiting Reliability in Large-Scale Machine Learning Research Clusters.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.21680. ([2302, Kokolis et al., 2025](29_references.md#source-2302))
3. **Hu, Q., Ye, Z., Wang, Z., Wang, G., Zhang, M., Chen, Q., Sun, P., Lin, D., Wang, X., Luo, Y., Wen, Y. and Zhang, T. (2024).** *Characterization of Large Language Model Development in the Datacenter* (arXiv:2403.07648, v2, 3 April 2024). arXiv. ([2303, Hu et al., 2024](29_references.md#source-2303))
4. **Jiang, Z., Lin, H., Zhong, Y. et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs* (arXiv:2402.15627, v1, 23 February 2024). arXiv. ([2304, Jiang et al., 2024](29_references.md#source-2304))
5. **Meta AI, metaseq team (2022).** *Chronicles of OPT development: OPT-175B training completed (final update).* GitHub, facebookresearch/metaseq. ([2306, Meta AI & metaseq team, 2022](29_references.md#source-2306))
6. **Cui, S., Patke, A., Nguyen, H., Ranjan, A., Chen, Z., Cao, P., Bauer, G., Bode, B., Di Martino, C., Jha, S., Narayanaswami, C., Sow, D. et al. (2025).** *Story of Two GPUs: Characterizing the Resilience of Hopper H100 and Ampere A100 GPUs.* SC '25: The International Conference for High Performance Computing, Networking, Storage and Analysis, St Louis, 16-21 November 2025; arXiv:2503.11901 (v4). ([2305, Cui et al., 2025](29_references.md#source-2305))
7. **Wongpanich, A., Oguntebi, T., Baiocchi Paredes, J., Wang, Y. E., Phothilimthana, P. M., Mitra, R., Zhou, Z., Kumar, N. and Janapa Reddi, V. (2025).** *Machine Learning Fleet Efficiency: Analyzing and Optimizing Large-Scale Google TPU Systems with ML Productivity Goodput* (arXiv:2502.06982, v2, 20 April 2025). arXiv. ([2317, Wongpanich et al., 2025](29_references.md#source-2317))
8. **Chowdhery, A., Narang, S., Devlin, J. et al. (2022).** *PaLM: Scaling Language Modeling with Pathways* (arXiv:2204.02311, v5, 5 October 2022). arXiv. ([2318, Chowdhery et al., 2022](29_references.md#source-2318))
9. **Jeon, M., Venkataraman, S., Phanishayee, A., Qian, J., Xiao, W. and Yang, F. (2019).** *Analysis of Large-Scale Multi-Tenant GPU Clusters for DNN Training Workloads.* Proceedings of the 2019 USENIX Annual Technical Conference, Renton, 10-12 July 2019. USENIX Association. ([2319, Jeon et al., 2019](29_references.md#source-2319))
10. **George, N., Dixit, H. D., Goksu, E. et al. (2025).** *Silent Data Corruption in AI* (version 1.1, 16 December 2025). Open Compute Project. ([2311, George et al., 2025](29_references.md#source-2311))
11. **Hochschild, P. H., Turner, P., Mogul, J. C., Govindaraju, R., Ranganathan, P., Culler, D. E. and Vahdat, A. (2021).** *Cores that don't count.* Proceedings of the Workshop on Hot Topics in Operating Systems (HotOS '21), 31 May to 2 June 2021. ACM. ([2307, Hochschild et al., 2021](29_references.md#source-2307))
12. **Dixit, H. D., Pendharkar, S., Beadon, M., Mason, C., Chakravarthy, T., Muthiah, B. and Sankar, S. (2021).** *Silent Data Corruptions at Scale* (arXiv:2102.11245). Facebook, Inc. ([2308, Dixit et al., 2021](29_references.md#source-2308))
13. **Zheng, W. et al. (2026).** *SDCs in the Wild: Characterizing and Diagnosing SDC-defective GPUs in Production LLM Training (Operational Systems).* Proceedings of the 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI '26), Seattle, 13-15 July 2026. USENIX Association. ([2309, Zheng et al., 2026](29_references.md#source-2309))
14. **Lei, K. et al. (2026).** *Safeguarding LLM Training at Scale: Online SDC Detection and Insights from 35 Million GPU Hours.* Proceedings of the 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI '26), Seattle, 13-15 July 2026. USENIX Association. ([2310, Lei et al., 2026](29_references.md#source-2310))
15. **OpenTelemetry (2026).** *Semantic conventions for generative AI inference token metrics* (status: Development). OpenTelemetry GenAI semantic conventions repository. ([2315, OpenTelemetry, 2026](29_references.md#source-2315))
16. **OpenTelemetry (2026).** *Semantic conventions for generative AI metrics* (status: Development). OpenTelemetry GenAI semantic conventions repository. ([2314, OpenTelemetry, 2026](29_references.md#source-2314))
17. **NVIDIA (2026).** *NVIDIA DCGM API reference: Field IDs.* NVIDIA Corporation. ([2312, NVIDIA, 2026](29_references.md#source-2312))
18. **ISO/IEC (2016).** *ISO/IEC 30134-2:2016, Information technology: Data centres: Key performance indicators: Part 2: Power usage effectiveness (PUE)* (preview pages). International Organization for Standardization and International Electrotechnical Commission. ([2324, ISO/IEC, 2016](29_references.md#source-2324))
19. **NVIDIA (2026).** *DCGM Exporter (dcgm-exporter).* GitHub, NVIDIA/dcgm-exporter. ([2313, NVIDIA, 2026](29_references.md#source-2313))
20. **Tschand, A., Rajan, A. T. R., Idgunji, S. et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from µWatts to MWatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.12032. ([2316, Tschand et al., 2025](29_references.md#source-2316))
21. **NVIDIA Corporation (2024).** *Security Bulletin: NVIDIA Container Toolkit, September 2024 (CVE-2024-0132, CVE-2024-0133).* NVIDIA PSIRT, product-security repository. ([2325, NVIDIA Corporation, 2024](29_references.md#source-2325))
22. **NVIDIA Corporation (2025).** *Security Bulletin: NVIDIA Container Toolkit, July 2025 (CVE-2025-23266, CVE-2025-23267).* NVIDIA PSIRT, product-security repository. ([2327, NVIDIA Corporation, 2025](29_references.md#source-2327))
23. **Wiz Research (2025).** *NVIDIAScape: critical NVIDIA AI vulnerability (CVE-2025-23266) in the NVIDIA Container Toolkit.* Wiz. ([2328, Wiz Research, 2025](29_references.md#source-2328))
24. **Intel Corporation (2026).** *INTEL-SA-01489: Gaudi Container Runtime Software Advisory.* Intel Product Security Center. ([2333, Intel Corporation, 2026](29_references.md#source-2333))
25. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, September 2026.* NVIDIA PSIRT, product-security repository. ([2330, NVIDIA Corporation, 2026](29_references.md#source-2330))
26. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, May 2026.* NVIDIA PSIRT, product-security repository. ([2331, NVIDIA Corporation, 2026](29_references.md#source-2331))
27. **NVIDIA Corporation (2026).** *NVIDIA product-security repository (security bulletins by year, 2026 folder).* NVIDIA PSIRT, GitHub. ([2332, NVIDIA Corporation, 2026](29_references.md#source-2332))
28. **Supermicro (2025).** *Vulnerability Disclosure: Supermicro BMC Firmware, September 2025 (CVE-2025-7937, CVE-2025-6198).* Supermicro Product Security. ([2340, Supermicro, 2025](29_references.md#source-2340))
29. **CISA and NSA (2023).** *CISA and NSA Release Joint Guidance on Hardening Baseboard Management Controllers (BMCs).* Cybersecurity and Infrastructure Security Agency, 14 June 2023. ([2343, CISA and NSA, 2023](29_references.md#source-2343))
30. **National Institute of Standards and Technology (2018).** *Platform Firmware Resiliency Guidelines.* NIST Special Publication 800-193. ([2342, NIST, 2018](29_references.md#source-2342))
31. **DMTF (2025).** *Security Protocol and Data Model (SPDM) Specification, version 1.4.0, DSP0274.* Distributed Management Task Force, 15 May 2025. ([2344, DMTF, 2025](29_references.md#source-2344))
32. **Trusted Computing Group (2026).** *DICE Architectures work group (Device Identifier Composition Engine).* Trusted Computing Group. ([2345, Trusted Computing Group, 2026](29_references.md#source-2345))
33. **University of Toronto, SITH Lab (2025).** *GPUHammer: Rowhammer attacks on GPU memories are practical* (USENIX Security 2025). Project page. ([2336, University of Toronto & SITH Lab, 2025](29_references.md#source-2336))
34. **Trail of Bits (2024).** *LeftoverLocals: Listening to LLM responses through leaked GPU local memory.* Trail of Bits blog, 16 January 2024. ([2334, Trail of Bits, 2024](29_references.md#source-2334))
35. **Wang, Y., Paccagnella, R., Gang, Z., Vasquez, W. R., Kohlbrenner, D., Shacham, H. and Fletcher, C. W. (2024).** *GPU.zip: On the Side-Channel Implications of Hardware-Based Graphical Data Compression.* Project page of the authors. ([2335, Wang et al., 2024](29_references.md#source-2335))
36. **BleepingComputer (2025).** *NVIDIA issues guidance to defend GDDR6 GPUs against Rowhammer.* BleepingComputer, 11 July 2025. ([2337, BleepingComputer, 2025](29_references.md#source-2337))
37. **Boyens, J., Smith, A., Bartol, N., Winkler, K., Holbrook, A. and Fallon, M. (2022).** *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations.* NIST Special Publication 800-161 Rev. 1 (the NIST page states this version was withdrawn on 1 November 2024 and superseded by an updated Rev. 1; cite the update). ([2348, Boyens et al., 2022](29_references.md#source-2348))
38. **MITRE (2025).** *MITRE ATLAS (Adversarial Threat Landscape for AI Systems), data distribution ATLAS.yaml, version 5.6.0 (marked deprecated in its header).* MITRE ATLAS, atlas-data repository. ([2329, MITRE, 2025](29_references.md#source-2329))
39. **Nevo, S., Lahav, D., Karpur, A., Bar-On, Y., Bradley, H. A. and Alstott, J. (2024).** *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models.* RAND Corporation, report RR-A2849-1. ([2349, Nevo et al., 2024](29_references.md#source-2349))
40. **The Hacker News (2026).** *GPUThor: Rowhammer defeats ECC on NVIDIA workstation GPUs.* The Hacker News, August 2026. ([2338, The Hacker News, 2026](29_references.md#source-2338))
41. **European Parliament and Council of the European Union (2022).** *Directive (EU) 2022/2555 of 14 December 2022 on measures for a high common level of cybersecurity across the Union (NIS 2 Directive).* Official Journal of the European Union, L 333. ([2275, European Union, 2022](29_references.md#source-2275))
42. **Sveriges riksdag (2025).** *Cybersäkerhetslag (2025:1506).* Svensk författningssamling, issued 11 December 2025. ([2276, Sveriges riksdag, 2025](29_references.md#source-2276))
43. **European Commission (2024).** *Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024 laying down rules for the application of Directive (EU) 2022/2555 as regards technical and methodological requirements of cybersecurity risk-management measures and further specification of the cases in which an incident is considered to be significant with regard to DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers, managed security service providers, providers of online market places, of online search engines and of social networking services platforms, and trust service providers.* Official Journal of the European Union, L, 18.10.2024. ([2278, European Commission, 2024](29_references.md#source-2278))
44. **European Parliament (2026).** *Procedure file 2026/0012(COD): Amending the NIS 2 Directive as regards simplification measures and alignment with the Cybersecurity Act 2.* Legislative Observatory. ([2293, European Parliament, 2026](29_references.md#source-2293))
45. **European Parliament and Council of the European Union (2024).** *Regulation (EU) 2024/2847 of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act).* Official Journal of the European Union, L, 20.11.2024. ([2280, European Union, 2024](29_references.md#source-2280))
46. **European Commission (2025).** *Commission Implementing Regulation (EU) 2025/2392 of 28 November 2025 on the technical description of the categories of important and critical products with digital elements pursuant to Regulation (EU) 2024/2847.* Official Journal of the European Union, L, 1.12.2025. ([2281, European Commission, 2025](29_references.md#source-2281))
47. **European Parliament and Council (2022).** *Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA), consolidated version 02022R2554-20221227.* Publications Office of the European Union. ([2398, European Union, 2022](29_references.md#source-2398))
48. **European Supervisory Authorities (EBA, EIOPA, ESMA) (2025).** *List of designated critical ICT third-party service providers (CTPPs) under DORA, 18 November 2025.* ESMA. ([2399, ESAs, 2025](29_references.md#source-2399))
49. **NVIDIA (2025).** *NVIDIA Secure AI with Blackwell and Hopper GPUs, White Paper WP-12554-001_v1.3 (August 2025).* NVIDIA Corporation. ([2350, NVIDIA, 2025](29_references.md#source-2350))
50. **NVIDIA (n.d.).** *Confidential Computing release notes, R590 TRD1 (CUDA Toolkit 13.1, Data Center GPU Driver 590.48.01).* NVIDIA Corporation. ([2351, NVIDIA (n.d.), n.d.](29_references.md#source-2351))
51. **Microsoft (2024).** *General availability: Azure confidential VMs with NVIDIA H100 Tensor Core GPUs (Azure Confidential Computing blog, 24 September 2024).* Microsoft Tech Community. ([2357, Microsoft, 2024](29_references.md#source-2357))
52. **Google Cloud (n.d.).** *Create a Confidential VM instance with GPU.* Google LLC. ([2358, Google Cloud, n.d.](29_references.md#source-2358))
53. **Zhu, J., Yin, H., Deng, P., Almeida, A. and Zhou, S. (2024).** *Confidential Computing on NVIDIA Hopper GPUs: A Performance Benchmark Study.* arXiv:2409.03992 (v4, 5 November 2024). ([2353, Zhu et al., 2024](29_references.md#source-2353))
54. **European Commission, AI Office (2025).** *General-Purpose AI Code of Practice, Safety and Security Chapter (final version, 10 July 2025).* European Commission. ([2204, European Commission, 2025](29_references.md#source-2204))
55. **European Union (2024, consolidated 2026-07-27).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union. ([2201, European Union (2024 & consolidated 2026-07-27), 2024](29_references.md#source-2201))
56. **Martínez Ibarra, A., Stephen, J. J., González Vidal, A., Jayaram, K. R. and Skarmeta Gómez, A. F. (2025).** *Performance of Confidential Computing GPUs.* arXiv:2505.16501; accepted at IEEE ICDCS 2025. ([2354, Martínez Ibarra et al., 2025](29_references.md#source-2354))
57. **Wang, W., Waqas, A. H. and Smith, B. (2026).** *Benchmarking Confidential GPU Inference on NVIDIA H100 under Intel TDX.* arXiv:2607.19353 (v1, submitted 20 May 2026). ([2355, Wang et al., 2026](29_references.md#source-2355))
58. **Seto, A., Duran, O. K., Amer, S., Chuang, J., Genkin, D., van Schaik, S. and Garman, C. (2025).** *WireTap.* Project page for the paper at ACM CCS 2025. ([2361, Seto et al., 2025](29_references.md#source-2361))
59. **De Meulemeester, J., Oswald, D., Verbauwhede, I. and Van Bulck, J. (2026).** *Battering RAM.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([2360, De Meulemeester et al., 2026](29_references.md#source-2360))
60. **Chuang, J., Seto, A., Berrios, N., van Schaik, S., Garman, C. and Genkin, D. (2026).** *TEE.fail.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([2359, Chuang et al., 2026](29_references.md#source-2359))
61. **Confidential Computing Consortium (2022).** *A Technical Analysis of Confidential Computing, v1.3 (November 2022).* The Linux Foundation. ([2368, Confidential Computing Consortium, 2022](29_references.md#source-2368))
62. **NVIDIA (n.d.).** *NVIDIA Remote Attestation Service (NRAS): introduction.* NVIDIA Corporation. ([2352, NVIDIA (n.d.), n.d.](29_references.md#source-2352))
63. **Birkholz, H., Thaler, D., Richardson, M., Smith, N. and Pan, W. (2023).** *Remote ATtestation procedureS (RATS) Architecture.* RFC 9334, Internet Engineering Task Force. ([2371, Birkholz et al., 2023](29_references.md#source-2371))
64. **Gu, Z., Valdez, E., Ahmed, S., Stephen, J. J., Le, M., Jamjoom, H., Zhao, S. and Lin, Z. (2026).** *Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing.* arXiv:2507.02770 (v2, 17 April 2026; MLSys 2026). ([2356, Gu et al., 2026](29_references.md#source-2356))
65. **Fetzer, C., Georg, C.-P., Ho, J., Kruger, B., Wetzel, J. and Demski, J. (2026).** *Trusted execution environments for central banks.* BIS Papers No 173, Bank for International Settlements, September 2026. ([2370, Fetzer et al., 2026](29_references.md#source-2370))
66. **European Commission (2026).** *Cloud Sovereignty Framework: Implementation guidance.* Publications of the European Commission (framework first presented 20 October 2025). ([2372, European Commission, 2026](29_references.md#source-2372))
67. **Bômont, C. (2025).** *Technical or political? When a cloud certification scheme divides Europe.* EUISS Brief, European Union Institute for Security Studies, 3 November 2025. ([2373, Bômont, 2025](29_references.md#source-2373))
68. **European Parliament and Council (2016).** *Regulation (EU) 2016/679 (General Data Protection Regulation), Article 32.* Official Journal of the European Union. ([2374, European Union, 2016](29_references.md#source-2374))
69. **NVIDIA (n.d.).** *NVIDIA Multi-Instance GPU User Guide: Introduction.* NVIDIA Corporation. ([2363, NVIDIA (n.d.), n.d.](29_references.md#source-2363))
70. **Gu, C., Levine, R., Zhang, Z., Sorensen, T. and Guo, Y. (2026).** *Behind Bars: A Side-Channel Attack on NVIDIA MIG Cache Partitioning Using Memory Barriers.* USENIX Security Symposium 2026. ([2367, Gu et al., 2026](29_references.md#source-2367))
71. **AMD (n.d.).** *GPU partitioning (AMD SMI documentation).* Advanced Micro Devices, Inc. ([2365, AMD (n.d.), n.d.](29_references.md#source-2365))
72. **NVIDIA (n.d.).** *Multi-Process Service: when to use MPS.* NVIDIA Corporation. ([2364, NVIDIA (n.d.), n.d.](29_references.md#source-2364))
73. **CERT Coordination Center (2024).** *VU#446598: GPU kernel implementations susceptible to memory leak (LeftoverLocals).* Carnegie Mellon University. ([2366, CERT Coordination Center, 2024](29_references.md#source-2366))
74. **Naghibijouybari, H., Neupane, A., Qian, Z. and Abu-Ghazaleh, N. (2018).** *Rendered Insecure: GPU Side Channel Attacks are Practical.* ACM Conference on Computer and Communications Security (CCS 2018). ([2339, Naghibijouybari et al., 2018](29_references.md#source-2339))
75. **Chandramouli, R. and Hibbard, E. A. (2025).** *Guidelines for Media Sanitization (NIST Special Publication 800-88 Revision 2).* National Institute of Standards and Technology. ([2375, Chandramouli & R. and Hibbard, 2025](29_references.md#source-2375))
76. **NVIDIA (2023).** *Confidential Compute on NVIDIA Hopper H100 (white paper WP-11459-001, version 1.0).* NVIDIA Corporation. ([2376, NVIDIA, 2023](29_references.md#source-2376))
77. **NVIDIA (n.d.).** *NVIDIA DGX H100/H200 User Guide: Security (Secure Data Deletion).* NVIDIA Corporation. ([2377, NVIDIA (n.d.), n.d.](29_references.md#source-2377))
78. **Dell Technologies (2026).** *iDRAC9: How to Use RACADM systemerase to Erase Server Data and Components (knowledge base article 000460243).* Dell Technologies. ([2378, Dell Technologies, 2026](29_references.md#source-2378))
79. **Hewlett Packard Enterprise (n.d.).** *Secure System Erase (iLO Redfish services supplement document).* HPE Server Management Portal. ([2379, Hewlett Packard Enterprise (n.d.), n.d.](29_references.md#source-2379))
80. **Hands, J., Bangert, F., Steck, L., van der Hoeven, A., Warbiany, B. and Cottrell, G. (2022).** *Data Sanitization for the Circular Economy (white paper, revision 1.0, version 1.0).* Open Compute Project Foundation. ([2380, Hands et al., 2022](29_references.md#source-2380))
81. **European Parliament and Council (2021).** *Regulation (EU) 2021/821 setting up a Union regime for the control of exports, brokering, technical assistance, transit and transfer of dual-use items (recast), consolidated version of 21 September 2026.* Publications Office of the European Union. ([2389, European Union, 2021](29_references.md#source-2389))
82. **European Commission (2019).** *Commission Regulation (EU) 2019/424 laying down ecodesign requirements for servers and data storage products, consolidated version of 2021-05-01.* Official Journal of the European Union. ([2259, European Commission, 2019](29_references.md#source-2259))
83. **European Parliament and Council (2024).** *Regulation (EU) 2024/1781 establishing a framework for the setting of ecodesign requirements for sustainable products (ESPR).* Official Journal of the European Union. ([2260, European Union, 2024](29_references.md#source-2260))
84. **European Commission (2025).** *Communication on the Ecodesign for Sustainable Products and Energy Labelling Working Plan 2025-2030, COM(2025) 187 final, 16 April 2025.* Publications Office of the European Union. ([2261, European Commission, 2025](29_references.md#source-2261))
85. **European Parliament and Council (2012).** *Directive 2012/19/EU on waste electrical and electronic equipment (WEEE), consolidated version of 2024-04-08.* Official Journal of the European Union. ([2262, European Union, 2012](29_references.md#source-2262))
86. **International Telecommunication Union and United Nations Institute for Training and Research (2024).** *The Global E-waste Monitor 2024.* ITU and UNITAR. ([2390, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-2390))
87. **European Environment Agency (2026).** *Waste electrical and electronic equipment (WEEE) collection rate indicator (European zero pollution dashboards).* EEA. ([2391, European Environment Agency, 2026](29_references.md#source-2391))
88. **Microsoft (2025).** *Four pillars of a successful circular datacenter hardware program (Circularity white paper, April 2025).* Microsoft. ([2392, Microsoft, 2025](29_references.md#source-2392))
89. **Google (2026).** *Our operations (sustainability progress: data centre circularity and waste).* Google. ([2393, Google, 2026](29_references.md#source-2393))
90. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025 (Note 1, Summary of Significant Accounting Policies).* U.S. Securities and Exchange Commission. ([2381, Alphabet Inc, 2026](29_references.md#source-2381))
91. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended 30 June 2026.* U.S. Securities and Exchange Commission (filed 2026-07-29; text read in a third-party copy, see ledger). ([2382, Microsoft, 2026](29_references.md#source-2382))
92. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025.* U.S. Securities and Exchange Commission. ([2383, Meta, 2026](29_references.md#source-2383))
93. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025 (Note 1).* U.S. Securities and Exchange Commission. ([2384, Amazon, 2026](29_references.md#source-2384))
94. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended 31 May 2026 (property, plant and equipment note, XBRL page R15).* U.S. Securities and Exchange Commission. ([2385, Oracle Corporation, 2026](29_references.md#source-2385))
95. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025.* CoreWeave investor relations (copy of the filing of 2026-03-02). ([2386, CoreWeave & Inc, 2026](29_references.md#source-2386))
96. **Shankar, M., Ostrouchov, G., Maxwell, D., Rogers, J., Ashraf, R. and Engelmann, C. (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (data and code for the SC20 paper).* Oak Ridge National Laboratory, OSTI. ([2387, Shankar et al., 2020](29_references.md#source-2387))
97. **Oak Ridge National Laboratory (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (research highlight).* Oak Ridge National Laboratory. ([2388, Oak Ridge National Laboratory, 2020](29_references.md#source-2388))
98. **Schneider, I., Xu, H., Benecke, S., Patterson, D., Huang, K., Ranganathan, P. and Elsworth, C. (2025).** *Life-Cycle Emissions of AI Hardware: A Cradle-To-Grave Approach and Generational Trends.* arXiv:2502.01671. ([2394, Schneider et al., 2025](29_references.md#source-2394))
99. **North American Electric Reliability Corporation (2025).** *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions* (published 8 January 2025). NERC. ([2321, North American Electric Reliability Corporation, 2025](29_references.md#source-2321))
100. **North American Electric Reliability Corporation (2026).** *Level 3 Alert, Essential Action to Industry: Computational Load Modeling, Studies, Instrumentation, Commissioning, Operations, Protection, and Control* (initial distribution 4 May 2026). NERC. ([2322, North American Electric Reliability Corporation, 2026](29_references.md#source-2322))
101. **ENTSO-E (2025).** *ENTSO-E position on the need for national connection requirements to ensure EU power system stability* (approved 11 December 2025, System Development Committee). ENTSO-E. ([2323, ENTSO-E, 2025](29_references.md#source-2323))
102. **Li, P., Yang, J., Islam, M. A. and Ren, S. (2025).** *Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models.* arXiv:2304.03271 (v5, 26 March 2025; accepted by Communications of the ACM). ([2395, Li et al., 2025](29_references.md#source-2395))
103. **Uptime Institute (2025).** *Uptime Institute Global Data Center Survey 2025 (Keynote Report 180).* Uptime Institute. ([2396, Uptime Institute, 2025](29_references.md#source-2396))
104. **Microsoft (2024).** *Sustainable by design: Next-generation datacenters consume zero water for cooling.* Microsoft Cloud blog, 9 December 2024. ([2397, Microsoft, 2024](29_references.md#source-2397))
105. **Sveriges regering (2025).** *Cybersäkerhetsförordning (2025:1507).* Svensk författningssamling, issued 11 December 2025. ([2277, Sveriges regering, 2025](29_references.md#source-2277))
