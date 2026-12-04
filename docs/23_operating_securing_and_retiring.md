# Operating, securing and retiring AI hardware {#operating-securing-and-retiring-ai-hardware}

Hardware that has been chosen, housed, and powered still has to be run, defended, and taken out of service, and each activity puts a different part of the token ledger at risk. This chapter concerns **L1 Silicon** and **L2 Memory**, where interruptions, silent corruption, and residual data originate, and **L4 Facility** and **L5 Energy**, where power events, water use, and the end of a rack's life land. It concerns the **token ledger** in operation (Chapter 2 defines it: tokens per second per user, per accelerator, and per rack, joules per token at the wall and at the meter, and euro per million tokens, each at a stated model, precision, context length, and latency), the evidence grades **E1** to **E5**, and the **binding constraint**, the layer that limits a system now. The failure rate of the fleet is an operating loss within L1 and L2, not a layer. It tests **T3** (the replacement cycle against the building) and **T5** (dependency: firmware, attestation, and vendor-run services as architectural risk), and touches **T2**. Everything is defensive: attacks appear by class and are met by control, with no step, payload, or proof of concept.

*Research question: Which operating, security and retirement controls does AI hardware need, which of them does the published evidence support at the scale at which it was measured, and which rest on evidence too thin to build on?*

*Answer in brief: The evidence is mostly training at 1,000 to 16,000 GPUs and covers no inference fleet and no estate of 100 to 1,000 GPUs. In it interruption is the normal state, so the ledger counts goodput and names its definition; silent data corruption escapes standard screening; each layer of the attack surface has a class and a control. Confidential computing on accelerators is defensible in production when a four-part test holds (adversary, supported platform and mode, overhead within a threshold the buyer sets, verifier with an exit path) and a pilot otherwise, on vendor documents and limited independent assurance. Isolation is a ladder climbed by tenant trust, and retirement has a thin public record for accelerator boards. For T2 the operating ledger is open, since no source gives wall-level joules per token for a fleet; for T3 the operating evidence does not move a replacement date and the replacement cycle is open; for T5 dependency is documented at the container toolkit (two Critical flaws in ten months, not a rate) and open at attestation and for AMD.*

![Lifecycle of AI hardware from procurement to retirement, with the control at each stage](images/diagram_23_operating_lifecycle.png)

*Figure 23.1: The lifecycle of an accelerator estate from procurement to retirement, with the control that belongs to each stage.*

## The argument in eight propositions

1. For synchronous training at scale interruption is the normal state, so the useful unit is goodput and not utilisation, and the ledger names its definition; no inference-fleet figure was found.
2. Silent data corruption is a defect of the ledger and not only of reliability; accelerator evidence is thin, and one operator reports that standard screening missed most of the defective devices it found by other means.
3. The ledger in operation can be observed from tokens at the API, power at the device and the meter, and job state, but no source gives wall-level joules per token for a fleet, so every term needs a stated boundary.
4. The attack surface is layered, and each layer has a class of weakness and a control that maps to NIS 2, the Cyber Resilience Act, and, for Hansa Mutual, DORA.
5. Confidential computing on accelerators is defensible in production when four conditions the buyer can check hold, and a pilot otherwise.
6. Multi-tenant isolation is a ladder and not a switch; the rung is chosen by tenant trust.
7. Retirement is a security, export, and circularity event; the export regime is published, its application to accelerators is a classification question, and the public record is thin on sanitising accelerator boards, network cards, and data-processing units.
8. The 2024 loss of about 1,500 MW of data-centre load came from the data centres' own protection settings and not from the grid fault alone; water figures depend on the scope accounted.

## Interruption is the normal state (Proposition 1)

A well-documented large run is Meta's pre-training of Llama 3 405B on up to 16,000 H100 GPUs. In a 54-day snapshot the operator recorded 466 job interruptions, 47 planned and 419 unexpected ([2301, Llama Team, 2024](29_references.md#source-2301)). The unexpected ones average 7.8 a day, one every 3.1 hours (the book's arithmetic, E5). The operator attributes about 78 per cent to confirmed or suspected hardware issues, reports manual intervention only three times, and reports an effective training time above 90 per cent on its own definition. Table 5 counts the GPU-related causes as faulty GPU (148), HBM3 memory (72), SRAM (19), system processor (17), thermal interface and sensor (6), and silent data corruption (6): 268, or 64.0 per cent of 419 (derived). The paper's text gives 58.7 per cent, the sum of its printed percentage column, which prints 30.1 for a row whose count gives 35.3; the source disagrees with itself, and this chapter gives both. It is an operator-reported result (E4) for one run and one window, not a fleet-independent failure rate.

Peer-reviewed cluster data show the dependence on job size. Meta's research clusters (11 months, about four million jobs) give a mean time to failure of 7.9 hours for 1,024-GPU jobs against 47.7 days for 8-GPU jobs, about two orders of magnitude lower. The authors project 1.8 hours for 16,384-GPU jobs, *expected* on the model's basis, and 0.23 hours for 131,072-GPU jobs, which lies far outside the model's validated range (4 to 512 servers on one cluster) and is *speculation* (E2) ([2302, Kokolis et al., 2025](29_references.md#source-2302)).

Grades follow one rule here: E2 for an analysis of a trace or data set with a described method in a peer-reviewed or archival paper; E3 for vendor and consortium documentation; E4 for an operator's or discoverer's statement about its own system or results, including operator preprints; E5 for the book's derivation and for a benchmark preprint with no confirmed venue and no replication. No source here is graded E1, because none is an independent measurement under a published method.

| Source | Scale and period | Finding | Grade |
|---|---|---|---|
| Acme, Shanghai AI Laboratory ([2303, Hu et al., 2024](29_references.md#source-2303)) | 4,704 A100, six months | Infrastructure failures took over 82% of GPU time of failed jobs but 11% of their count | E2, venue unconfirmed |
| MegaScale, ByteDance ([2304, Jiang et al., 2024](29_references.md#source-2304)) | Over 10,000 GPUs, weeks | More than 100 restarts; over 90% of faults recovered automatically | E4 |
| OPT-175B team notes ([2306, Meta AI, 2022](29_references.md#source-2306)) | 1,024 A100 | About 90 restarts; about two machines down a day | E4 |
| Delta, NCSA ([2305, Cui et al., 2025](29_references.md#source-2305)) | 1,056 A100 and H100, 2.5 years | Node availability 99.4% (A100) and 99.3% (H100), 9 to 10 minutes down a day; H100 memory errors 3.2 times more frequent per GPU (mean time between errors 3.2 times lower), but per GB the mean time between errors is only 24% lower; the H100 is the 96 GB GH200 variant on one HPC system with an academic workload mix, and row remapping and error containment mitigated 92% of uncorrectable H100 memory errors; about 5% overprovisioning needed for 99.9% job availability (emulation) | E2 |

Each row is one operator, one generation and one period. What carries across them is qualitative: failure scales with job size, one GPU failure can restart a synchronous job, and one straggler can slow thousands of GPUs ([2301, Llama Team, 2024](29_references.md#source-2301)).

All interruption and goodput evidence here is training at 1,000 to 16,000 GPUs on research or hyperscale systems; no inference-fleet figure and none for an estate of 100 to 1,000 GPUs was found. Two rows transfer best: the 47.7-day mean time to failure of an 8-GPU job, which fits one node, and Delta's node availability of 99.3 to 99.4 per cent on 1,056 GPUs. An estate of small jobs and serving replicas is closer to those rows than to the Llama 3 run (the book's reading, E5), since a failed replica loses capacity and requests and does not restart a synchronous job.

### Goodput is not utilisation

If interruption is normal, utilisation cannot anchor the ledger. The sources define the productive fraction in five non-equivalent ways, and utilisation is itself at least three quantities:

| Measure | Definition as the authors give it | Grade |
|---|---|---|
| Effective training time, Meta ([2301, Llama Team, 2024](29_references.md#source-2301)) | Useful training time over elapsed time; above 90% reported | E4 |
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

On accelerators the evidence is recent and from one operator. ByteDance's OSDI 2026 study of 23 GPUs already identified as defective in one fleet reports, from the authors' experience, that standard microbenchmark isolation missed over 60 per cent of them (a miss rate among devices found by other means, not the sensitivity of screening), that corruption often arises with ageing and is data-dependent, and that ECC and thermal protections do not capture these flips (E2) ([2309, Zheng et al., 2026](29_references.md#source-2309)). An online detector in a production deployment of 3.5 times 10^7 GPU-hours identified 18 incidents and 13 faulty GPUs at 0.86 per cent overhead (E2) ([2310, Lei et al., 2026](29_references.md#source-2310)). Thirteen in 35 million GPU-hours is about 0.37 per million (E5), a detected count and so a lower bound. Six of Llama 3's 419 interruptions were attributed to corruption; undetected corruption is not counted.

Two consequences follow. The OCP white paper notes that inference under tight correctness requirements is susceptible, and that in training a numerical fault may appear as loss divergence only after many iterations ([2311, George et al., 2025](29_references.md#source-2311)); no inference-specific rate was found. The control is a combination (the book's reading): screening at acceptance and periodically, replaying the workload that triggered a suspicion (which mitigated 40 production incidents in the ByteDance system), and end-to-end checks on results. Screening is necessary and not sufficient, since microbenchmarks missed most of the defective devices that other means had found.

## Observing the token ledger in operation (Proposition 3)

Chapter 2 defines the token ledger and Chapter 15 holds the record; this section concerns the instruments that feed it once a system runs, at three observation points.

**Tokens at the API.** OpenTelemetry's generative-AI conventions define token counts as monotonic counters of input and output tokens, where output includes reasoning tokens and input includes cached tokens: histograms are for percentiles and not for total usage or cost, and summing token attributes over all spans double counts ([2315, OpenTelemetry, 2026](29_references.md#source-2315)). Decode latency is defined from request duration, time to first token and output tokens ([2314, OpenTelemetry, 2026](29_references.md#source-2314)). Both documents have the status Development, and names have moved: the histogram `gen_ai.client.token.usage` is superseded by counters, so a ledger naming it is out of date as of 2026-12-04.

**Power at the device and the facility.** NVIDIA's DCGM exposes board power (field 155), cumulative energy in millijoules (156), a GPU utilisation ratio (203), XID errors (230), ECC counts, and row remapping; field names differ between releases, so a metric name is checked against the tool version, and every value is GPU-reported and not wall power (E3) ([2312, NVIDIA, 2026](29_references.md#source-2312)). At the facility, Delegated Regulation (EU) 2024/1364, which Chapter 22 treats, measures E_IT at every UPS connected to IT equipment (category 1 of EN 50600-4-2) and E_DC at the input of the data-centre system before the supply transfer switchgear ([2226, European Commission, 2024](29_references.md#source-2226)). ISO/IEC 30134-2 specifies PUE with three measurement categories; only its preview was available, and a newer edition may have replaced the 2016 text ([2324, ISO/IEC, 2016](29_references.md#source-2324)).

**Job state.** Interruptions, restarts, queue time and checkpoint loss come from the scheduler; the dcgm-exporter publishes the device fields in the Prometheus format ([2313, NVIDIA, 2026](29_references.md#source-2313)).

What no source supplies is the join. MLPerf Power (more than 20 organisations, 1,841 measurements from 60 systems) counts compute, interconnect, and cooling in principle, but at the 10,000-GPU scale estimates switches, calls cooling power future work, and rejects PUE as a metric of ML system efficiency (E2) ([2316, Tschand et al., 2025](29_references.md#source-2316)). No source opened gives joules per token at the wall under a published method for an operating fleet (E5, this chapter's search), so a figure carries its boundary. For T2 the operating ledger is therefore open: the terms are defined here, and none is measured at the wall for a fleet in any source found. With assumed inputs: if a node's GPUs report 5.0 kWh in an hour (18 MJ) and the gateway counts 9.0 million output tokens, the GPU-boundary figure is 2.0 J per token. Host, network, conversion, and cooling lie outside it, and multiplying by a facility PUE does not repair that, since PUE is a facility ratio and not a property of the GPU boundary.

The artefact for version control is a metrics definition: each ledger term mapped to a metric, a definer, a boundary and a maturity status, with the stated model, precision, context length and latency target held once for the block. Boundary names follow Chapter 22 (`it_at_ups`, `wall`, `meter`); this chapter adds `gpu` (the DCGM board) and `system` (the MLPerf Power system), which sit inside `it_at_ups`, map to no Chapter 22 value and are not comparable with a figure at a Chapter 22 boundary. The block is an excerpt of Appendix A, which has the same keys plus `unit` and `note`.

```yaml
metrics_definition:
  version: "2026-12-04"
  owner: "platform operations lead"
  review: "quarterly, and at any driver, DCGM or OpenTelemetry version change"
  stated_with: [model, precision, context_tokens, latency_target_ms]
  boundaries: [gpu, system, it_at_ups, wall, meter]
  rules: ["one boundary per energy figure", "one goodput definition per figure", "metric name checked against the tool version"]
  terms:
    - term: tokens_counted_output
      metric: "gen_ai.client.inference.usage.output_tokens"
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway; tokens as reported by software"
      maturity: "Development; names have changed"
    - term: tokens_per_second_per_user
      metric: "tokens_counted_output per request / request duration"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the percentile and the latency target"
      maturity: "derived"
    - term: tokens_per_second_per_accelerator
      metric: "tokens_counted_output / window_seconds / accelerator_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the accelerator count and whether idle devices are counted"
      maturity: "derived"
    - term: tokens_per_second_per_rack
      metric: "tokens_counted_output / window_seconds / rack_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the rack definition"
      maturity: "derived"
    - term: joules_per_token_gpu
      metric: "DCGM total energy (mJ) delta / tokens_counted_output delta"
      defined_by: "NVIDIA DCGM [2312], derived"
      boundary: "gpu: GPU board only; excludes host CPU, memory, network, conversion, cooling"
      maturity: "vendor documentation; derived"
    - term: joules_per_token_it_at_ups
      metric: "E_IT, energy measured at every UPS connected to IT equipment, / tokens"
      defined_by: "Delegated Regulation (EU) 2024/1364 for E_IT [2226]"
      boundary: "it_at_ups: IT equipment energy measured at the UPS (EN 50600-4-2 category 1); cooling and conversion before the UPS excluded"
      maturity: "defined for reporting; the token join is the book's"
    - term: joules_per_token_wall
      metric: "facility energy at the supply input / tokens"
      defined_by: "none; E_DC of Regulation 2024/1364 [2226] is the facility-side figure"
      boundary: "wall: supply input before the transfer switchgear, whole building or a stated share"
      maturity: "no source gives a published fleet method"
    - term: joules_per_token_meter
      metric: "facility energy at a named meter / tokens"
      defined_by: "named meter; PUE categories in ISO/IEC 30134-2 [2324]"
      boundary: "meter: state the meter, the PUE category and the share of the building it serves"
      maturity: "no source gives a published fleet method; edition in force unverified"
    - term: goodput
      metric: "one of: Meta ETTR, ByteDance effective training time, Google ML Productivity Goodput"
      defined_by: "[2302], [2304], [2317]"
      boundary: "name the definition; state what counts as productive and as elapsed; never compare across definitions"
      maturity: "authors' definitions; not interchangeable"
    - term: euro_per_million_tokens
      metric: "cost model of Chapter 21 / tokens_counted_output"
      defined_by: "Chapter 21"
      boundary: "cost basis stated there"
      maturity: "derived"
```

## A layered attack surface (Proposition 4)

The attack surface of an AI host is the sum of layers that different suppliers own and different teams patch. Vendor bulletins are E3, academic papers and technical write-ups with a described method E2, and press reports of a discoverer's claim E4, under the rule given in Proposition 1.

| Layer and class | Evidence found | Control | Hook |
|---|---|---|---|
| Container runtime and toolkit: a crafted image reaching the host | CVE-2024-0132 (bulletin 2024-09-25, CVSS 9.0 Critical, fixed in 1.16.2) and CVE-2025-23266 (bulletin 2025-07-15, 9.0 Critical, fixed in 1.17.8): two Critical flaws in one toolkit in ten months ([2325, NVIDIA Corporation, 2024](29_references.md#source-2325)), ([2327, NVIDIA Corporation, 2025](29_references.md#source-2327)), ([2328, Wiz Research, 2025](29_references.md#source-2328)); Intel's Gaudi runtime advisory INTEL-SA-01489 is an advisory against the same component type ([2333, Intel Corporation, 2026](29_references.md#source-2333)) | Patch with evidence; no untrusted images on shared hosts; reassess vendor scores locally | NIS 2 Art 21(2)(e); DORA Art 9(4)(f) |
| Drivers | NVIDIA published three GPU driver bulletins in 2026, on 28 January ([2326, NVIDIA Corporation, 2026](29_references.md#source-2326)), 19 May ([2331, NVIDIA Corporation, 2026](29_references.md#source-2331)) and 30 September ([2330, NVIDIA Corporation, 2026](29_references.md#source-2330)), about every four months ([2332, NVIDIA Corporation, 2026](29_references.md#source-2332)); the May and September bulletins list no Critical item. Their scopes differ (the September one covers GeForce, RTX, and Quadro products and Windows drivers as well as data-centre Linux, and was read in part), so their counts are not compared | Machine-readable intake (CSAF, on GitHub from 1 October 2026); inventory-driven matching | NIS 2 Art 21(2)(e); DORA Art 9(4)(e), (f) |
| BMC and firmware: signature-verification bypass | Supermicro CVE-2025-7937 and CVE-2025-6198 (High, 7.2); no exploitation known to the vendor; needs high privileges, so exposure depends on who reaches the update path ([2340, Supermicro, 2025](29_references.md#source-2340)). The discoverer, Binarly, is reported to say that CVE-2025-7937 bypasses the fix for CVE-2024-10237 and could give persistent control of both the BMC and the host operating system, and the press report scores the flaws 6.6 and 6.4 where the vendor gives 7.2: an allegation not verified here and a scoring difference (E4) ([2341, The Hacker News, 2025](29_references.md#source-2341)) | Segment management planes; hardened credentials ([2343, CISA and NSA, 2023](29_references.md#source-2343)); firmware resiliency ([2342, NIST, 2018](29_references.md#source-2342)); attestation standards ([2344, DMTF, 2025](29_references.md#source-2344)), ([2345, Trusted Computing Group, 2026](29_references.md#source-2345)) | NIS 2 Art 21(2)(d), (e), (i); CRA Art 13 (manufacturer) |
| Memory and side channels | GPUHammer flips in GDDR6 on an RTX A6000, none reported on an A100 or RTX 3080 ([2336, University of Toronto, 2025](29_references.md#source-2336)); LeftoverLocals (CVE-2023-4969) on AMD, Apple and Qualcomm GPUs ([2334, Trail of Bits, 2024](29_references.md#source-2334)); GPU.zip through a browser graphics path, relevance to AI compute unproven ([2335, Wang et al., 2024](29_references.md#source-2335)) | System-level ECC (up to 10% slowdown, about 6% capacity on the A6000) ([2336, University of Toronto, 2025](29_references.md#source-2336)); clear local memory; do not mix tenants of different trust on a device | NIS 2 Art 21(2)(e), (h) |
| Supply chain | No supply-chain incident on AI accelerators was found; the sources are frameworks: tampered, counterfeit or poorly built products ([2348, Boyens et al., 2022](29_references.md#source-2348)) and ATLAS technique AML.T0010.000 ([2329, MITRE, 2025](29_references.md#source-2329)) | SBOM and hardware inventory; supplier criteria that include diversifying sources ([2278, European Commission, 2024](29_references.md#source-2278)); firmware provenance | NIS 2 Art 21(2)(d), 21(3); CRA Annex I Part II |

The limits matter as much as the rows. Two Critical flaws in ten months are two data points and not a rate. NVIDIA states that its scores are averages to be reassessed locally. Container Device Interface mode, which avoided the 2024 flaws, was itself affected in 2025 before toolkit 1.17.5, and exposure to CVE-2025-23266 depends on runtime configuration, as the bulletin states, so neither is a standing mitigation. Wiz, the discoverer, warns that an escaped container on multi-tenant infrastructure could reach other customers' data, a reported consequence and not a measured incident. A secondary report says ECC does not remove the GPUHammer-class risk on four RTX workstation cards; A100 and H100 were not tested ([2338, The Hacker News, 2026](29_references.md#source-2338)).

**Scope on AMD.** This edition does not survey AMD advisories: AMD's bulletin index could not be retrieved, and one bulletin (AMD-SB-3024) was opened for its threat-model statement. AMD otherwise appears only in LeftoverLocals, where AMD devices remained impacted at publication. A buyer should obtain AMD's advisory history directly.

**Vendor remote services.** These bear on T5 and are known only from secondary reports (E4). The Register reports an opt-in, paid managed fleet-health and inventory service that NVIDIA had not yet announced, and a spokesperson saying "There is no kill switch" ([2347, The Register, 2025](29_references.md#source-2347)). A United States proposal to require location verification for advanced AI chips, which the Semiconductor Industry Association opposed as "new, untested, and potentially infeasible", was one of three chip-security bills considered for the Senate defence authorisation in November 2026; it is not law ([2369, MIT Technology Review, 2026](29_references.md#source-2369)). No primary vendor page was opened, so what such a service logs, and whether a buyer can decline it, is for the vendor to state. For T5 this is a watched risk and not a documented dependence.

### What the law attaches to these controls

Chapter 22 owns the scope and dates of the instruments; their articles serve here as controls. NIS 2 Article 21(2) lists ten minimum measures, of which supply chain security (d), security in acquisition and maintenance with vulnerability handling (e), effectiveness assessment (f), cryptography (h), and asset management (i) bear here, within the all-hazards approach of Article 21(1) ([2275, European Union, 2022](29_references.md#source-2275)). Point (d) is limited to direct suppliers and names no accelerator vendors; applying it to them is the book's reading. Article 21(3) requires entities to take the results of coordinated assessments of critical ICT supply chains (Article 22) into account; the Commission's toolbox of 13 February 2026 published two, on connected vehicles and on detection equipment, none on AI accelerators, though a later one may exist ([2346, European Commission, 2026](29_references.md#source-2346)). Article 23(4) sets clocks of 24 hours, 72 hours, and one month.

For the product, the Cyber Resilience Act places duties on the manufacturer: a support period of at least five years (Article 13(8)), security updates for at least ten years or the remaining support period (Article 13(9)), vulnerability handling with a bill of materials (Annex I Part II), and reporting under Article 14 ([2280, European Union, 2024](29_references.md#source-2280)). Servers and accelerators are not listed in Annexes III and IV, which name, among others, microprocessors and ASICs with security-related functions, hypervisors, container runtimes, and network interfaces; whether a given processor, network card, or data-processing unit is listed is for the manufacturer to classify ([2281, European Commission, 2025](29_references.md#source-2281)). The support-period, bill-of-materials, and conformity duties apply to products placed on the market from 11 December 2027 (Article 71(2)), and earlier placements are outside them unless substantially modified (Article 69(2)). Article 14 reporting has applied since 11 September 2026 and, under Article 69(3), reaches products placed on the market before 11 December 2027 (*observable*; Chapter 22).

For Hansa Mutual as an insurer, DORA gives the equivalent hooks ([2398, European Union, 2022](29_references.md#source-2398)): Article 8(4) and (6) require an inventory of ICT assets including hardware, the legal basis for an accelerator inventory; Article 9(4)(e) and (f) require change management and patch policies; Article 28(3) requires a register of ICT third-party arrangements and Article 28(8) exit strategies. The first list of 19 designated critical providers (18 November 2025) names cloud and colocation providers and omits CoreWeave and NVIDIA, so a GPU cloud outside it is not under direct oversight ([2399, ESAs, 2025](29_references.md#source-2399)). German rules are outside this edition.

### Conclusions: procurement and patching

The buyer's implication, the book's reading, is to ask each vendor now for the support-period end date, the bill of materials, and the vulnerability policy. For hardware placed on the market before 11 December 2027 these are contract terms and not yet legal entitlements, whereas the manufacturer's Article 14 reporting already covers the installed estate (*observable*; Articles 14, 69(2), 69(3), and 71(2)). Patching treats the toolkit, drivers, BMC, and firmware as separate layers with separate owners and matches every bulletin against one inventory.

## Confidential computing on accelerators (Proposition 5)

The counter-position is that confidential computing on accelerators is ready for regulated workloads. It deserves its best statement first.

### The case for adoption

NVIDIA documents Hopper and Blackwell confidential computing as an extension of a confidential virtual machine on the CPU (AMD SEV-SNP or Intel TDX). CPU-to-GPU traffic crosses PCIe through encrypted bounce buffers, and keys sit where the hypervisor cannot read them and are destroyed at teardown or reset (E3) ([2350, NVIDIA, 2025](29_references.md#source-2350)). Blackwell adds encrypted NVLink for up to eight GPUs per virtual machine, and a standardised route (TDISP and IDE) removes the bounce buffer where CPU, GPU, switch and firmware support it ([2351, NVIDIA, n.d.](29_references.md#source-2351)). These are vendor design statements, not independent tests. Microsoft announced general availability of Azure confidential virtual machines with H100 GPUs on 24 September 2024, initially in East US 2 and West Europe (regions at launch; E3) ([2357, Microsoft, 2024](29_references.md#source-2357)). Google Cloud documents confidential virtual machines with GPUs, but its page carries no general-availability label or date ([2358, Google Cloud, n.d.](29_references.md#source-2358)). Intel's TDX has had two Google-partnered reviews: a 2023 review of TDX 1.0, which Google Project Zero reports found 10 confirmed vulnerabilities, fixed before the final release ([2337, Google Project Zero, 2023](29_references.md#source-2337)), and a 2025 review of TDX Module 1.5, which Intel reports found five vulnerabilities, all patched ([2362, Intel, 2026](29_references.md#source-2362)). Both are the reviewers' and the vendor's accounts and not independent assurance (E4). For an operator that controls its facility, access to the memory bus is already restricted by physical security, which is the strongest practical argument for adoption (the book's reading).

The measured cost can be low. A benchmark study on H100 NVL and H200 NVL GPUs reports an average throughput overhead below 9 per cent (its abstract says below 7 per cent for most typical queries), falling towards zero for larger models and longer sequences, and attributes it to encrypted CPU-GPU transfers and not to computation on the GPU: time to first token rose by 18.02 per cent on one model on H100 and 25.60 per cent on H200, against inter-token latency overheads of 5.29 and 6.87 per cent on the same model. Its limits: the GPU types ran under different CPU environments (H100 under SEV-SNP, H200 under TDX), the largest model ran at about 2.5 tokens per second, so the near-zero figure may not carry to heavier load (the book's reading), and it is a preprint, not a replication (E5) ([2353, Zhu et al., 2024](29_references.md#source-2353)). The Commission's code of practice for general-purpose AI models with systemic risk lists confidential computing on attested hardware among measures "as appropriate" ([2204, European Commission, 2025](29_references.md#source-2204)); AI Act Article 55(1)(d) names no technique ([2201, European Union, 2024](29_references.md#source-2201)).

### The case against, and the limits

*Workload dependence.* A workload that swaps models in and out of one H100 virtual machine had latency about 20 to 30 per cent lower and throughput 45 to 70 per cent higher without protection, because model loading is the worst case for encrypted transfer (E2, abstract only) ([2354, Martínez Ibarra et al., 2025](29_references.md#source-2354)). A 2026 preprint on one H100 under Intel TDX reports throughput falling 17.7 and 21.1 per cent for two models at a fixed request rate (E5, a preprint) ([2355, Wang et al., 2026](29_references.md#source-2355)). The reported range, from near zero to 45 to 70 per cent more throughput without protection, is a property of workload, hardware and software version.

*Threat model.* NVIDIA lists protection against PCIe and DDR interposers as a goal and basic physical attacks as in scope, and puts sophisticated physical attacks and denial of service out of scope ([2350, NVIDIA, 2025](29_references.md#source-2350)). The GPU mode depends on the CPU environment. AMD states in bulletin AMD-SB-3024 that a physical memory-aliasing attack on SEV-SNP is outside that environment's published threat model and that it plans no mitigation ([2397, AMD, 2025](29_references.md#source-2397)); for Intel, the researchers behind three papers report that DRAM-interposer attacks are outside the threat model of SGX and TDX, and no Intel document that scopes TDX was found. WireTap extracted an SGX attestation key on DDR4; Battering RAM reports breaking SEV-SNP attestation on fully patched DDR4 systems; TEE.fail targets DDR5 and reports attestation weaknesses in the CPU environment and that GPU attestation reports are not bound to a specific confidential virtual machine (E2, from the authors' project pages and not the papers) ([2361, Seto et al., 2025](29_references.md#source-2361)), ([2360, De Meulemeester et al., 2026](29_references.md#source-2360)), ([2359, Chuang et al., 2026](29_references.md#source-2359)). Battering RAM's page does not confirm that TDX is affected, and the chapter does not say it is. The Confidential Computing Consortium's model counts bus monitoring as an in-scope basic physical attack ([2368, Confidential Computing Consortium, 2022](29_references.md#source-2368)).

*Interconnect.* In the Hopper multi-GPU mode, GPU-to-GPU NVLink traffic is not encrypted, and the mode is limited to eight-GPU, four-NVSwitch HGX systems; NVIDIA's release notes list no key rotation and a crash on initialisation-vector exhaustion, so the feature set is still moving ([2351, NVIDIA, n.d.](29_references.md#source-2351)).

*Assurance.* GPU attestation is offered as NRAS, a cloud service run by NVIDIA that logs the requester's IP address and GPU identity ([2352, NVIDIA, n.d.](29_references.md#source-2352)); local verification without NVIDIA's reference and revocation services is unconfirmed. RFC 9334 describes a processor-independent attestation architecture that in principle separates the verifier from the vendor ([2371, Birkholz et al., 2023](29_references.md#source-2371)), an architecture and not a statement about any product. A 2026 academic analysis of H100 confidential computing (an arXiv paper whose MLSys 2026 venue is given in its record but is not confirmed) found several data paths that are not fully protected, including a possible timing channel; it reports no demonstrated breach, states that its authors disclosed the findings to NVIDIA (remediation status not established), tested one passed-through H100, and calls the system proprietary and difficult to inspect (E2) ([2356, Gu et al., 2026](29_references.md#source-2356)). RAND's 2024 report called GPU confidential computing "still nascent" and said that current implementations did not protect against physical attacks ([2349, Nevo et al., 2024](29_references.md#source-2349)), a mid-2024 position cited as history. The Bank for International Settlements' 2026 paper on trusted execution environments (not on GPUs) warns that vendor-specific attestation can create operational dependencies and that an outdated image on an allow list can give false assurance ([2370, Fetzer et al., 2026](29_references.md#source-2370)).

*Sovereignty.* The Commission's Cloud Sovereignty Framework (SEAL-0 to SEAL-4) speaks of full control of data including encryption control but, in the guidance read, not of attestation, and the EU scheme EUCS had not been adopted as of 3 November 2025 ([2372, European Commission, 2026](29_references.md#source-2372)), ([2373, Bômont, 2025](29_references.md#source-2373)). A vendor-run attestation service would be a non-EU dependency to assess under such criteria (the book's inference). Whether AMD offers GPU-level confidential computing for Instinct is open.

### Conclusions: one test for confidential computing on accelerators

The test is the book's own conclusion. It rests on vendor design documents (E3), the reviewers' and the vendor's accounts of the TDX reviews, and one academic analysis that found unprotected data paths; independent assurance is limited, so meeting all four conditions makes production use defensible, not assured. No source sets an acceptance threshold for the overhead, and the published range runs from near zero to a 45 to 70 per cent loss of throughput on a model-swapping workload, so the buyer states the threshold before measuring (the throughput, time to first token, and model-loading time the service level needs, and the extra cost per million tokens the budget accepts). Use confidential computing in production when all four hold, checked in this order, and run a pilot with physical controls added otherwise:

1. Adversary. The adversary is software or logical access the operator does not control (a hypervisor, a host administrator, a co-tenant). If it can reach the memory bus or interconnect physically (an insider, a compromised colocation tenant, a state), do not rely on the technique alone: add physical controls and treat attestation as evidence to weigh. NVIDIA treats basic physical attacks as in scope, while AMD states, and the researchers report for Intel, that DRAM interposers are outside the threat models of the CPU environments the GPU mode depends on; that the scopings leave a gap is the book's synthesis.
2. Platform and mode. The platform is on the vendor's supported list and the mode fits the traffic: the Hopper multi-GPU mode does not encrypt GPU-to-GPU traffic and is excluded where that traffic must stay confidential, and Blackwell's encrypted mode needs the platform confirmed.
3. Overhead. The overhead is measured on the organisation's own workload, including time to first token and model-loading time, and lies within the threshold set in advance.
4. Verifier. The verifier is recorded as a dependency (T5) with an exit path, and its availability is counted in the service level.

Re-test at every driver and firmware release, and review the decision when a new peer-reviewed analysis appears.

Confidential computing is not a legal requirement. GDPR Article 32(1) names pseudonymisation and encryption among appropriate measures, chosen with regard to the state of the art, cost and risk ([2374, European Union, 2016](29_references.md#source-2374)); protecting data in use is an architectural measure to justify in a risk assessment, not legal advice.

## Isolation is a ladder (Proposition 6)

Sharing an accelerator is a choice among mechanisms with different guarantees that the documentation does not rank. The order below, from least to most sharing, is the book's reading and not a measured ranking.

| Rung | What the vendor documents | What research or documentation adds |
|---|---|---|
| Dedicated device or node | One tenant per device | Removes device-level channels; host, BMC and network stay shared concerns |
| NVIDIA MIG | Up to seven instances; memory controllers, DRAM address buses, L2 cache banks and crossbar ports assigned uniquely to each; fault isolation and quality of service ([2363, NVIDIA, n.d.](29_references.md#source-2363)) | In 2026, timing leakage across instances: an attacker in one can infer a victim's kernel launch patterns, not read its memory ([2367, Gu et al., 2026](29_references.md#source-2367)). Combination with confidential-computing mode not verified |
| AMD Instinct partitions | Partitions appear as independent GPUs, but all partitions in a socket share HBM, power and thermal budget and PCIe bandwidth ([2365, AMD, n.d.](29_references.md#source-2365)) | No cache or fault isolation guarantee in the text read; vendor claims of full isolation are outside this edition |
| NVIDIA MPS | Fully isolated client address spaces, limited error containment (a fatal fault notifies all clients on those GPUs), same-user clients, a multiuser mode that drops isolation between users ([2364, NVIDIA, n.d.](29_references.md#source-2364)) | Address isolation does not cover timing or fault effects |
| Time-slicing and vGPU | Not covered | Their documentation is outside this edition, so they are not ranked; a vGPU Manager appears in the 2026 driver bulletins and is part of the patch surface |

Residual memory is a separate cross-tenant class: LeftoverLocals let a kernel read local memory left by another process on AMD, Apple and Qualcomm GPUs, with NVIDIA reporting itself not affected and vendor status given as of January 2024 only ([2334, Trail of Bits, 2024](29_references.md#source-2334)), ([2366, CERT Coordination Center, 2024](29_references.md#source-2366)). Earlier work showed that a spy sharing a GPU at fine granularity could infer a network's structure ([2339, Naghibijouybari et al., 2018](29_references.md#source-2339)).

### Conclusions: a rung rule for isolation

The rung follows tenant trust, the book's rule, and each rung leaves a residual risk that the table records. One team under one data classification can share under MPS with patching and logging; the residual risk is shared fate (a fatal fault notifies all clients on the GPUs) and unisolated timing effects, which that team accepts. Units of one organisation with different data classes belong on MIG-class hardware partitions with residual-memory clearing and a patch policy that counts the toolkit and driver as part of the isolation; the residual risk is inference of launch patterns across instances, so this rung is adequate only where that leakage is accepted for the classes involved, and AMD partitions, which share HBM, power, and thermal budget, are not ranked for this purpose. External or unknown-trust tenants belong on dedicated devices or nodes, with confidential computing added where the threat model of the previous section applies; host, BMC, and network stay shared concerns. The top rung gives up the utilisation that sharing recovers, at a cost no source read quantifies; cloud operators run MIG and vGPU for external tenants at scale with controls this chapter did not examine, so the rule is a conservative default and not a claim that lower rungs are unsafe.

## Retirement as a security, export and circularity event (Proposition 7)

### Sanitisation, and why the public record is thin

NIST SP 800-88 Revision 2 (September 2025) defines three sanitisation methods: clear, purge, and destroy. For flash media overwriting is insufficient; cryptographic erase is a purge technique whose assurance depends on key strength and the absence of recoverable key copies. The scope includes volatile media, and for items with several memory types the guideline tells the reader to ask the vendor for a statement of volatility (E2) ([2375, Chandramouli & Hibbard, 2025](29_references.md#source-2375)). It does not name high-bandwidth memory or accelerator boards, so applying it to them is the book's inference. No statement of volatility for a data-centre accelerator was found, and no vendor document found lists the persistent state of a GPU baseboard, a network card, or a data-processing unit; that they hold persistent state is the book's inference. AWS publishes that all data-storing media is sanitised before demanufacturing, a self-reported statement (E4) about storage media that does not mention accelerator baseboards ([2320, AWS, 2023](29_references.md#source-2320)).

| Item | What is documented | Limit |
|---|---|---|
| Hopper H100 ([2376, NVIDIA, 2023](29_references.md#source-2376)) | Firmware scrubs memory, registers and SRAM on function-level reset before handover; confidential-mode keys are ephemeral and wiped at teardown or reset | A mode transition, not a decommissioning guarantee in NIST's terms (E3) |
| DGX H100 and H200 ([2377, NVIDIA, n.d.](29_references.md#source-2377)) | Secure deletion documented for the system SSDs; Secure Flash prevents unsigned firmware, it does not erase | Nothing on other persistent state on the page read |
| Dell PowerEdge ([2378, Dell Technologies, 2026](29_references.md#source-2378)) | System Erase covers BIOS, iDRAC, Lifecycle Controller data, vFlash, NVDIMM, controller cache and drives | One option leaves iDRAC rollback firmware in place; servers, not GPU baseboards |
| HPE ProLiant Gen11 ([2379, Hewlett Packard Enterprise, n.d.](29_references.md#source-2379)) | Secure erase resets iLO, erases key NVRAM and NAND, removes TPM keys and, optionally, user data | Gen11 servers only |
| Drives, OCP white paper ([2380, Hands et al., 2022](29_references.md#source-2380)) | Most drives are destroyed at end of first use; purge enables a second use | E4; authors have a commercial interest in reuse |

For a regulated entity the contract carries the weight. DORA Article 30(2) requires contracts to state the locations of services and data processing and to ensure access, recovery and return of data on termination, and Article 30(3)(f) requires exit strategies with a transition period for critical or important functions ([2398, European Union, 2022](29_references.md#source-2398)). The text does not mention sanitisation; a deletion-evidence clause on exit is the book's inference.

### Resale is export

A retired accelerator sold outside the Union is an export. Under Regulation (EU) 2021/821 Article 2(2), "export" includes re-export within the meaning of the Union Customs Code, and Article 3(1) requires authorisation for dual-use items listed in Annex I ([2389, European Union, 2021](29_references.md#source-2389)). A text search of the consolidated Annex I (21 September 2026) found no entries 3A090 or 4A090, which are United States classification numbers that *AI Export Control*, Chapter 6, treats ([15, Nordqvist, 2026](29_references.md#source-15)). The EU entries that cover advanced computing items are 3A501.a.16 (integrated circuits with a Total Processing Performance of 6,000 or more) and 4A507 (computers, electronic assemblies, and components containing them); 4A003.b, digital computers above 70 Weighted TeraFLOPS, is the older general entry. Whether a given accelerator or board falls within them is a classification question for the exporter, and the search is the book's and not a legal opinion. Annex I was replaced by Delegated Regulations (EU) 2025/2003 and 2026/1405 under Article 17(1)(a), so a further update is *expected* and the current text must be checked before each sale.

### Ecodesign, WEEE and the lives of machines

The Ecodesign servers Regulation (EU) 2019/424, Annex II point 1.2, requires joining techniques that allow disassembly of storage, memory, processors, and expansion and graphics cards and a secure data deletion functionality for storage devices (both from 1 March 2020), and, from 1 March 2021, firmware updates from two years after first placing on the market and security updates free of charge, each for at least eight years after the last unit ([2259, European Commission, 2019](29_references.md#source-2259)). Chapter 22 treats scope and the transition under the ESPR; whether an eight-GPU server is in scope turns on its configuration. Under Article 13(1) of the WEEE Directive producers finance the collection, treatment, recovery and disposal of waste from users other than private households for products placed on the market after 13 August 2005, and Article 13(2) lets producers and users agree other financing methods ([2262, European Union, 2012](29_references.md#source-2262)); whether data-centre equipment falls within the exclusion for large-scale fixed installations in Article 2(4) the text does not answer.

The figures in circulation have different boundaries:

| Figure | Boundary | Grade |
|---|---|---|
| 62 million tonnes e-waste worldwide in 2022; 22.3% documented as formally collected and recycled; 82 million tonnes and 20% projected for 2030 ([2390, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-2390)) | All e-waste, not data-centre equipment; the 2030 figures are a business-as-usual projection (*expected*, on the Monitor's basis) | E2 |
| EU WEEE collection rate 39% in 2024 against a 65% target, down from 48.6% in 2019 ([2391, European Environment Agency, 2026](29_references.md#source-2391)) | Other series and vintages differ | E2 |
| Microsoft met a 90% reuse-or-recycle goal in 2024 ([2392, Microsoft, 2025](29_references.md#source-2392)) | Weight-based: reuse counts 100% of weight, recycling is multiplied by an efficiency factor; not a share of servers redeployed | E4 |
| Google harvested over 7.5 million components in 2025 ([2393, Google, 2026](29_references.md#source-2393)) | A count of components; not comparable with the mass measure above | E4 |

This edition found no analysis specific to data-centre equipment waste and does not cover national producer-responsibility rules.

How long a machine is kept is T3's question, and the sources give accounting estimates and not measured service lives. Chapter 21 owns the depreciation economics; the estimates are:

| Filer | Servers and network equipment, latest 10-K |
|---|---|
| Alphabet ([2381, Alphabet, 2026](29_references.md#source-2381)) | Generally six years |
| Microsoft ([2382, Microsoft, 2026](29_references.md#source-2382)) | Two to six years |
| Meta ([2383, Meta, 2026](29_references.md#source-2383)) | 5.5 years for most, extended from 1 January 2025 |
| Amazon ([2384, Amazon, 2026](29_references.md#source-2384)) | A subset shortened from six to five years from 1 January 2025 |
| Oracle ([2385, Oracle Corporation, 2026](29_references.md#source-2385)) | One to six years, primarily six |
| CoreWeave ([2386, CoreWeave, 2026](29_references.md#source-2386)) | Six years, moved from five in 2023; warns that inability to redeploy older GPUs beyond contracted life could significantly affect results |

The 2025 changes ran in both directions. The lifetime study found is of Oak Ridge's Titan: over a six-year production period its GPUs began failing from 2016 owing to silver sulfide corrosion of a resistor, and failures correlated with heat dissipation and cooling-air transport (E2) ([2387, Shankar et al., 2020](29_references.md#source-2387)), ([2388, Oak Ridge National Laboratory, 2020](29_references.md#source-2388)). Those were GPUs of an older generation in one machine and do not transfer; they show only that service life can be shaped by a component and by the cooling design. A study by Google staff assumes a six-year life and finds embodied emissions about 10 per cent and operational about 90 per cent of an AI system's life-cycle emissions (operational about 70 per cent under market-based accounting) (E4) ([2394, Schneider et al., 2025](29_references.md#source-2394)); the ratio depends on the assumed life.

## Power and water events (Proposition 8)

Meta describes synchronous training as causing instant power fluctuations across the data centre on the order of tens of megawatts, an operator statement of magnitude ([2301, Llama Team, 2024](29_references.md#source-2301)). The North American Electric Reliability Corporation's review of 10 July 2024 reports that a 230 kV line fault led to customer-initiated loss of about 1,500 MW of voltage-sensitive load, exclusively of data-centre type, which operators had not anticipated. The mechanism was the facilities' own protection: the line faulted six times in 82 seconds, and about 1,260 MW dropped off at the third voltage depression because their scheme, which typically counts three disturbances in about a minute, moved load to backup and held it off until manual reconnection (E2) ([2321, North American Electric Reliability Corporation, 2025](29_references.md#source-2321)). The review does not state the share that was AI training, so it is evidence about data-centre protection schemes and not about training workloads. NERC's Level 3 alert (4 May 2026) asks transmission owners to obtain each facility's ride-through capability and expected ramp rate; it concerns the United States and is an alert, not a standard ([2322, North American Electric Reliability Corporation, 2026](29_references.md#source-2322)).

In Europe, ENTSO-E's position paper of 11 December 2025 describes data-centre demand with sudden spikes, drops, and oscillations linked to AI training cycles and a tendency to disconnect in minor disturbances that may remove several gigawatts, and recommends national connection requirements for data centres above 1 kV; it is a position paper, not law, and its requirement values were not read (E2) ([2323, ENTSO-E, 2025](29_references.md#source-2323)).

Water is accounted by scope. Li and co-authors separate on-site cooling water (scope 1), off-site water for electricity (scope 2), and supply-chain water (scope 3), and estimate GPT-3 training in Microsoft's United States data centres at 5.4 million litres, 700,000 on site, excluding scope 3. On-site evaporation is about 1 to 9 litres per kWh of server energy and off-site consumption about 3.1 litres per kWh of electricity (United States average), so the parts can be of similar size, and dry coolers use no on-site water but usually more cooling energy and so more scope-2 water (E2) ([2395, Li et al., 2025](29_references.md#source-2395)). These denominators differ from the WUE operators report, which Chapter 19 defines. In the 2025 Uptime Institute survey only 47 per cent of operators collect water-consumption data (E5, self-reported) ([2396, Uptime Institute, 2025](29_references.md#source-2396)). Chapters 16 and 19 own the cooling designs and Chapter 22 the reporting duties.

### Conclusions: the facility as one system

The operating implication, the book's reading, is that the facility's protection settings, the scheduler's checkpoint behaviour, and the connection agreement are one system, to be set and tested together; Chapter 18 treats the supply side. For T3, the facility-event and lifetime evidence would have to show that the building shortens a rack's service life (for instance failures correlated with a facility condition in a current GPU generation) before it could move a replacement date. It does not: the NERC review concerns load disconnected by protection schemes and not hardware damaged, and the Titan study concerns an older generation. The replacement cycle rests on the accounting estimates above, and T3 stays open.

## From evidence to practice

### Across the usage modes

The table is the book's reading of the demand each mode places on operations and isolation, not a finding of a source.

| Usage mode | Operating demand | Isolation and security demand |
|---|---|---|
| Mode 0 Ambient AI | Small models and shared services; the provider absorbs interruptions | Dependency on the provider's firmware and attestation practice; little the buyer operates |
| Mode 1 Conversational assistants | Interactive latency; decode (W3) dominates; a failed replica is lost capacity and failed requests (no inference-fleet data was found) | Tenant separation in a shared service; residual-memory questions sit with the provider |
| Mode 2 Embedded workplace assistants | Steady, document-heavy prefill (W2) at modest scale | Data-classification boundaries between units; partition-level or dedicated separation for restricted data |
| Mode 3 Agentic work tools | Long contexts and bursty tool-driven calls; a restart appears to the user as a failed task | Code and tool execution next to GPU hosts; container-runtime patch level matters |
| Mode 4 Built AI applications | Fixed-size estates with measured ledgers; the metrics definition is a deliverable | Own hosts, BMCs and retirement duties; NIS 2 and, for insurers, DORA inventories |
| Mode 5 Autonomous production agents | High volume, continuous load, little human slack to catch a failed or corrupted result | Many concurrent agent sandboxes and tenants on shared accelerators; the isolation rung and reporting clocks are design inputs |

### Practical guide: operate the ledger and retire a rack

**Purpose.** Keep the token ledger honest while an estate runs, and retire a rack without leaving data, evidence gaps, or an unlawful export behind.

**Roles.** Platform operations lead (owns the metrics definition); head of security (patching, management planes, isolation); asset manager (inventory); third-party risk manager (registers and exit plans); legal counsel (export classification, contract clauses); procurement (vendor statements); the facility or colocation operator (physical access and power).

**Steps.** Numeric defaults are starting points to adapt to the contract, risk appetite and any works agreement; none comes from a source.

1. Fix the definitions. Keep the metrics definition in version control, with one goodput definition, a boundary for every energy term and the stated model, precision, context length and latency target; review it quarterly and at every driver, DCGM or OpenTelemetry version change.
2. Collect gateway token counters, DCGM power and energy (default scrape 15 seconds), and facility energy from a named meter (default 15-minute resolution), and compute joules per token per window with its boundary.
3. Log every interruption with class, cause, job size, and lost work; report interruptions per day and mean time to failure by job size weekly.
4. Screen for silent corruption at acceptance and on a schedule (default every 90 days). Re-run the workload that triggered a suspicion on a second device, compare within a stated tolerance or in a deterministic mode (non-deterministic reductions make bitwise mismatches routine), and quarantine on a mismatch outside the tolerance (the book's adaptation of the ByteDance replay).
5. Patch with evidence: take bulletins in machine-readable form, match them to the inventory, and record the fix date and the check. Defaults: Critical on hosts running third-party images within 7 days, High within 30, firmware within 90.
6. Segment management planes: keep the BMC and firmware update path off tenant networks, harden credentials, accept signed firmware only.
7. Choose the isolation rung per tenant trust and record it, with the reason, in a tenant register.
8. Decide on confidential computing by the rule in Proposition 5 and record decision, verifier and exit path in an AI Decision Record.
9. Start a retirement review at the planned refresh, the end of vendor support or repeated failure; check the contract for return, deletion and exit terms.
10. List every component with persistent state (accelerator baseboard, BMC, network card and data-processing unit, drives, host firmware, TPM), ask the vendor for a statement of volatility for each, and record "not provided" as a finding.
11. Choose the sanitisation method per component under NIST SP 800-88 Revision 2, verify it and keep the evidence.
12. Run the export and resale check with legal counsel: classification, destination, re-export and the current text of Annex I.
13. Update the registers (asset inventory, register of information, tenant register, ledger target) and confirm the treatment channel and producer financing.
14. Close the record and file the evidence.

**Definition of done.** Each retired asset has a signed record with a method and verification per component, a vendor volatility statement or a documented gap, an export decision and updated registers; the ledger target no longer counts its capacity; and the metrics definition matches what the dashboards report.

### Worked example: retirement record and shared GPU service

*Illustrative. The scenario extends the profiles of Nordvik Region and Hansa Mutual and states nothing about a real organisation.*

**Hansa Mutual retires part of a fixed-size inference estate.** Suppose Hansa retires one tranche of the estate it runs in German colocation space in 2027. Its DORA position (Article 2(1)(n) covers insurance and reinsurance undertakings, and Article 2(3) removes some of them ([2398, European Union, 2022](29_references.md#source-2398))) brings the inventory, change-management and third-party provisions above into play; German rules are outside this edition. The record is in the chapter's own illustrative format and gives no instruction for performing any step.

```yaml
retirement_record:
  record: RDR-HM-2301          # illustrative format of this chapter
  ledger_target: TKL-HM-2301   # capacity removed from the token ledger
  site: "German colocation, tranche 1"
  trigger: "planned refresh"
  decided_by: "head of security with third-party risk manager"
  contract:
    provider_register_entry: "updated"             # DORA Art 28(3)
    data_return_clause: "applied"                  # DORA Art 30(2)(d)
    exit_plan_checked: true                        # DORA Art 28(8)
  assets:
    - asset: ACC-BASEBOARD-0001
      kind: accelerator_baseboard
      persistent_state: "firmware, vendor to state"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "pending vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: ""
    - asset: BMC-0001
      kind: bmc
      persistent_state: "credentials, logs, firmware, keys"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "vendor reset and erase procedure"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "head of security delegate"
      evidence: "EVD-0002"
    - asset: SSD-0001
      kind: drive
      persistent_state: "model weights, prompts, caches"
      volatility_statement: {requested: true, received: true, reference: "VND-0003"}
      method: "purge by cryptographic erase"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "asset manager"
      evidence: "EVD-0004"
  export_check:
    destination: "inside the Union"
    re_export_considered: true                     # Regulation (EU) 2021/821 Art 2(2)
    annex_i_text_checked: "consolidated 21 September 2026 or later"
    classification_reviewed: true
    authorisation_needed: "not if the item stays inside the Union"
    reviewed_by: "legal counsel"
  weee:
    treatment_channel: "named in contract"
    producer_financing_checked: true               # Directive 2012/19/EU Art 13
  registers_updated:
    ict_asset_inventory: true                      # DORA Art 8(4), 8(6)
    change_record: "CHG-2027-0007"                 # DORA Art 9(4)(e)
    tenant_register: true
    ledger_target: true
  disposition: "resale to a reseller inside the Union"
  status: open
```

The baseboard row stays open because the vendor statement has not been given, and the example does not close it by assumption. The block is an excerpt of the schema in Appendix A, which adds two assets.

**Nordvik Region operates a shared-platform GPU service.** Nordvik has no data centre of its own. Suppose its regional shared-services platform offers a GPU service to the region's units: a citizen-facing assistant (W2 and W3), case-handling assistants and retrieval over records (W4), and occasional small fine-tuning (W1). The Cybersäkerhetslag (2025:1506), which the profile treats as applying to Nordvik as a region, brings the measures of 2 kap. 3 § and the 24-hour, 72-hour, and one-month clocks ([2276, Sveriges riksdag, 2025](29_references.md#source-2276)); whether an internal shared platform is a "cloud computing service" in the Directive's sense the text does not settle, and no supervisory authority is named. The operating choices follow the chapter: the citizen-facing assistant and units with restricted health and social-care records sit on separate partitions or dedicated nodes, fine-tuning shares under MPS with logging, the BMC network is separate, and the metrics definition names the GPU boundary and the facility meter. A confidential-computing pilot is considered only for the restricted-records tenant, and only once the threat model confirms that the adversary is not physical.

### Nordvik Region and Hansa Mutual

Nordvik Region (about 6,000 employees, about 450,000 residents, Sweden) runs most workloads on a regional shared-services platform and a public cloud contract, so its exposure here is the platform it shares and the vendors behind it: isolation between units, patch policy, vendor attestation and the Cybersäkerhetslag. Hansa Mutual (about 9,500 employees, seven countries, Hamburg) runs a fixed-size inference estate in German colocation, a commercial cloud inside the Union and a research cluster, so its exposure is the DORA inventory, register, and exit duties, the sanitisation and export check when hardware leaves a site, and attestation as a third-party dependency. Both are illustrative, and the retirement scenario extends the profile of Hansa Mutual.

## Summary

This chapter concerned **L1 Silicon**, **L2 Memory**, **L4 Facility**, and **L5 Energy**, the **token ledger** in operation, the evidence grades **E1** to **E5**, and the **binding constraint**. The evidence is mostly training at 1,000 to 16,000 GPUs; none covers an inference fleet or an estate of 100 to 1,000 GPUs. In it interruption is the normal state, so the ledger counts goodput and names its definition. Standard screening can miss silent data corruption: one operator reports that microbenchmarks missed over 60 per cent of 23 defective GPUs found by other means. For T2 the operating ledger is open: each term needs a stated boundary and stated conditions, because no source gives wall-level joules per token for a fleet.

The attack surface is layered, and each layer has a class and a control tied to NIS 2 Article 21(2), the Cyber Resilience Act, and, for Hansa Mutual, DORA. Confidential computing on accelerators is defensible in production when four conditions hold (adversary, supported platform and mode, overhead within a threshold the buyer sets in advance, verifier with an exit path) and a pilot with physical controls otherwise; the conclusion rests on vendor documents and limited independent assurance, and no source sets an overhead threshold. Isolation is a ladder whose rung follows tenant trust, each rung with a residual risk. Retirement has a thin public record for accelerator boards, network cards, and data-processing units, and resale outside the Union is an export whose application to accelerators is a classification question. In the one reviewed power incident, 1,500 MW of data-centre load was lost through the data centres' own protection settings.

For T3, the operating evidence does not move a replacement date: the reviewed power event is a United States incident in which the load was not shown to be AI training, and the lifetime study concerns an older GPU generation. The replacement cycle is open: the sources give accounting lives of one to six years across six filers, which are estimates and not service lives. For T5, dependence is documented at the container toolkit as two Critical flaws in ten months, two data points and not a rate; it is open at attestation, where local verification without the vendor's service is unconfirmed, and open for AMD, whose advisories were not surveyed. Vendor-run remote services are known from secondary reports only. Chapter 24 takes the decision method that uses these controls as inputs.

## Sources

1. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models* (arXiv:2407.21783, v3, 23 November 2024). arXiv. ([2301, Llama Team, 2024](29_references.md#source-2301))
2. **Kokolis, A., Kuchnik, M., Hoffman, J., Kumar, A., Malani, P., Ma, F., DeVito, Z., Sengupta, S., Saladi, K. and Wu, C.-J. (2025).** *Revisiting Reliability in Large-Scale Machine Learning Research Clusters.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.21680. ([2302, Kokolis et al., 2025](29_references.md#source-2302))
3. **Hu, Q., Ye, Z., Wang, Z., Wang, G., Zhang, M., Chen, Q., Sun, P., Lin, D., Wang, X., Luo, Y., Wen, Y. and Zhang, T. (2024).** *Characterization of Large Language Model Development in the Datacenter* (arXiv:2403.07648, v2, 3 April 2024). arXiv. ([2303, Hu et al., 2024](29_references.md#source-2303))
4. **Jiang, Z., Lin, H., Zhong, Y. et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs* (arXiv:2402.15627, v1, 23 February 2024). arXiv. ([2304, Jiang et al., 2024](29_references.md#source-2304))
5. **Meta AI, metaseq team (2022).** *Chronicles of OPT development: OPT-175B training completed (final update).* GitHub, facebookresearch/metaseq. ([2306, Meta AI, 2022](29_references.md#source-2306))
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
18. **European Commission (2024).** *Commission Delegated Regulation (EU) 2024/1364 of 14 March 2024 on the first phase of the establishment of a common Union rating scheme for data centres.* Official Journal of the European Union, 17.5.2024. ([2226, European Commission, 2024](29_references.md#source-2226))
19. **ISO/IEC (2016).** *ISO/IEC 30134-2:2016, Information technology: Data centres: Key performance indicators: Part 2: Power usage effectiveness (PUE)* (preview pages). International Organization for Standardization and International Electrotechnical Commission. ([2324, ISO/IEC, 2016](29_references.md#source-2324))
20. **NVIDIA (2026).** *DCGM Exporter (dcgm-exporter).* GitHub, NVIDIA/dcgm-exporter. ([2313, NVIDIA, 2026](29_references.md#source-2313))
21. **Tschand, A., Rajan, A. T. R., Idgunji, S. et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from µWatts to MWatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.12032. ([2316, Tschand et al., 2025](29_references.md#source-2316))
22. **NVIDIA Corporation (2024).** *Security Bulletin: NVIDIA Container Toolkit, September 2024 (CVE-2024-0132, CVE-2024-0133).* NVIDIA PSIRT, product-security repository. ([2325, NVIDIA Corporation, 2024](29_references.md#source-2325))
23. **NVIDIA Corporation (2025).** *Security Bulletin: NVIDIA Container Toolkit, July 2025 (CVE-2025-23266, CVE-2025-23267).* NVIDIA PSIRT, product-security repository. ([2327, NVIDIA Corporation, 2025](29_references.md#source-2327))
24. **Wiz Research (2025).** *NVIDIAScape: critical NVIDIA AI vulnerability (CVE-2025-23266) in the NVIDIA Container Toolkit.* Wiz. ([2328, Wiz Research, 2025](29_references.md#source-2328))
25. **Intel Corporation (2026).** *INTEL-SA-01489: Gaudi Container Runtime Software Advisory.* Intel Product Security Center. ([2333, Intel Corporation, 2026](29_references.md#source-2333))
26. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, January 2026.* NVIDIA PSIRT, product-security repository. ([2326, NVIDIA Corporation, 2026](29_references.md#source-2326))
27. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, May 2026.* NVIDIA PSIRT, product-security repository. ([2331, NVIDIA Corporation, 2026](29_references.md#source-2331))
28. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, September 2026.* NVIDIA PSIRT, product-security repository. ([2330, NVIDIA Corporation, 2026](29_references.md#source-2330))
29. **NVIDIA Corporation (2026).** *NVIDIA product-security repository (security bulletins by year, 2026 folder).* NVIDIA PSIRT, GitHub. ([2332, NVIDIA Corporation, 2026](29_references.md#source-2332))
30. **Supermicro (2025).** *Vulnerability Disclosure: Supermicro BMC Firmware, September 2025 (CVE-2025-7937, CVE-2025-6198).* Supermicro Product Security. ([2340, Supermicro, 2025](29_references.md#source-2340))
31. **The Hacker News (2025).** *Two new Supermicro BMC bugs allow malicious firmware to evade root of trust security.* The Hacker News, 23 September 2025. ([2341, The Hacker News, 2025](29_references.md#source-2341))
32. **CISA and NSA (2023).** *CISA and NSA Release Joint Guidance on Hardening Baseboard Management Controllers (BMCs).* Cybersecurity and Infrastructure Security Agency, 14 June 2023. ([2343, CISA and NSA, 2023](29_references.md#source-2343))
33. **National Institute of Standards and Technology (2018).** *Platform Firmware Resiliency Guidelines.* NIST Special Publication 800-193. ([2342, NIST, 2018](29_references.md#source-2342))
34. **DMTF (2025).** *Security Protocol and Data Model (SPDM) Specification, version 1.4.0, DSP0274.* Distributed Management Task Force, 15 May 2025. ([2344, DMTF, 2025](29_references.md#source-2344))
35. **Trusted Computing Group (2026).** *DICE Architectures work group (Device Identifier Composition Engine).* Trusted Computing Group. ([2345, Trusted Computing Group, 2026](29_references.md#source-2345))
36. **University of Toronto, SITH Lab (2025).** *GPUHammer: Rowhammer attacks on GPU memories are practical* (USENIX Security 2025). Project page. ([2336, University of Toronto, 2025](29_references.md#source-2336))
37. **Trail of Bits (2024).** *LeftoverLocals: Listening to LLM responses through leaked GPU local memory.* Trail of Bits blog, 16 January 2024. ([2334, Trail of Bits, 2024](29_references.md#source-2334))
38. **Wang, Y., Paccagnella, R., Gang, Z., Vasquez, W. R., Kohlbrenner, D., Shacham, H. and Fletcher, C. W. (2024).** *GPU.zip: On the Side-Channel Implications of Hardware-Based Graphical Data Compression.* Project page of the authors. ([2335, Wang et al., 2024](29_references.md#source-2335))
39. **Boyens, J., Smith, A., Bartol, N., Winkler, K., Holbrook, A. and Fallon, M. (2022).** *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations.* NIST Special Publication 800-161 Rev. 1 (the NIST page states this version was withdrawn on 1 November 2024 and superseded by an updated Rev. 1; cite the update). ([2348, Boyens et al., 2022](29_references.md#source-2348))
40. **MITRE (2025).** *MITRE ATLAS (Adversarial Threat Landscape for AI Systems), data distribution ATLAS.yaml, version 5.6.0 (marked deprecated in its header).* MITRE ATLAS, atlas-data repository. ([2329, MITRE, 2025](29_references.md#source-2329))
41. **European Commission (2024).** *Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024 laying down rules for the application of Directive (EU) 2022/2555 as regards technical and methodological requirements of cybersecurity risk-management measures and further specification of the cases in which an incident is considered to be significant with regard to DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers, managed security service providers, providers of online market places, of online search engines and of social networking services platforms, and trust service providers.* Official Journal of the European Union, L, 18.10.2024. ([2278, European Commission, 2024](29_references.md#source-2278))
42. **The Hacker News (2026).** *GPUThor: Rowhammer defeats ECC on NVIDIA workstation GPUs.* The Hacker News, August 2026. ([2338, The Hacker News, 2026](29_references.md#source-2338))
43. **The Register (2025).** *Nvidia developing new service to track GPU health, location.* The Register, 10 December 2025. ([2347, The Register, 2025](29_references.md#source-2347))
44. **MIT Technology Review (2026).** *Nvidia privately confirmed it could track chips to fight smuggling, even as industry publicly questioned feasibility.* MIT Technology Review, 12 November 2026. ([2369, MIT Technology Review, 2026](29_references.md#source-2369))
45. **European Parliament and Council of the European Union (2022).** *Directive (EU) 2022/2555 of 14 December 2022 on measures for a high common level of cybersecurity across the Union (NIS 2 Directive).* Official Journal of the European Union, L 333. ([2275, European Union, 2022](29_references.md#source-2275))
46. **European Commission (2026).** *Toolbox to improve ICT supply chain security* (EU ICT Supply Chain Security Toolbox, published 13 February 2026). European Commission. ([2346, European Commission, 2026](29_references.md#source-2346))
47. **European Parliament and Council of the European Union (2024).** *Regulation (EU) 2024/2847 of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act).* Official Journal of the European Union, L, 20.11.2024. ([2280, European Union, 2024](29_references.md#source-2280))
48. **European Commission (2025).** *Commission Implementing Regulation (EU) 2025/2392 of 28 November 2025 on the technical description of the categories of important and critical products with digital elements pursuant to Regulation (EU) 2024/2847.* Official Journal of the European Union, L, 1.12.2025. ([2281, European Commission, 2025](29_references.md#source-2281))
49. **European Parliament and Council (2022).** *Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA), consolidated version 02022R2554-20221227.* Publications Office of the European Union. ([2398, European Union, 2022](29_references.md#source-2398))
50. **European Supervisory Authorities (EBA, EIOPA, ESMA) (2025).** *List of designated critical ICT third-party service providers (CTPPs) under DORA, 18 November 2025.* ESMA. ([2399, ESAs, 2025](29_references.md#source-2399))
51. **NVIDIA (2025).** *NVIDIA Secure AI with Blackwell and Hopper GPUs, White Paper WP-12554-001_v1.3 (August 2025).* NVIDIA Corporation. ([2350, NVIDIA, 2025](29_references.md#source-2350))
52. **NVIDIA (n.d.).** *Confidential Computing release notes, R590 TRD1 (CUDA Toolkit 13.1, Data Center GPU Driver 590.48.01).* NVIDIA Corporation. ([2351, NVIDIA, n.d.](29_references.md#source-2351))
53. **Microsoft (2024).** *General availability: Azure confidential VMs with NVIDIA H100 Tensor Core GPUs (Azure Confidential Computing blog, 24 September 2024).* Microsoft Tech Community. ([2357, Microsoft, 2024](29_references.md#source-2357))
54. **Google Cloud (n.d.).** *Create a Confidential VM instance with GPU.* Google LLC. ([2358, Google Cloud, n.d.](29_references.md#source-2358))
55. **Intel (2026).** *Safeguarding Foundational Technologies: How Intel and Google Collaborate to Strengthen Intel TDX.* Intel Corporation. ([2362, Intel, 2026](29_references.md#source-2362))
56. **Zhu, J., Yin, H., Deng, P., Almeida, A. and Zhou, S. (2024).** *Confidential Computing on NVIDIA Hopper GPUs: A Performance Benchmark Study.* arXiv:2409.03992 (v4, 5 November 2024). ([2353, Zhu et al., 2024](29_references.md#source-2353))
57. **European Commission, AI Office (2025).** *General-Purpose AI Code of Practice, Safety and Security Chapter (final version, 10 July 2025).* European Commission. ([2204, European Commission, 2025](29_references.md#source-2204))
58. **European Union (2024, consolidated 2026-07-27).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union. ([2201, European Union, 2024](29_references.md#source-2201))
59. **Martínez Ibarra, A., Stephen, J. J., González Vidal, A., Jayaram, K. R. and Skarmeta Gómez, A. F. (2025).** *Performance of Confidential Computing GPUs.* arXiv:2505.16501; accepted at IEEE ICDCS 2025. ([2354, Martínez Ibarra et al., 2025](29_references.md#source-2354))
60. **Wang, W., Waqas, A. H. and Smith, B. (2026).** *Benchmarking Confidential GPU Inference on NVIDIA H100 under Intel TDX.* arXiv:2607.19353 (v1, submitted 20 May 2026). ([2355, Wang et al., 2026](29_references.md#source-2355))
61. **Seto, A., Duran, O. K., Amer, S., Chuang, J., Genkin, D., van Schaik, S. and Garman, C. (2025).** *WireTap.* Project page for the paper at ACM CCS 2025. ([2361, Seto et al., 2025](29_references.md#source-2361))
62. **De Meulemeester, J., Oswald, D., Verbauwhede, I. and Van Bulck, J. (2026).** *Battering RAM.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([2360, De Meulemeester et al., 2026](29_references.md#source-2360))
63. **Chuang, J., Seto, A., Berrios, N., van Schaik, S., Garman, C. and Genkin, D. (2026).** *TEE.fail.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([2359, Chuang et al., 2026](29_references.md#source-2359))
64. **Confidential Computing Consortium (2022).** *A Technical Analysis of Confidential Computing, v1.3 (November 2022).* The Linux Foundation. ([2368, Confidential Computing Consortium, 2022](29_references.md#source-2368))
65. **NVIDIA (n.d.).** *NVIDIA Remote Attestation Service (NRAS): introduction.* NVIDIA Corporation. ([2352, NVIDIA, n.d.](29_references.md#source-2352))
66. **Birkholz, H., Thaler, D., Richardson, M., Smith, N. and Pan, W. (2023).** *Remote ATtestation procedureS (RATS) Architecture.* RFC 9334, Internet Engineering Task Force. ([2371, Birkholz et al., 2023](29_references.md#source-2371))
67. **Gu, Z., Valdez, E., Ahmed, S., Stephen, J. J., Le, M., Jamjoom, H., Zhao, S. and Lin, Z. (2026).** *Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing.* arXiv:2507.02770 (v2, 17 April 2026; MLSys 2026). ([2356, Gu et al., 2026](29_references.md#source-2356))
68. **Nevo, S., Lahav, D., Karpur, A., Bar-On, Y., Bradley, H. A. and Alstott, J. (2024).** *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models.* RAND Corporation, report RR-A2849-1. ([2349, Nevo et al., 2024](29_references.md#source-2349))
69. **Fetzer, C., Georg, C.-P., Ho, J., Kruger, B., Wetzel, J. and Demski, J. (2026).** *Trusted execution environments for central banks.* BIS Papers No 173, Bank for International Settlements, September 2026. ([2370, Fetzer et al., 2026](29_references.md#source-2370))
70. **European Commission (2026).** *Cloud Sovereignty Framework: Implementation guidance.* Publications of the European Commission (framework first presented 20 October 2025). ([2372, European Commission, 2026](29_references.md#source-2372))
71. **Bômont, C. (2025).** *Technical or political? When a cloud certification scheme divides Europe.* EUISS Brief, European Union Institute for Security Studies, 3 November 2025. ([2373, Bômont, 2025](29_references.md#source-2373))
72. **European Parliament and Council (2016).** *Regulation (EU) 2016/679 (General Data Protection Regulation), Article 32.* Official Journal of the European Union. ([2374, European Union, 2016](29_references.md#source-2374))
73. **NVIDIA (n.d.).** *NVIDIA Multi-Instance GPU User Guide: Introduction.* NVIDIA Corporation. ([2363, NVIDIA, n.d.](29_references.md#source-2363))
74. **Gu, C., Levine, R., Zhang, Z., Sorensen, T. and Guo, Y. (2026).** *Behind Bars: A Side-Channel Attack on NVIDIA MIG Cache Partitioning Using Memory Barriers.* USENIX Security Symposium 2026. ([2367, Gu et al., 2026](29_references.md#source-2367))
75. **AMD (n.d.).** *GPU partitioning (AMD SMI documentation).* Advanced Micro Devices, Inc. ([2365, AMD, n.d.](29_references.md#source-2365))
76. **NVIDIA (n.d.).** *Multi-Process Service: when to use MPS.* NVIDIA Corporation. ([2364, NVIDIA, n.d.](29_references.md#source-2364))
77. **CERT Coordination Center (2024).** *VU#446598: GPU kernel implementations susceptible to memory leak (LeftoverLocals).* Carnegie Mellon University. ([2366, CERT Coordination Center, 2024](29_references.md#source-2366))
78. **Naghibijouybari, H., Neupane, A., Qian, Z. and Abu-Ghazaleh, N. (2018).** *Rendered Insecure: GPU Side Channel Attacks are Practical.* ACM Conference on Computer and Communications Security (CCS 2018). ([2339, Naghibijouybari et al., 2018](29_references.md#source-2339))
79. **Chandramouli, R. and Hibbard, E. A. (2025).** *Guidelines for Media Sanitization (NIST Special Publication 800-88 Revision 2).* National Institute of Standards and Technology. ([2375, Chandramouli & Hibbard, 2025](29_references.md#source-2375))
80. **Amazon Web Services (2023).** *How AWS data centers reuse retired hardware.* About Amazon, 6 June 2023. ([2320, AWS, 2023](29_references.md#source-2320))
81. **NVIDIA (2023).** *Confidential Compute on NVIDIA Hopper H100 (white paper WP-11459-001, version 1.0).* NVIDIA Corporation. ([2376, NVIDIA, 2023](29_references.md#source-2376))
82. **NVIDIA (n.d.).** *NVIDIA DGX H100/H200 User Guide: Security (Secure Data Deletion).* NVIDIA Corporation. ([2377, NVIDIA, n.d.](29_references.md#source-2377))
83. **Dell Technologies (2026).** *iDRAC9: How to Use RACADM systemerase to Erase Server Data and Components (knowledge base article 000460243).* Dell Technologies. ([2378, Dell Technologies, 2026](29_references.md#source-2378))
84. **Hewlett Packard Enterprise (n.d.).** *Secure System Erase (iLO Redfish services supplement document).* HPE Server Management Portal. ([2379, Hewlett Packard Enterprise, n.d.](29_references.md#source-2379))
85. **Hands, J., Bangert, F., Steck, L., van der Hoeven, A., Warbiany, B. and Cottrell, G. (2022).** *Data Sanitization for the Circular Economy (white paper, revision 1.0, version 1.0).* Open Compute Project Foundation. ([2380, Hands et al., 2022](29_references.md#source-2380))
86. **European Parliament and Council (2021).** *Regulation (EU) 2021/821 setting up a Union regime for the control of exports, brokering, technical assistance, transit and transfer of dual-use items (recast), consolidated version of 21 September 2026.* Publications Office of the European Union. ([2389, European Union, 2021](29_references.md#source-2389))
87. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
88. **European Commission (2019).** *Commission Regulation (EU) 2019/424 laying down ecodesign requirements for servers and data storage products, consolidated version of 2021-05-01.* Official Journal of the European Union. ([2259, European Commission, 2019](29_references.md#source-2259))
89. **European Parliament and Council (2012).** *Directive 2012/19/EU on waste electrical and electronic equipment (WEEE), consolidated version of 2024-04-08.* Official Journal of the European Union. ([2262, European Union, 2012](29_references.md#source-2262))
90. **International Telecommunication Union and United Nations Institute for Training and Research (2024).** *The Global E-waste Monitor 2024.* ITU and UNITAR. ([2390, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-2390))
91. **European Environment Agency (2026).** *Waste electrical and electronic equipment (WEEE) collection rate indicator (European zero pollution dashboards).* EEA. ([2391, European Environment Agency, 2026](29_references.md#source-2391))
92. **Microsoft (2025).** *Four pillars of a successful circular datacenter hardware program (Circularity white paper, April 2025).* Microsoft. ([2392, Microsoft, 2025](29_references.md#source-2392))
93. **Google (2026).** *Our operations (sustainability progress: data centre circularity and waste).* Google. ([2393, Google, 2026](29_references.md#source-2393))
94. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025 (Note 1, Summary of Significant Accounting Policies).* U.S. Securities and Exchange Commission. ([2381, Alphabet, 2026](29_references.md#source-2381))
95. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended 30 June 2026.* U.S. Securities and Exchange Commission (filed 2026-07-29, accession 0001193125-26-323660). ([2382, Microsoft, 2026](29_references.md#source-2382))
96. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025.* U.S. Securities and Exchange Commission. ([2383, Meta, 2026](29_references.md#source-2383))
97. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025 (Note 1).* U.S. Securities and Exchange Commission. ([2384, Amazon, 2026](29_references.md#source-2384))
98. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended 31 May 2026 (property, plant and equipment note, XBRL page R15).* U.S. Securities and Exchange Commission. ([2385, Oracle Corporation, 2026](29_references.md#source-2385))
99. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended 31 December 2025.* CoreWeave investor relations (copy of the filing of 2026-03-02). ([2386, CoreWeave, 2026](29_references.md#source-2386))
100. **Shankar, M., Ostrouchov, G., Maxwell, D., Rogers, J., Ashraf, R. and Engelmann, C. (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (data and code for the SC20 paper).* Oak Ridge National Laboratory, OSTI. ([2387, Shankar et al., 2020](29_references.md#source-2387))
101. **Oak Ridge National Laboratory (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (research highlight).* Oak Ridge National Laboratory. ([2388, Oak Ridge National Laboratory, 2020](29_references.md#source-2388))
102. **Schneider, I., Xu, H., Benecke, S., Patterson, D., Huang, K., Ranganathan, P. and Elsworth, C. (2025).** *Life-Cycle Emissions of AI Hardware: A Cradle-To-Grave Approach and Generational Trends.* arXiv:2502.01671. ([2394, Schneider et al., 2025](29_references.md#source-2394))
103. **North American Electric Reliability Corporation (2025).** *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions* (published 8 January 2025). NERC. ([2321, North American Electric Reliability Corporation, 2025](29_references.md#source-2321))
104. **North American Electric Reliability Corporation (2026).** *Level 3 Alert, Essential Action to Industry: Computational Load Modeling, Studies, Instrumentation, Commissioning, Operations, Protection, and Control* (initial distribution 4 May 2026). NERC. ([2322, North American Electric Reliability Corporation, 2026](29_references.md#source-2322))
105. **ENTSO-E (2025).** *ENTSO-E position on the need for national connection requirements to ensure EU power system stability* (approved 11 December 2025, System Development Committee). ENTSO-E. ([2323, ENTSO-E, 2025](29_references.md#source-2323))
106. **Li, P., Yang, J., Islam, M. A. and Ren, S. (2025).** *Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models.* arXiv:2304.03271 (v5, 26 March 2025; accepted by Communications of the ACM). ([2395, Li et al., 2025](29_references.md#source-2395))
107. **Uptime Institute (2025).** *Uptime Institute Global Data Center Survey 2025 (Keynote Report 180).* Uptime Institute. ([2396, Uptime Institute, 2025](29_references.md#source-2396))
108. **Sveriges riksdag (2025).** *Cybersäkerhetslag (2025:1506).* Svensk författningssamling, issued 11 December 2025. ([2276, Sveriges riksdag, 2025](29_references.md#source-2276))
