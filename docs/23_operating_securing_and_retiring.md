# Operating, securing and retiring AI hardware {#operating-securing-and-retiring-ai-hardware}

Hardware that has been chosen, housed and powered still has to be run, defended and taken out of service, and each activity puts a different part of the token ledger at risk. This chapter concerns **L1 Silicon** and **L2 Memory**, where interruptions, silent corruption and residual data originate, and **L4 Facility** and **L5 Energy**, where power events, water use and the end of a rack's life land. It uses the **token ledger** (Chapter 2), the evidence grades **E1** to **E5** and the **binding constraint**, the layer that limits a system now. The failure rate of the fleet is an operating loss within L1 and L2, not a layer. It tests **T5** (dependency: firmware, attestation and vendor-run services as architectural risk), touches **T2**, and adds one datum to **T3** (the facility's protection settings are fixed at design, Proposition 8). Everything is defensive: attacks appear by class and are met by control, with no step, payload or proof of concept. Statements are as of 2026-12-05 unless another date is given.

*Research question: Which operating, security and retirement controls does AI hardware need, which of them does the published evidence support at the scale at which it was measured, and which rest on evidence too thin to build on?*

*Answer in brief: The evidence is mostly training at 1,000 to 16,000 GPUs; it covers no inference fleet and no estate of 100 to 1,000 GPUs. In it interruption is the normal state, so the ledger counts goodput and names its definition, and standard screening can miss silent data corruption. Four of the five layers of the attack surface have documented flaws and a control; the supply chain has no observed incident. The counter-position, that confidential computing on accelerators is mature enough for regulated workloads, is supported for a software or logical-access adversary on a supported platform (vendor design statements, E3; overhead data, E4) and not supported for a physical adversary (E2). Isolation is a ladder climbed by tenant trust, and the sanitising of accelerator boards, network cards and data-processing units is not publicly documented. T3 stays open; T5 is documented at the container toolkit and open at attestation and for AMD.*

![Lifecycle of AI hardware from procurement to retirement, with the control at each stage](images/diagram_23_operating_lifecycle.png)

*Figure 23.1: The lifecycle of an accelerator estate from procurement to retirement, with the control that belongs to each stage. Illustrative: the book's own arrangement of sources cited in the text.*

## The argument in eight propositions

1. Interruption is the normal state of synchronous training at scale, so the ledger counts goodput under a named definition; no inference-fleet figure was found.
2. Silent data corruption is a defect of the ledger; accelerator evidence is thin and standard screening misses defective devices.
3. The ledger can be observed from API tokens, device and facility power and job state, but every energy term needs a stated boundary.
4. The attack surface is layered, and each documented class has a control that maps to NIS 2 (Directive (EU) 2022/2555), the Cyber Resilience Act (Regulation (EU) 2024/2847) and, for Hansa Mutual, DORA (Regulation (EU) 2022/2554).
5. Confidential computing on accelerators fits named threat models and workloads; otherwise it is a pilot.
6. Multi-tenant isolation is a ladder, and the rung follows tenant trust.
7. Retirement is a security, export and circularity event; sanitising accelerator boards is not publicly documented.
8. The 2024 loss of about 1,500 MW of data-centre load followed the data centres' own protection settings, so power events are an operating risk of the facility.

## Interruption is the normal state (Proposition 1)

A well-documented large run is Meta's pre-training of Llama 3 405B on up to 16,000 H100 GPUs. In a 54-day snapshot the operator recorded 466 job interruptions, 47 planned and 419 unexpected ([15, Llama Team, 2024](29_references.md#source-15)), about eight unexpected ones a day (the book's arithmetic, E5). It attributes about 78 per cent to confirmed or suspected hardware issues, reports manual intervention only three times and an effective training time above 90 per cent on its own definition. Its Table 5 counts the GPU-related causes (faulty GPU 148, HBM3 memory 72, SRAM 19, system processor 17, thermal interface and sensor 6, silent data corruption 6) as 268 of 419, or 64.0 per cent (derived); the paper's text gives 58.7 per cent from its printed percentage column, which disagrees with the counts, so both are given. It is an operator-reported result (E4) for one run and one window, not a fleet-independent failure rate, and no source opened gives one.

Peer-reviewed cluster data show the dependence on job size. Meta's research clusters (11 months, about four million jobs) give a mean time to failure of 7.9 hours for 1,024-GPU jobs against 47.7 days for 8-GPU jobs, about two orders of magnitude lower. The authors project 1.8 hours for 16,384-GPU jobs and 0.23 hours for 131,072-GPU jobs from a model validated against 4 to 512 servers on one cluster. The measurements are E2; the first projection is *expected* on the model's basis and the second lies far outside the validated range and is *speculation* (both E5, derived from the model) ([699, Kokolis et al., 2025](29_references.md#source-699)).

Grades follow one rule here: E2 for an analysis of a trace or data set with a described method in a peer-reviewed or archival paper; E3 for vendor and consortium documentation; E4 for an operator's or discoverer's statement about its own system or results, and for preprints without a confirmed venue; E5 for the book's derivation.

| Source | Scale and period | Finding | Grade |
|---|---|---|---|
| Acme, Shanghai AI Laboratory ([1171, Hu et al., 2024](29_references.md#source-1171)) | 4,704 A100, six months | Infrastructure failures took over 82% of GPU time of failed jobs but 11% of their count | E4, preprint; venue unconfirmed |
| MegaScale, ByteDance ([600, Jiang et al., 2024](29_references.md#source-600)) | Over 10,000 GPUs, weeks | More than 100 restarts; over 90% of faults recovered automatically | E4 |
| OPT-175B team notes ([1211, Meta AI & metaseq team, 2022](29_references.md#source-1211)) | 1,024 A100 | About 90 restarts; about two machines down a day | E4 |
| Delta, NCSA ([1210, Cui et al., 2025](29_references.md#source-1210)) | 1,056 A100 and H100, 2.5 years | Node availability 99.4% (A100) and 99.3% (H100), 9 to 10 minutes down a day; H100 memory errors 3.2 times more frequent per GPU (mean time between errors 3.2 times lower), but per GB the mean time between errors is only 24% lower; the H100 is the 96 GB GH200 variant on one HPC system with an academic workload mix, and row remapping and error containment mitigated 92% of uncorrectable H100 memory errors; about 5% overprovisioning needed for 99.9% job availability | E2; the last figure is from emulation |

Each row is one operator, one generation and one period; what carries across is qualitative: failure scales with job size and one failure can restart a synchronous job ([15, Llama Team, 2024](29_references.md#source-15)).

All interruption and goodput evidence here is training at 1,000 to 16,000 GPUs on research or hyperscale systems. No inference-fleet figure was found, and none covers an estate of 100 to 1,000 GPUs. Two rows transfer best: the 47.7-day mean time to failure of an 8-GPU job, which fits one node, and Delta's node availability of 99.3 to 99.4 per cent. For an inference estate this chapter supports only that a replica fails and capacity is lost, without restarting a synchronous job (the book's reading, E5); it gives no reserve figure.

### Goodput is not utilisation

If interruption is normal, utilisation cannot anchor the ledger. The sources define the productive fraction in four non-equivalent ways, and utilisation is itself several quantities:

| Measure | Definition as the authors give it | Grade |
|---|---|---|
| Effective training time, Meta ([15, Llama Team, 2024](29_references.md#source-15)) | Useful training time over elapsed time; above 90% reported | E4 |
| ETTR, Meta clusters ([699, Kokolis et al., 2025](29_references.md#source-699)) | Productive runtime over wallclock of a job run; includes queue time in a multi-tenant cluster | E2 |
| Effective training time, ByteDance ([600, Jiang et al., 2024](29_references.md#source-600)) | Iterations times iteration time over total training time | E4 |
| ML Productivity Goodput, Google ([1219, Wongpanich et al., 2025](29_references.md#source-1219)) | Scheduling times Runtime times Program Goodput; work since the last checkpoint does not count | E4 |
| Utilisation quantities, not goodput | MFU, observed over theoretical peak tokens per second, 46.2% for PaLM 540B ([17, Chowdhery et al., 2022](29_references.md#source-17)); scheduler allocation, 83% and 85% on two clusters ([699, Kokolis et al., 2025](29_references.md#source-699)); driver-reported GPU utilisation, median 97% and 99% in Acme against 48% and 4% in two other traces, which the authors call a weak indicator ([1171, Hu et al., 2024](29_references.md#source-1171)); hardware utilisation of GPUs in use, about 52% in a 2017-era trace in which about 30% of jobs were killed or failed ([1220, Jeon et al., 2019](29_references.md#source-1220)) | E2 (definitions), E4 for Acme |

The last row holds the utilisation quantities that Chapter 21 separates (MFU, allocation and driver-reported utilisation; Chapter 21 adds billable utilisation, which the cost model uses). None is goodput, which counts only work that survives interruption; "utilisation" is therefore always given with its qualifier in this chapter. The ledger names its goodput definition, states what counts as productive and as elapsed, and never compares figures across definitions.

## Silent data corruption is a defect of the ledger (Proposition 2)

A silent data corruption is a fault that produces erroneous output without triggering hardware detection (E3) ([1214, George et al., 2025](29_references.md#source-1214)). In the ledger it is a defect and not an interruption: a failed job stops and is counted, whereas a corrupted one keeps producing tokens that are billed, reported and trusted. Production evidence is mostly from CPUs. Google reports "mercurial cores" at the order of a few per several thousand machines, declines to give exact rates, and expects accelerators to show the same problem (E2) ([697, Hochschild et al., 2021](29_references.md#source-697)). Meta's testing across hundreds of thousands of machines detected hundreds of faulty CPUs (E4) ([696, Dixit et al., 2021](29_references.md#source-696)).

On accelerators the evidence is recent and from one operator. ByteDance's OSDI 2026 study of 23 GPUs already identified as defective in one fleet reports, from the authors' experience, that standard microbenchmark isolation missed over 60 per cent of them (a miss rate among devices found by other means, not the sensitivity of screening), that corruption often arises with ageing and is data-dependent, and that ECC and thermal protections do not capture these flips (E2) ([1212, Zheng et al., 2026](29_references.md#source-1212)). An online detector in a production deployment of 3.5 times 10^7 GPU-hours identified 18 incidents and 13 faulty GPUs at 0.86 per cent overhead (E2) ([1213, Lei et al., 2026](29_references.md#source-1213)). Thirteen in 35 million GPU-hours is about 0.37 per million (E5), a detected count and so a lower bound. Six of Llama 3's 419 interruptions were attributed to corruption; undetected corruption is not counted.

Two consequences follow. The OCP white paper notes that inference under tight correctness requirements is susceptible, and that in training a numerical fault may appear as loss divergence only after many iterations ([1214, George et al., 2025](29_references.md#source-1214)); no inference-specific rate was found. And the control is a combination: screening at acceptance and periodically, replaying the workload that triggered a suspicion (which mitigated 40 production incidents in the ByteDance system), and end-to-end checks on results; screening alone is not sufficient.

## Observing the token ledger in operation (Proposition 3)

Chapter 2 defines the token ledger and Chapter 15 holds the record; this section concerns the instruments that feed it once a system runs. Three observation points exist.

**Tokens at the API.** OpenTelemetry's generative-AI conventions define token counts as monotonic counters of input and output tokens, where output includes reasoning tokens and input includes cached tokens; they warn that summing token attributes over all spans double counts ([1218, OpenTelemetry, 2026](29_references.md#source-1218)). Decode latency is defined from request duration, time to first token and output tokens ([1217, OpenTelemetry, 2026](29_references.md#source-1217)). Both have the status Development, and names have moved: the earlier histogram `gen_ai.client.token.usage` is superseded by counters, so a ledger naming it is out of date.

**Power at the device and the facility.** NVIDIA's DCGM exposes board power (field 155), cumulative energy in millijoules (156), a GPU utilisation ratio (203), XID errors (230), ECC counts and row remapping; field names differ between releases and dashboards, so a metric name is checked against the tool version, and every value is GPU-reported and not wall power (E3) ([1215, NVIDIA, 2026](29_references.md#source-1215)). At the facility, Delegated Regulation (EU) 2024/1364, which Chapter 22 treats, fixes E_IT at the UPS output and E_DC at the input of the data-centre system before the supply transfer switchgear ([885, European Commission, 2024](29_references.md#source-885)). ISO/IEC 30134-2 specifies PUE with three measurement categories; only its preview was available, and a newer edition may have replaced the 2016 text ([1222, ISO/IEC, 2016](29_references.md#source-1222)).

**Job state.** Interruptions, restarts, queue time and checkpoint loss come from the scheduler; the dcgm-exporter publishes the device fields in the Prometheus format ([1216, NVIDIA, 2026](29_references.md#source-1216)).

What no source supplies is the join. MLPerf Power (more than 20 organisations, 1,841 measurements from 60 systems) counts compute, interconnect and cooling in principle, but at the 10,000-GPU scale estimates switches, calls cooling power future work, and rejects PUE as a metric of ML system efficiency (E2) ([28, Tschand et al., 2025](29_references.md#source-28)). No source opened gives joules per token for an operating fleet, at the system wall or at a facility meter, under a published method (E5, this chapter's search), so a figure carries its boundary. With assumed inputs, 5.0 kWh (18 MJ) reported by a node's GPUs in an hour against 9.0 million output tokens gives 2.0 J per token at the `gpu` boundary; host, network, conversion and cooling lie outside it, and multiplying by a facility PUE does not repair that, because PUE is a facility ratio.

The artefact for version control is a metrics definition: each ledger term mapped to a metric, a definer, a boundary and a maturity status, with the stated model, precision, context length and latency target held once for the block. Boundaries follow Chapter 2: `system_at_wall` is the AC input of the system under test, as MLPerf Power measures it, and `facility_at_meter` is facility energy at a named facility meter. `it_at_ups` is E_IT and `facility_at_input` is E_DC of Regulation 2024/1364. `gpu`, the DCGM board, is this chapter's addition and is comparable with no other boundary. The other ledger terms (tokens per second per user, accelerator and rack; euro per million tokens) are defined in Chapters 2, 15 and 21. The block shows the terms this chapter adds.

```yaml
metrics_definition:
  version: "2026-12-05"
  owner: "platform operations lead"
  review: "quarterly, and at any driver, DCGM or OpenTelemetry version change"
  stated_with: [model, precision, context_tokens, latency_target_ms]
  boundaries: [gpu, system_at_wall, it_at_ups, facility_at_input, facility_at_meter]
  rules: ["one boundary per energy figure", "one goodput definition per figure", "metric name checked against the tool version"]
  terms:
    - term: tokens_counted_output
      metric: "gen_ai.client.inference.usage.output_tokens"
      defined_by: "OpenTelemetry GenAI conventions [1218]"
      boundary: "API client or gateway; tokens as reported by software"
      maturity: "Development; names have changed"
    - term: joules_per_token_gpu
      metric: "DCGM total energy (mJ) delta / tokens_counted_output delta"
      defined_by: "NVIDIA DCGM [1215], derived"
      boundary: "gpu: GPU board only; excludes host CPU, memory, network, conversion, cooling"
      maturity: "vendor documentation; derived"
    - term: joules_per_token_facility_input
      metric: "facility energy at the supply input / tokens"
      defined_by: "E_DC of Regulation 2024/1364 [885]; the token join is the book's"
      boundary: "facility_at_input: before the supply transfer switchgear, whole building or a stated share"
      maturity: "no source gives a published fleet method"
    - term: goodput
      metric: "one of: Meta ETTR, ByteDance effective training time, Google ML Productivity Goodput"
      defined_by: "[699], [600], [1219]"
      boundary: "name the definition; state what counts as productive and as elapsed; never compare across definitions"
      maturity: "authors' definitions; not interchangeable"
```

## A layered attack surface (Proposition 4)

The attack surface of an AI host is the sum of layers that different suppliers own and different teams patch. Four of the five layers below have documented flaws; for the supply chain no incident on accelerators was found. Counts of bulletins measure disclosure effort and not exposure. Vendor bulletins are E3, academic papers and technical write-ups with a described method E2, and press reports of a discoverer's claim E4, under the rule given in Proposition 1.

| Layer and class | Evidence found | Control (the book's reading) | Hook (the book's mapping) |
|---|---|---|---|
| Container runtime and toolkit: a crafted image reaching the host | CVE-2024-0132 (bulletin 2024-09-25, CVSS 9.0 Critical, fixed in 1.16.2) and CVE-2025-23266 (bulletin 2025-07-15, 9.0 Critical, fixed in 1.17.8): two Critical flaws in one toolkit in ten months ([1223, NVIDIA Corporation, 2024](29_references.md#source-1223)) ([1225, NVIDIA Corporation, 2025](29_references.md#source-1225))) ([1226, Wiz Research, 2025](29_references.md#source-1226)); Intel's Gaudi runtime advisory INTEL-SA-01489 is an advisory against the same component type ([1231, Intel Corporation, 2026](29_references.md#source-1231)) | Patch with evidence; no untrusted images on shared hosts; reassess vendor scores locally | NIS 2 Article 21(2)(e); DORA Article 9(4)(f) |
| Drivers | NVIDIA's 2026 driver bulletins list 5 CVEs in January ([1224, NVIDIA Corporation, 2026](29_references.md#source-1224)), 15 in May ([1229, NVIDIA Corporation, 2026](29_references.md#source-1229)) and 114 in September ([1228, NVIDIA Corporation, 2026](29_references.md#source-1228)). The scopes differ (September covers GeForce, RTX and Quadro and Windows drivers as well as data-centre Linux, and was read in part), so the counts are not a series ([1230, NVIDIA Corporation, 2026](29_references.md#source-1230)) | Machine-readable intake (CSAF, on GitHub from 2026-10-01); inventory-driven matching | NIS 2 Article 21(2)(e); DORA Article 9(4)(e), (f) |
| BMC and firmware: signature-verification bypass | Supermicro CVE-2025-7937 and CVE-2025-6198 (High, 7.2); no exploitation known to the vendor; needs high privileges, so exposure depends on who reaches the update path ([1237, Supermicro, 2025](29_references.md#source-1237)). The discoverer, Binarly, is reported to say that CVE-2025-7937 bypasses the fix for CVE-2024-10237 and could give persistent control of both the BMC and the host operating system, and the press report scores the flaws 6.6 and 6.4 where the vendor gives 7.2: an allegation not verified here and a scoring difference (E4) ([1238, The Hacker News, 2025](29_references.md#source-1238)) | Segment management planes; hardened credentials ([1240, CISA and NSA, 2023](29_references.md#source-1240)); firmware resiliency ([1239, NIST, 2018](29_references.md#source-1239)); attestation standards ([1241, DMTF, 2025](29_references.md#source-1241)) ([1242, Trusted Computing Group, 2026](29_references.md#source-1242)) | NIS 2 Article 21(2)(d), (e), (i); CRA Article 13 (manufacturer) |
| Memory and side channels | GPUHammer flips in GDDR6 on an RTX A6000, none reported on an A100 or RTX 3080 ([1234, University of Toronto & SITH Lab, 2025](29_references.md#source-1234)); LeftoverLocals (CVE-2023-4969) on AMD, Apple and Qualcomm GPUs ([1232, Trail of Bits, 2024](29_references.md#source-1232)); GPU.zip through a browser graphics path, relevance to AI compute unproven ([1233, Wang et al., 2024](29_references.md#source-1233)) | System-level ECC (up to 10% slowdown, about 6% capacity on the A6000) ([1234, University of Toronto & SITH Lab, 2025](29_references.md#source-1234)); clear local memory; do not mix tenants of different trust on a device | NIS 2 Article 21(2)(e), (i) |
| Supply chain | No supply-chain incident on AI accelerators was found; the sources are frameworks: tampered, counterfeit or poorly built products ([1245, Boyens et al., 2022](29_references.md#source-1245)) and ATLAS technique AML.T0010.000 ([1227, MITRE, 2025](29_references.md#source-1227)) | SBOM and hardware inventory; supplier criteria that include diversifying sources ([1202, European Commission, 2024](29_references.md#source-1202)); firmware provenance | NIS 2 Article 21(2)(d), 21(3); CRA Annex I Part II (software bill of materials) |

The limits matter as much as the rows. Two Critical flaws in ten months are two data points and not a rate. NVIDIA states that its scores are to be reassessed locally. Container Device Interface mode, which avoided the 2024 flaws, was itself affected in 2025 before toolkit 1.17.5, so it is not a standing mitigation. Wiz, the discoverer, warns that an escaped container on multi-tenant infrastructure could reach other customers' data, a reported consequence and not a measured incident. A secondary report of GPUThor says ECC does not remove the risk on four RTX workstation cards; A100 and H100 were not tested ([1235, The Hacker News, 2026](29_references.md#source-1235)).

**Scope on AMD.** This edition does not cover AMD advisories, because AMD's security-bulletin pages could not be retrieved; AMD appears only in LeftoverLocals, where AMD devices remained impacted at publication. A buyer should obtain AMD's advisory history directly.

**Vendor remote services.** These bear on T5 and are known only from secondary reports (E4). The Register reports an opt-in, customer-installed fleet-management service and a spokesperson saying "There is no kill switch" ([1244, The Register, 2025](29_references.md#source-1244)). A United States proposal to require location verification for advanced AI chips, which the Semiconductor Industry Association opposed as "new, untested, and potentially infeasible", was one of three chip-security bills considered for the Senate defence authorisation in November 2026; it is not law ([1266, MIT Technology Review, 2026](29_references.md#source-1266)). No primary vendor page was opened, so what such a service logs, and whether a buyer can decline it, is for the vendor to state.

### What the law attaches to these controls

Chapter 22 owns the scope and dates of the instruments; their articles serve here as controls, and the mapping of controls to articles in the table above is the book's reading, not a statement of the instruments, and not legal advice. NIS 2 Article 21(2) lists ten minimum measures, including supply chain security (d), security in acquisition, development and maintenance with vulnerability handling (e), effectiveness assessment (f), cryptography (h) and asset management (i), within the all-hazards approach of Article 21(1) ([1141, European Union, 2022](29_references.md#source-1141)). Point (d) is limited to direct suppliers and names no accelerator vendors; applying it to them is the book's reading. Article 22 permits coordinated assessments of critical ICT supply chains, and Article 21(3) requires entities to take results into account; the Commission's toolbox of 13 February 2026 published two assessments, on connected vehicles and on detection equipment, none on AI accelerators, none was found as of 2026-12-05 ([1243, European Commission, 2026](29_references.md#source-1243)). Article 23(4) sets clocks of 24 hours, 72 hours and one month.

For the product, the Cyber Resilience Act places duties on the manufacturer: a support period of at least five years unless the product is expected to be in use for less time (Article 13(8)), each security update kept available for at least ten years or the rest of the support period, whichever is longer (Article 13(9)), vulnerability handling including a software bill of materials (Annex I Part II) and reporting of actively exploited vulnerabilities under Article 14, which has applied since 11 September 2026 (Article 71(2)) ([1203, European Union, 2024](29_references.md#source-1203)). Servers and accelerators are not listed in Annexes III and IV, which name microprocessors and ASICs with security-related functions, hypervisors, container runtimes and physical and virtual network interfaces; whether a given processor, network card or data-processing unit is listed is for the manufacturer to classify ([1204, European Commission, 2025](29_references.md#source-1204)). The main obligations apply from 11 December 2027 (*expected*, Article 71(2); Chapter 22); under Article 69(2) products placed on the market before that date are covered only after a substantial modification, except for the Article 14 reporting duties, which Article 69(3) extends to them.

For Hansa Mutual as an insurer, DORA (Article 2(1)(n)) gives the equivalent hooks ([1287, European Union, 2022](29_references.md#source-1287)). Article 8(4) and (6) require an inventory of ICT assets including hardware, the legal basis for an accelerator inventory; Article 9(4)(e) and (f) require change management and patch policies; Article 28(3) requires a register of ICT third-party arrangements and Article 28(8) exit strategies. The first list of 19 designated critical providers (18 November 2025) names 19 providers, among them cloud and data-centre providers (AWS, Google Cloud, Microsoft, Oracle, Equinix and Digital Realty's InterXion, for example); neither CoreWeave nor NVIDIA is on it (list read 2026-12-05), so a GPU cloud outside it is not under direct oversight, until the list is revised ([1288, ESAs, 2025](29_references.md#source-1288)). German rules are outside this edition.

On scope, Article 1(2) of DORA makes it a sector-specific act for the purposes of NIS 2 Article 4 where a financial entity is also an essential or important entity under national NIS 2 rules, and Article 4(1) of NIS 2 disapplies the corresponding NIS 2 provisions where the sector-specific requirements are at least equivalent in effect; recital 16 of DORA calls it lex specialis. Which Hansa entities fall where, and the national rules, are outside this edition and not legal advice; the architectural implication is that Hansa builds its inventory, patching and incident clocks to DORA and checks NIS 2 only for entities DORA does not cover.

### Conclusions: procurement and patching

The buyer's implication, the book's reading, is to ask each vendor now for the support-period end date, the software bill of materials and the vulnerability policy, because the main obligations bind products placed on the market from 11 December 2027 and hardware bought today mostly falls outside them, apart from the reporting duties (*expected*, as a consequence of Articles 69(2) and 71(2)). Patching treats the toolkit, drivers, BMC and firmware as separate layers with separate owners and matches every bulletin against one inventory.

## Confidential computing on accelerators (Proposition 5)

The counter-position is that confidential computing on accelerators is ready for regulated workloads. It deserves its best statement first.

### The case for adoption

NVIDIA documents Hopper and Blackwell confidential computing as an extension of a confidential virtual machine on the CPU (AMD SEV-SNP or Intel TDX). CPU-to-GPU traffic crosses PCIe through encrypted bounce buffers, and keys sit where the hypervisor cannot read them and are destroyed at teardown or reset (E3) ([1247, NVIDIA, 2025](29_references.md#source-1247)). Blackwell adds encrypted NVLink for up to eight GPUs per virtual machine, and a standardised route (TDISP and IDE) removes the bounce buffer where CPU, GPU, switch and firmware support it ([1248, NVIDIA (n.d.), n.d.](29_references.md#source-1248)). These are vendor design statements and not independent tests. Microsoft announced general availability of Azure confidential virtual machines with H100 GPUs on 24 September 2024, initially in East US 2 and West Europe (regions at launch; E3) ([1254, Microsoft, 2024](29_references.md#source-1254)). Google Cloud documents confidential virtual machines with GPUs, but its page carries no general-availability label or date, so that status is unverified ([1255, Google Cloud, n.d.](29_references.md#source-1255)). Intel reports a 2025 review of TDX Module 1.5 with Google, which found five vulnerabilities, all patched, and flagged 35 further weaknesses or suggestions (E3, Intel's account) ([1259, Intel, 2026](29_references.md#source-1259)). For an operator that controls its facility, access to the memory bus is already restricted by physical security, which is the strongest practical argument for adoption (the book's reading).

The measured cost can be low. A benchmark study on H100 NVL and H200 NVL GPUs reports an average throughput overhead below 9 per cent, falling towards zero for larger models and longer sequences, and attributes it to encrypted CPU-GPU transfers and not to computation on the GPU. Other studies find more, so the three are set side by side:

| Study | Hardware and CPU environment | Workload | Reported effect | Grade and limit |
|---|---|---|---|---|
| Zhu et al. ([1250, Zhu et al., 2024](29_references.md#source-1250)) | H100 NVL (SEV-SNP) and H200 NVL (TDX) | Inference benchmark; the largest model ran at about 2.5 tokens per second | Throughput overhead below 9% on average (abstract: below 7% for most typical queries); time to first token +18.02% (H100, one model) and +25.60% (H200); inter-token latency +5.29% and +6.87% | E4, preprint; GPUs ran under different CPU environments; the near-zero figure may not carry to heavier load |
| Martínez Ibarra et al. ([1251, Martínez Ibarra et al., 2025](29_references.md#source-1251)) | One H100 virtual machine | Models swapped in and out | Latency about 20 to 30% lower and throughput 45 to 70% higher without protection | E4, abstract only; model loading is the worst case for encrypted transfer |
| Wang et al. ([1252, Wang et al., 2026](29_references.md#source-1252)) | One H100, Intel TDX | Two models at a fixed request rate | Throughput down 17.7% and 21.1% | E4, preprint |

The range runs from near zero to more than 45 per cent and is a property of workload (transfer-bound against compute-bound), hardware and software version, which is why rule 3 below asks for a measurement on the organisation's own workload. The Commission's code of practice for general-purpose AI models with systemic risk lists confidential computing on attested hardware among measures "as appropriate" ([1180, European Commission, 2025](29_references.md#source-1180)), and Article 55(1)(d) of the AI Act (Regulation (EU) 2024/1689) requires adequate cybersecurity protection without naming a technique ([725, European Union, 2026](29_references.md#source-725)).

### The case against, and the limits

*Threat model.* NVIDIA lists protection against PCIe and DDR interposers as a goal and basic physical attacks as in scope, and puts sophisticated physical attacks and denial of service out of scope ([1247, NVIDIA, 2025](29_references.md#source-1247)). The GPU mode depends on the CPU environment, and the researchers behind three papers report that Intel and AMD said that DRAM-interposer attacks lie outside the threat models of those environments; the researchers' project pages are the source here. Intel's security announcement 2025-10-28-001, read on 2026-12-05, says the TEE.Fail research "does not change Intel's previous out of scope statement for these types of physical attacks"; AMD's position rests on press reports and was not read from a primary page (unverified). WireTap extracted an SGX attestation key on DDR4; Battering RAM reports breaking SEV-SNP attestation on fully patched DDR4 systems; TEE.fail targets DDR5 and reports that forged CPU attestations, with GPU attestation reports not bound to a specific confidential virtual machine, let an attacker present a report relayed from another provider's GPU (E4, from the authors' project pages and not the papers) ([1258, Seto et al., 2025](29_references.md#source-1258)) ([1257, De Meulemeester et al., 2026](29_references.md#source-1257)) ([1256, Chuang et al., 2026](29_references.md#source-1256)). Battering RAM's page does not confirm that TDX is affected, and the chapter does not say it is. The Confidential Computing Consortium's model counts bus monitoring as an in-scope basic physical attack ([1265, Confidential Computing Consortium, 2022](29_references.md#source-1265)).

*Interconnect.* In the Hopper multi-GPU mode, GPU-to-GPU NVLink traffic is not encrypted, and the mode is limited to eight-GPU, four-NVSwitch HGX systems; NVIDIA's release notes list no key rotation and a crash on initialisation-vector exhaustion, so the feature set is still moving ([1248, NVIDIA (n.d.), n.d.](29_references.md#source-1248)).

*Assurance.* GPU attestation is offered as NRAS, a cloud service run by NVIDIA that logs the requester's IP address and GPU identity ([1249, NVIDIA (n.d.), n.d.](29_references.md#source-1249)); local verification without NVIDIA's reference and revocation services is unconfirmed. RFC 9334 describes a processor-independent attestation architecture that in principle separates the verifier from the vendor ([1268, Birkholz et al., 2023](29_references.md#source-1268)), an architecture and not a statement about any product. A 2026 academic analysis of H100 confidential computing (an arXiv paper listed in the MLSys 2026 programme) found several data paths that are not fully protected, including a possible timing channel; it reports no demonstrated breach, states that its authors disclosed the findings to NVIDIA (remediation status not established), tested one passed-through H100, and calls the system proprietary and difficult to inspect (E2) ([1253, Gu et al., 2026](29_references.md#source-1253)). RAND's 2024 report called GPU confidential computing "still nascent" and said that current implementations did not protect against physical attacks ([1246, Nevo et al., 2024](29_references.md#source-1246)), a mid-2024 position cited as history. The Bank for International Settlements' 2026 paper on trusted execution environments (not on GPUs) warns that vendor-specific attestation can create operational dependencies and that an outdated image on an allow list can give false assurance ([1267, Fetzer et al., 2026](29_references.md#source-1267)).

*Sovereignty.* The Commission's Cloud Sovereignty Framework (SEAL-0 to SEAL-4) speaks of full control of data including encryption control but, in the guidance read, not of attestation, and the EU scheme EUCS had not been adopted as of 3 November 2025 ([680, European Commission, 2026](29_references.md#source-680)) ([1269, Bômont, 2025](29_references.md#source-1269)). A vendor-run attestation service would be a non-EU dependency to assess under such criteria (the book's inference). Whether AMD offers GPU-level confidential computing for Instinct is open.

### Conclusions: a verdict and a decision rule for confidential computing on accelerators

The counter-position is supported for a software or logical-access adversary on a supported platform, on vendor design statements (E3) and overhead data that are preprints (E4), with no breach demonstrated by the one academic analysis (E2) and no independent test of that case beyond it. It is not supported for a physical adversary, where researchers report breaks of the CPU environments the GPU mode depends on (E2). "Suitable" is used in a defined sense: four conditions the buyer can check, one rule each. They are a procedure and not evidence that the technique works; the evidence is in the two preceding subsections. The rule is the book's own conclusion; where a condition fails, the answer is a pilot with physical controls added.

1. Adversary. Write the threat model first. If the adversary is software or logical access the operator does not control (a hypervisor, a host administrator, a co-tenant), the technique addresses it as designed, and the evidence supports a pilot for regulated workloads and production use only where rules 2 to 4 also hold. If the adversary can reach the memory bus or interconnect physically (an insider, a compromised colocation tenant, a state), do not rely on the technique alone: add physical controls and treat attestation as evidence to weigh. NVIDIA treats basic physical attacks as in scope, while the researchers report that DRAM interposers lie outside the threat models of the CPU environments the GPU mode depends on, and Intel's announcement says so for TEE.Fail.
2. Platform. Use only a configuration on the vendor's supported list. Do not use the Hopper multi-GPU mode where traffic between GPUs must stay confidential; for Blackwell's encrypted mode, confirm that the platform is on the list.
3. Overhead. Measure on the organisation's own workload, including time to first token and model-loading time, since the published range is wide, and re-test at every driver and firmware release.
4. Verifier. Decide who verifies. If the verifier is the vendor's service, record it as a dependency (T5) with an exit path and count its availability in the service level. The relay of an attestation report between providers that TEE.fail reports is a logical attack on the verifier and bears on this rule.

Confidential computing is not a legal requirement. Regulation (EU) 2016/679 (GDPR) Article 32(1) names pseudonymisation and encryption among appropriate measures, chosen with regard to the state of the art, cost and risk ([760, European Union, 2016](29_references.md#source-760)); protecting data in use is an architectural measure to justify in a risk assessment, not legal advice.

## Isolation is a ladder (Proposition 6)

Sharing an accelerator is a choice among mechanisms with different guarantees that the documentation does not rank; the order below, from least to most sharing, is the book's reading.

| Rung | What the vendor documents | What research or documentation adds |
|---|---|---|
| Dedicated device or node | One tenant per device | Removes device-level channels; host, BMC and network stay shared concerns |
| NVIDIA MIG | Up to seven instances; memory controllers, DRAM address buses, L2 cache banks and crossbar ports assigned uniquely to each; fault isolation and quality of service ([1260, NVIDIA (n.d.), n.d.](29_references.md#source-1260)) | In 2026, timing leakage across instances: an attacker in one can infer a victim's kernel launch patterns, not read its memory ([1264, Gu et al., 2026](29_references.md#source-1264)). Combination with confidential-computing mode not verified |
| AMD Instinct partitions | Partitions appear as independent GPUs, but all partitions in a socket share HBM, power and thermal budget and PCIe bandwidth ([1262, AMD (n.d.), n.d.](29_references.md#source-1262)) | No cache or fault isolation guarantee in the text read; vendor claims of full isolation are outside this edition |
| NVIDIA MPS | Fully isolated client address spaces, limited error containment (a fatal fault notifies all clients on those GPUs), same-user clients, a multiuser mode that drops isolation between users ([1261, NVIDIA (n.d.), n.d.](29_references.md#source-1261)) | Address isolation does not cover timing or fault effects |
| Time-slicing and vGPU | Not covered | Their documentation is outside this edition, so they are not ranked; a vGPU Manager appears in the 2026 driver bulletins and is part of the patch surface |

Residual memory is a separate cross-tenant class: LeftoverLocals let a kernel read local memory left by another process on AMD, Apple and Qualcomm GPUs, with NVIDIA reporting itself not affected and vendor status given as of January 2024 only ([1232, Trail of Bits, 2024](29_references.md#source-1232)) ([1263, CERT Coordination Center, 2024](29_references.md#source-1263)). Earlier work showed that a spy sharing a GPU at fine granularity could infer a network's structure ([1236, Naghibijouybari et al., 2018](29_references.md#source-1236)).

### Conclusions: a rung rule for isolation

The rung follows tenant trust, the book's rule. Workloads of one team under one data classification can share under MPS with patching and logging. Units of one organisation with different data classes belong on hardware partitions with residual-memory clearing and a patch policy that counts the toolkit and driver as part of the isolation. External or unknown-trust tenants belong on dedicated devices or nodes, with confidential computing added where the previous section's threat model applies. The top rung gives up the utilisation that sharing recovers, at a cost no source read quantifies; cloud operators run MIG and vGPU for external tenants at scale with compensating controls this chapter did not examine, so this is a conservative default and not a claim that lower rungs are unsafe.

## Retirement as a security, export and circularity event (Proposition 7)

### Sanitisation, and what is publicly documented

NIST SP 800-88 Revision 2 (September 2025) defines three sanitisation methods: clear, purge and destroy. For flash media overwriting is insufficient; cryptographic erase is a purge technique whose assurance depends on key strength and the absence of recoverable key copies. The scope includes volatile media, and for items with several memory types the guideline tells the reader to ask the vendor for a statement of volatility (E2) ([1270, Chandramouli & R. and Hibbard, 2025](29_references.md#source-1270)). It does not name high-bandwidth memory or accelerator boards, so applying it to them is the book's inference. No statement of volatility for a data-centre accelerator was found, and no vendor document found lists the persistent state of a GPU baseboard, a network card or a data-processing unit; that those hold persistent state is the book's inference. AWS publishes that all data-storing media is sanitised before demanufacturing, a self-reported statement (E4) that concerns storage media and does not mention accelerator baseboards ([1221, AWS, 2023](29_references.md#source-1221)).

| Item | What is documented | Limit |
|---|---|---|
| Hopper H100 ([1271, NVIDIA, 2023](29_references.md#source-1271)) | Firmware scrubs memory, registers and SRAM on function-level reset before handover; confidential-mode keys are ephemeral and wiped at teardown or reset | A mode transition, not a decommissioning guarantee in NIST's terms (E3) |
| DGX H100 and H200 ([1272, NVIDIA (n.d.), n.d.](29_references.md#source-1272)) | Secure deletion documented for the system SSDs; Secure Flash prevents unsigned firmware, it does not erase | Nothing on other persistent state on the page read |
| Dell PowerEdge ([1273, Dell Technologies, 2026](29_references.md#source-1273)) | System Erase covers BIOS, iDRAC, Lifecycle Controller data, vFlash, NVDIMM, controller cache and drives | One option leaves iDRAC rollback firmware in place; servers, not GPU baseboards |
| HPE ProLiant Gen11 ([1274, Hewlett Packard Enterprise (n.d.), n.d.](29_references.md#source-1274)) | Secure erase resets iLO, erases key NVRAM and NAND, removes TPM keys and, optionally, user data | Gen11 servers only |
| Drives, OCP white paper ([1275, Hands et al., 2022](29_references.md#source-1275)) | Most drives are destroyed at end of first use; purge enables a second use | E4; authors have a commercial interest in reuse |

Beyond the Hopper row, the public record covers servers and drives and not boards, network cards or data-processing units. The search behind this statement is the chapter's own (E5: NIST, OCP and the vendor and operator pages cited here, to 2026-12-05). The strongest opposing view is that hyperscalers and server makers run contractual, non-public sanitisation procedures, so what is not publicly documented may still be practised; a buyer cannot verify it without asking, which is step 10 of the guide.

For a regulated entity the contract carries the weight. DORA Article 30(2) requires contracts to state the locations of services and data processing and to ensure access, recovery and return of data on termination, and Article 30(3)(f) requires exit strategies with a transition period for critical or important functions ([1287, European Union, 2022](29_references.md#source-1287)). The text does not mention sanitisation; a deletion-evidence clause on exit is the book's inference.

### Resale is export

A retired accelerator sold outside the Union is an export. Under Regulation (EU) 2021/821 Article 2(2), "export" includes re-export within the meaning of the Union Customs Code, and Article 3(1) requires authorisation for dual-use items listed in Annex I ([1279, European Union, 2021](29_references.md#source-1279)). Annex I has been replaced by Delegated Regulation (EU) 2026/2288, in force from 20 November 2026, with entries for advanced computing circuits and the computers containing them (Chapter 20) ([1127, European Commission, 2026](29_references.md#source-1127)). Whether a given board or server falls under them is a classification question for the exporter and legal counsel, not a conclusion of this book, and the text in force must be checked before each sale. The series' treatment of export classification is in *AI Export Control*, Chapter 6 ([8, Nordqvist, 2026](29_references.md#source-8)).

### Ecodesign, WEEE and the lives of machines

The Ecodesign servers Regulation (EU) 2019/424, Annex II point 1.2, requires joining techniques that allow disassembly of storage, memory, processors and expansion and graphics cards and a secure data deletion functionality for storage devices (both from 1 March 2020), and, from 1 March 2021, the latest firmware version from two years after first placing on the market until at least eight years after the last unit of a model, and security updates free of charge for the same eight years ([1196, European Commission, 2019](29_references.md#source-1196)). Chapter 22 treats scope; whether an eight-GPU server is in scope turns on its configuration. Under Article 13(1) of the WEEE Directive (2012/19/EU) Member States ensure that producers finance the collection, treatment, recovery and disposal of waste from users other than private households for products placed on the market after 13 August 2005, and Article 13(2) lets producers and users agree other financing methods ([1198, European Union, 2012](29_references.md#source-1198)); whether data-centre equipment falls within the exclusion for large-scale fixed installations in Article 2(4) the text does not answer.

The figures in circulation have different boundaries. The EU WEEE collection rate was 39 per cent in 2024 against a 65 per cent target, down from 48.6 per cent in 2019 (E2; other series and vintages differ) ([1281, European Environment Agency, 2026](29_references.md#source-1281)). Global statistics (62 million tonnes of e-waste in 2022, 22.3 per cent documented as formally collected and recycled) cover all e-waste and not data-centre equipment ([1280, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-1280)) (E2). Operator figures use different measures: Microsoft's 90 per cent reuse-or-recycle goal in 2024 is weight-based ([1282, Microsoft, 2025](29_references.md#source-1282)), and Google counts harvested components ([1283, Google, 2026](29_references.md#source-1283)) (E4); they are not comparable. This edition found no analysis specific to data-centre equipment waste and does not cover national producer-responsibility rules.

How long a machine is kept is T3's question, and the sources give accounting estimates and not measured service lives. Chapter 21 prints the lives disclosed in the filings of the large operators (Table 21.6): servers and network equipment are depreciated over about five to six years, with ranges from two years and extensions and shortenings in both directions in 2023 to 2025. They are management estimates, so they show how long buyers account for keeping a machine, not how long it works.

The lifetime study found is of Oak Ridge's Titan: over a six-year production period its GPUs began failing from 2016 owing to silver sulfide corrosion of a resistor, and failures correlated with heat dissipation and cooling-air transport (E2) ([1277, Shankar et al., 2020](29_references.md#source-1277)) ([1278, Oak Ridge National Laboratory, 2020](29_references.md#source-1278)). Those were GPUs of an older generation in one machine and do not transfer; they show only that service life can be shaped by a component and by the cooling design. A study by Google staff assumes a six-year life and finds embodied emissions about 10 per cent and operational about 90 per cent of an AI system's life-cycle emissions (operational about 70 per cent under market-based accounting) (E4) ([1284, Schneider et al., 2025](29_references.md#source-1284)); the ratio depends on the assumed life.

## Power events (Proposition 8)

Meta describes synchronous training as causing instant power fluctuations across the data centre on the order of tens of megawatts, an operator statement of magnitude ([15, Llama Team, 2024](29_references.md#source-15)). The North American Electric Reliability Corporation's review of 10 July 2024 reports that a 230 kV line fault led to customer-initiated loss of about 1,500 MW of voltage-sensitive load, exclusively of data-centre type, which operators had not anticipated. The fault was the trigger and the facilities' own protection turned it into a loss: the line faulted six times in 82 seconds, and about 1,260 MW dropped off at the third voltage depression because their scheme, which typically counts three disturbances in about a minute, moved load to backup and held it off until manual reconnection (E2) ([874, NERC, 2025](29_references.md#source-874)). The review does not state the share that was AI training, so it is evidence about data-centre protection schemes and not about training workloads. NERC's Level 3 alert (4 May 2026) asks transmission owners to use facility ride-through, to install dynamic fault recorders and to obtain each facility's expected ramp rate; it concerns the United States and is an alert, not a standard ([1021, North American Electric Reliability Corporation, 2026](29_references.md#source-1021)).

In Europe, ENTSO-E's position paper of 11 December 2025 describes data-centre demand with sudden spikes, drops and oscillatory patterns linked to AI training cycles and a tendency to disconnect in minor disturbances that may potentially remove several gigawatts (a projection, *expected* on ENTSO-E's basis); it recommends national connection requirements for data centres above 1 kV. It is a position paper, not law, and its requirement values were not read; no comparable European incident review was found (E5, this chapter's search) (E2 for the paper) ([1027, ENTSO-E, 2025](29_references.md#source-1027)).

### Water is accounted by scope

Li and co-authors separate on-site cooling water (scope 1), off-site water for electricity (scope 2) and supply-chain water (scope 3), and estimate GPT-3 training in Microsoft's United States data centres at 5.4 million litres, 700,000 on site, an estimate excluding scope 3 (the total, the scope split and the per-kWh factors are from the paper's body and were not re-opened; the 700,000 litres on site is confirmed on its abstract). On-site evaporation is about 1 to 9 litres per kWh of server energy and off-site consumption about 3.1 litres per kWh of electricity (United States average), so the parts can be of similar size, and dry coolers use no on-site water but usually more cooling energy and so more scope-2 water (E2) ([1285, Li et al., 2025](29_references.md#source-1285)). These denominators differ from the WUE operators report, which Chapter 19 defines. The 2025 Uptime Institute survey is reported to find that only 47 per cent of operators collect water-consumption data (E5, self-reported; unverified, the page was not retrievable at re-check) ([1286, Uptime Institute, 2025](29_references.md#source-1286)). Chapters 16 and 19 own the cooling designs and Chapter 22 the reporting duties.

### Conclusions: the facility as one system

The operating implication, the book's reading, is that the facility's protection settings and the connection agreement are set together and tested; Chapter 18 treats the supply side. This is the chapter's one datum for T3: protection settings and the connection are fixed with the building, before the chip, which is consistent with T3 and does not test it.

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

**Purpose.** Keep the token ledger honest while an estate runs, and retire a rack without leaving data, evidence gaps or an unlawful export behind.

**Roles.** Platform operations lead (owns the metrics definition); head of security (patching, management planes, isolation); asset manager (inventory); third-party risk manager (registers and exit plans); legal counsel (export classification, contract clauses); procurement (vendor statements); employee representatives, consulted where logging touches staff; the facility or colocation operator (physical access and power).

**Steps.** Numeric defaults are starting points to adapt to the contract, risk appetite and any works agreement; none comes from a source.

1. Fix the definitions. Keep the metrics definition in version control, with one goodput definition, a boundary for every energy term and the stated model, precision, context length and latency target; review it quarterly and at every driver, DCGM or OpenTelemetry version change.
2. Collect gateway token counters, DCGM power and energy (default scrape 15 seconds) and facility energy from a named meter (default 15-minute resolution), and compute joules per token per window with its boundary.
3. Log every interruption with class, cause, job size and lost work; report interruptions per day and mean time to failure by job size weekly.
4. Screen for silent corruption at acceptance and on a schedule (default every 90 days). Re-run the workload that triggered a suspicion on a second device, compare within a stated tolerance or in a deterministic mode, since non-deterministic reductions make bitwise mismatches routine, and quarantine on a mismatch outside the tolerance (the book's adaptation of the ByteDance replay).
5. Patch with evidence: take bulletins in machine-readable form, match them to the inventory and record the fix date and the check. Defaults: Critical on hosts running third-party images within 7 days, High within 30, firmware within 90.
6. Segment management planes: keep the BMC and firmware update path off tenant networks, harden credentials, accept signed firmware only.
7. Choose the isolation rung per tenant trust and record it, with the reason, in a tenant register.
8. Decide on confidential computing by the rule in Proposition 5 and record decision, verifier and exit path in an AI Decision Record, and re-test at every driver and firmware release.
9. Start a retirement review at the planned refresh, the end of vendor support or repeated failure; check the contract for return, deletion and exit terms.
10. List every component with persistent state (accelerator baseboard, BMC, network card and data-processing unit, drives, host firmware, TPM), ask the vendor for a statement of volatility for each and record "not provided" as a finding.
11. Choose the sanitisation method per component under NIST SP 800-88 Revision 2, verify it and keep the evidence.
12. Run the export and resale check with legal counsel: classification, destination, re-export and the current text of Annex I.
13. Update the registers (asset inventory, register of information, tenant register, ledger target) and confirm the treatment channel and producer financing.
14. Close the record and file the evidence.

**Definition of done.** Each retired asset has a signed record with a method and verification per component, a vendor volatility statement or a documented gap, an export decision and updated registers; the ledger target no longer counts its capacity; and the metrics definition matches what the dashboards report.

### Worked example: retirement record and shared GPU service

*Illustrative. The scenario extends the profiles of Nordvik Region and Hansa Mutual and states nothing about a real organisation.*

**Hansa Mutual retires part of a fixed-size inference estate.** Suppose Hansa retires one tranche of the estate it runs in German colocation space in 2027 (the profile does not state it; Chapter 25 sizes the 2027 estate separately). Its DORA position (above) brings the inventory, change-management and third-party provisions into play. The record is in the chapter's own illustrative format and instructs no step.

```yaml
retirement_record:
  record: RDR-HM-2301          # RDR: this chapter's own illustrative retirement-record type, not a profile type
  ledger_target: TKL-HM-2501   # the estate's target (Chapter 25); the tranche's capacity is removed from it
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
    annex_i_text_checked: "Delegated Regulation 2026/2288 or the text then in force"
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

The baseboard row stays open because the vendor statement has not been given. The block is a reduced form of a full record.

**Nordvik Region operates a shared-platform GPU service.** Nordvik has no data centre of its own: its regional shared-services platform is hosted elsewhere, and the candidate site stays a dormant option (Chapter 25). Suppose the platform offers a GPU service to the region's units: a citizen-facing assistant (W2 and W3, Mode 1 Conversational assistants, whose one ledger target is TKL-NR-2501 in Chapter 25), case-handling assistants and retrieval over records (W4) and occasional small fine-tuning (W1). The Cybersäkerhetslag (2025:1506), which the profile treats as applying to Nordvik as a region, brings the measures of 2 kap. 3 § and the reporting duties of 2 kap. 5 to 8 §§ (24 hours for the early notice, 72 hours or, for trust services, 24 hours for the notification, and one month for the final report) ([1200, Sveriges riksdag, 2025](29_references.md#source-1200)); whether an internal shared platform is a "cloud computing service" the text does not settle. Three decisions follow from tenant trust: the citizen-facing assistant and restricted-records units sit on separate partitions or dedicated nodes; fine-tuning shares under MPS with logging; and a confidential-computing pilot is considered only for the restricted-records tenant, once the threat model confirms that the adversary is not physical.

### Nordvik Region and Hansa Mutual

Nordvik Region (about 6,000 employees, about 450,000 residents, Sweden) is exposed through the platform it shares and the vendors behind it: isolation between units, patch policy, vendor attestation and the Cybersäkerhetslag. Hansa Mutual (about 9,500 employees, seven countries, Hamburg) is exposed through the DORA inventory, register and exit duties, the sanitisation and export check when hardware leaves a site, and attestation as a third-party dependency. Both are illustrative, and the retirement scenario extends the profile of Hansa Mutual.

## Summary

This chapter concerned **L1 Silicon**, **L2 Memory**, **L4 Facility** and **L5 Energy**, the **token ledger** in operation, the evidence grades **E1** to **E5** and the **binding constraint**. The evidence is mostly training at 1,000 to 16,000 GPUs and covers no inference fleet and no estate of 100 to 1,000 GPUs. Interruption is the normal state, so the ledger counts goodput under a named definition (the sources use at least four), and standard screening can miss silent data corruption: microbenchmarks missed over 60 per cent of 23 defective GPUs found by other means. For T2, each ledger term needs a stated boundary because no source gives joules per token for a fleet at the system wall or a facility meter.

Four of the five layers of the attack surface have documented flaws and a control tied to NIS 2 Article 21(2), the Cyber Resilience Act and, for Hansa Mutual, DORA; the supply chain has no observed incident. The counter-position on confidential computing is supported for a software or logical-access adversary on a supported platform and not for a physical adversary; the four conditions are the adversary, the platform, a measured overhead and a recorded verifier with an exit path. Isolation is a ladder whose rung follows tenant trust. The sanitising of accelerator boards, network cards and data-processing units is not publicly documented, and resale outside the Union is an export. In the one reviewed power incident, 1,500 MW of data-centre load was lost through the data centres' own protection settings.

For T3 the chapter adds one datum and no test: facility protection settings are fixed with the building, and the accounting lives cited from Chapter 21 are not service lives, so T3 stays open, as in Chapter 17. For T5 the chapter documents dependence on vendor patch cadence at the container toolkit (two Critical flaws in ten months, two data points and not a rate) and on a vendor-run attestation service; T5 is open at attestation until local verification without vendor services is confirmed, and open for AMD, whose advisories and confidential-computing position were not examined. Chapter 24 takes the decision method that uses these controls as inputs.

## Sources

1. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models* (arXiv:2407.21783, v3, 23 November 2024). arXiv. ([15, Llama Team, 2024](29_references.md#source-15))
2. **Kokolis, A., Kuchnik, M., Hoffman, J., Kumar, A., Malani, P., Ma, F., DeVito, Z., Sengupta, S., Saladi, K. and Wu, C.-J. (2025).** *Revisiting Reliability in Large-Scale Machine Learning Research Clusters.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.21680. ([699, Kokolis et al., 2025](29_references.md#source-699))
3. **Hu, Q., Ye, Z., Wang, Z., Wang, G., Zhang, M., Chen, Q., Sun, P., Lin, D., Wang, X., Luo, Y., Wen, Y. and Zhang, T. (2024).** *Characterization of Large Language Model Development in the Datacenter* (arXiv:2403.07648, v2, 3 April 2024). arXiv. ([1171, Hu et al., 2024](29_references.md#source-1171))
4. **Jiang, Z., Lin, H., Zhong, Y. et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs* (arXiv:2402.15627, v1, 23 February 2024). arXiv. ([600, Jiang et al., 2024](29_references.md#source-600))
5. **Meta AI, metaseq team (2022).** *Chronicles of OPT development: OPT-175B training completed (final update).* GitHub, facebookresearch/metaseq. ([1211, Meta AI & metaseq team, 2022](29_references.md#source-1211))
6. **Cui, S., Patke, A., Nguyen, H., Ranjan, A., Chen, Z., Cao, P., Bauer, G., Bode, B., Di Martino, C., Jha, S., Narayanaswami, C., Sow, D. et al. (2025).** *Story of Two GPUs: Characterizing the Resilience of Hopper H100 and Ampere A100 GPUs.* SC '25: The International Conference for High Performance Computing, Networking, Storage and Analysis, St Louis, 16-21 November 2025; arXiv:2503.11901 (v4). ([1210, Cui et al., 2025](29_references.md#source-1210))
7. **Wongpanich, A., Oguntebi, T., Baiocchi Paredes, J., Wang, Y. E., Phothilimthana, P. M., Mitra, R., Zhou, Z., Kumar, N. and Janapa Reddi, V. (2025).** *Machine Learning Fleet Efficiency: Analyzing and Optimizing Large-Scale Google TPU Systems with ML Productivity Goodput* (arXiv:2502.06982, v2, 20 April 2025). arXiv. ([1219, Wongpanich et al., 2025](29_references.md#source-1219))
8. **Chowdhery, A., Narang, S., Devlin, J. et al. (2022).** *PaLM: Scaling Language Modeling with Pathways* (arXiv:2204.02311, v5, 5 October 2022). arXiv. ([17, Chowdhery et al., 2022](29_references.md#source-17))
9. **Jeon, M., Venkataraman, S., Phanishayee, A., Qian, J., Xiao, W. and Yang, F. (2019).** *Analysis of Large-Scale Multi-Tenant GPU Clusters for DNN Training Workloads.* Proceedings of the 2019 USENIX Annual Technical Conference, Renton, 10-12 July 2019. USENIX Association. ([1220, Jeon et al., 2019](29_references.md#source-1220))
10. **George, N., Dixit, H. D., Goksu, E. et al. (2025).** *Silent Data Corruption in AI* (version 1.1, 16 December 2025). Open Compute Project. ([1214, George et al., 2025](29_references.md#source-1214))
11. **Hochschild, P. H., Turner, P., Mogul, J. C., Govindaraju, R., Ranganathan, P., Culler, D. E. and Vahdat, A. (2021).** *Cores that don't count.* Proceedings of the Workshop on Hot Topics in Operating Systems (HotOS '21), 31 May to 2 June 2021. ACM. ([697, Hochschild et al., 2021](29_references.md#source-697))
12. **Dixit, H. D., Pendharkar, S., Beadon, M., Mason, C., Chakravarthy, T., Muthiah, B. and Sankar, S. (2021).** *Silent Data Corruptions at Scale* (arXiv:2102.11245). Facebook, Inc. ([696, Dixit et al., 2021](29_references.md#source-696))
13. **Zheng, W. et al. (2026).** *SDCs in the Wild: Characterizing and Diagnosing SDC-defective GPUs in Production LLM Training (Operational Systems).* Proceedings of the 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI '26), Seattle, 13-15 July 2026. USENIX Association. ([1212, Zheng et al., 2026](29_references.md#source-1212))
14. **Lei, K. et al. (2026).** *Safeguarding LLM Training at Scale: Online SDC Detection and Insights from 35 Million GPU Hours.* Proceedings of the 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI '26), Seattle, 13-15 July 2026. USENIX Association. ([1213, Lei et al., 2026](29_references.md#source-1213))
15. **OpenTelemetry (2026).** *Semantic conventions for generative AI inference token metrics* (status: Development). OpenTelemetry GenAI semantic conventions repository. ([1218, OpenTelemetry, 2026](29_references.md#source-1218))
16. **OpenTelemetry (2026).** *Semantic conventions for generative AI metrics* (status: Development). OpenTelemetry GenAI semantic conventions repository. ([1217, OpenTelemetry, 2026](29_references.md#source-1217))
17. **NVIDIA (2026).** *NVIDIA DCGM API reference: Field IDs.* NVIDIA Corporation. ([1215, NVIDIA, 2026](29_references.md#source-1215))
18. **European Commission (2024).** *Commission Delegated Regulation (EU) 2024/1364 of 14 March 2024 on the first phase of the establishment of a common Union rating scheme for data centres.* Official Journal of the European Union, 17.5.2024. ([885, European Commission, 2024](29_references.md#source-885))
19. **ISO/IEC (2016).** *ISO/IEC 30134-2:2016, Information technology: Data centres: Key performance indicators: Part 2: Power usage effectiveness (PUE)* (preview pages). International Organization for Standardization and International Electrotechnical Commission. ([1222, ISO/IEC, 2016](29_references.md#source-1222))
20. **NVIDIA (2026).** *DCGM Exporter (dcgm-exporter).* GitHub, NVIDIA/dcgm-exporter. ([1216, NVIDIA, 2026](29_references.md#source-1216))
21. **Tschand, A., Rajan, A. T. R., Idgunji, S. et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from µWatts to MWatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA); arXiv:2410.12032. ([28, Tschand et al., 2025](29_references.md#source-28))
22. **NVIDIA Corporation (2024).** *Security Bulletin: NVIDIA Container Toolkit, September 2024 (CVE-2024-0132, CVE-2024-0133).* NVIDIA PSIRT, product-security repository. ([1223, NVIDIA Corporation, 2024](29_references.md#source-1223))
23. **NVIDIA Corporation (2025).** *Security Bulletin: NVIDIA Container Toolkit, July 2025 (CVE-2025-23266, CVE-2025-23267).* NVIDIA PSIRT, product-security repository. ([1225, NVIDIA Corporation, 2025](29_references.md#source-1225))
24. **Wiz Research (2025).** *NVIDIAScape: critical NVIDIA AI vulnerability (CVE-2025-23266) in the NVIDIA Container Toolkit.* Wiz. ([1226, Wiz Research, 2025](29_references.md#source-1226))
25. **Intel Corporation (2026).** *INTEL-SA-01489: Gaudi Container Runtime Software Advisory.* Intel Product Security Center. ([1231, Intel Corporation, 2026](29_references.md#source-1231))
26. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, January 2026.* NVIDIA PSIRT, product-security repository. ([1224, NVIDIA Corporation, 2026](29_references.md#source-1224))
27. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, May 2026.* NVIDIA PSIRT, product-security repository. ([1229, NVIDIA Corporation, 2026](29_references.md#source-1229))
28. **NVIDIA Corporation (2026).** *Security Bulletin: GPU Display Driver, September 2026.* NVIDIA PSIRT, product-security repository. ([1228, NVIDIA Corporation, 2026](29_references.md#source-1228))
29. **NVIDIA Corporation (2026).** *NVIDIA product-security repository (security bulletins by year, 2026 folder).* NVIDIA PSIRT, GitHub. ([1230, NVIDIA Corporation, 2026](29_references.md#source-1230))
30. **Supermicro (2025).** *Vulnerability Disclosure: Supermicro BMC Firmware, September 2025 (CVE-2025-7937, CVE-2025-6198).* Supermicro Product Security. ([1237, Supermicro, 2025](29_references.md#source-1237))
31. **The Hacker News (2025).** *Two new Supermicro BMC bugs allow malicious firmware to evade root of trust security.* The Hacker News, 23 September 2025. ([1238, The Hacker News, 2025](29_references.md#source-1238))
32. **CISA and NSA (2023).** *CISA and NSA Release Joint Guidance on Hardening Baseboard Management Controllers (BMCs).* Cybersecurity and Infrastructure Security Agency, 14 June 2023. ([1240, CISA and NSA, 2023](29_references.md#source-1240))
33. **National Institute of Standards and Technology (2018).** *Platform Firmware Resiliency Guidelines.* NIST Special Publication 800-193. ([1239, NIST, 2018](29_references.md#source-1239))
34. **DMTF (2025).** *Security Protocol and Data Model (SPDM) Specification, version 1.4.0, DSP0274.* Distributed Management Task Force, 15 May 2025. ([1241, DMTF, 2025](29_references.md#source-1241))
35. **Trusted Computing Group (2026).** *DICE Architectures work group (Device Identifier Composition Engine).* Trusted Computing Group. ([1242, Trusted Computing Group, 2026](29_references.md#source-1242))
36. **University of Toronto, SITH Lab (2025).** *GPUHammer: Rowhammer attacks on GPU memories are practical* (USENIX Security 2025). Project page. ([1234, University of Toronto & SITH Lab, 2025](29_references.md#source-1234))
37. **Trail of Bits (2024).** *LeftoverLocals: Listening to LLM responses through leaked GPU local memory.* Trail of Bits blog, 16 January 2024. ([1232, Trail of Bits, 2024](29_references.md#source-1232))
38. **Wang, Y., Paccagnella, R., Gang, Z., Vasquez, W. R., Kohlbrenner, D., Shacham, H. and Fletcher, C. W. (2024).** *GPU.zip: On the Side-Channel Implications of Hardware-Based Graphical Data Compression.* Project page of the authors. ([1233, Wang et al., 2024](29_references.md#source-1233))
39. **Boyens, J., Smith, A., Bartol, N., Winkler, K., Holbrook, A. and Fallon, M. (2022).** *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations.* NIST Special Publication 800-161 Rev. 1 (the NIST page states this version was withdrawn on 1 November 2024 and superseded by an updated Rev. 1; cite the update). ([1245, Boyens et al., 2022](29_references.md#source-1245))
40. **MITRE (2025).** *MITRE ATLAS (Adversarial Threat Landscape for AI Systems), data distribution ATLAS.yaml, version 5.6.0 (marked deprecated in its header).* MITRE ATLAS, atlas-data repository. ([1227, MITRE, 2025](29_references.md#source-1227))
41. **European Commission (2024).** *Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024 laying down rules for the application of Directive (EU) 2022/2555 as regards technical and methodological requirements of cybersecurity risk-management measures and further specification of the cases in which an incident is considered to be significant with regard to DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers, managed security service providers, providers of online market places, of online search engines and of social networking services platforms, and trust service providers.* Official Journal of the European Union, L, 18.10.2024. ([1202, European Commission, 2024](29_references.md#source-1202))
42. **The Hacker News (2026).** *GPUThor: Rowhammer defeats ECC on NVIDIA workstation GPUs.* The Hacker News, August 2026. ([1235, The Hacker News, 2026](29_references.md#source-1235))
43. **The Register (2025).** *Nvidia developing new service to track GPU health, location.* The Register, 10 December 2025. ([1244, The Register, 2025](29_references.md#source-1244))
44. **MIT Technology Review (2026).** *Nvidia privately confirmed it could track chips to fight smuggling, even as industry publicly questioned feasibility.* MIT Technology Review, 12 November 2026. ([1266, MIT Technology Review, 2026](29_references.md#source-1266))
45. **European Parliament and Council of the European Union (2022).** *Directive (EU) 2022/2555 of 14 December 2022 on measures for a high common level of cybersecurity across the Union (NIS 2 Directive).* Official Journal of the European Union, L 333. ([1141, European Union, 2022](29_references.md#source-1141))
46. **European Commission (2026).** *Toolbox to improve ICT supply chain security* (EU ICT Supply Chain Security Toolbox, published 13 February 2026). European Commission. ([1243, European Commission, 2026](29_references.md#source-1243))
47. **European Parliament and Council of the European Union (2024).** *Regulation (EU) 2024/2847 of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act).* Official Journal of the European Union, L, 20.11.2024. ([1203, European Union, 2024](29_references.md#source-1203))
48. **European Commission (2025).** *Commission Implementing Regulation (EU) 2025/2392 of 28 November 2025 on the technical description of the categories of important and critical products with digital elements pursuant to Regulation (EU) 2024/2847.* Official Journal of the European Union, L, 1.12.2025. ([1204, European Commission, 2025](29_references.md#source-1204))
49. **European Parliament and Council (2022).** *Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA), consolidated version 02022R2554-20221227.* Publications Office of the European Union. ([1287, European Union, 2022](29_references.md#source-1287))
50. **European Supervisory Authorities (EBA, EIOPA, ESMA) (2025).** *List of designated critical ICT third-party service providers (CTPPs) under DORA, 18 November 2025.* ESMA. ([1288, ESAs, 2025](29_references.md#source-1288))
51. **NVIDIA (2025).** *NVIDIA Secure AI with Blackwell and Hopper GPUs, White Paper WP-12554-001_v1.3 (August 2025).* NVIDIA Corporation. ([1247, NVIDIA, 2025](29_references.md#source-1247))
52. **NVIDIA (n.d.).** *Confidential Computing release notes, R590 TRD1 (CUDA Toolkit 13.1, Data Center GPU Driver 590.48.01).* NVIDIA Corporation. ([1248, NVIDIA (n.d.), n.d.](29_references.md#source-1248))
53. **Microsoft (2024).** *General availability: Azure confidential VMs with NVIDIA H100 Tensor Core GPUs (Azure Confidential Computing blog, 24 September 2024).* Microsoft Tech Community. ([1254, Microsoft, 2024](29_references.md#source-1254))
54. **Google Cloud (n.d.).** *Create a Confidential VM instance with GPU.* Google LLC. ([1255, Google Cloud, n.d.](29_references.md#source-1255))
55. **Intel (2026).** *Safeguarding Foundational Technologies: How Intel and Google Collaborate to Strengthen Intel TDX.* Intel Corporation. ([1259, Intel, 2026](29_references.md#source-1259))
56. **Zhu, J., Yin, H., Deng, P., Almeida, A. and Zhou, S. (2024).** *Confidential Computing on NVIDIA Hopper GPUs: A Performance Benchmark Study.* arXiv:2409.03992 (v4, 5 November 2024). ([1250, Zhu et al., 2024](29_references.md#source-1250))
57. **European Commission, AI Office (2025).** *General-Purpose AI Code of Practice, Safety and Security Chapter (final version, 10 July 2025).* European Commission. ([1180, European Commission, 2025](29_references.md#source-1180))
58. **European Union (2024, consolidated 2026-07-27).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026 (CELEX 02024R1689-20260727).* Publications Office of the European Union. ([725, European Union, 2026](29_references.md#source-725))
59. **Martínez Ibarra, A., Stephen, J. J., González Vidal, A., Jayaram, K. R. and Skarmeta Gómez, A. F. (2025).** *Performance of Confidential Computing GPUs.* arXiv:2505.16501; accepted at IEEE ICDCS 2025. ([1251, Martínez Ibarra et al., 2025](29_references.md#source-1251))
60. **Wang, W., Waqas, A. H. and Smith, B. (2026).** *Benchmarking Confidential GPU Inference on NVIDIA H100 under Intel TDX.* arXiv:2607.19353 (v1, submitted 20 May 2026). ([1252, Wang et al., 2026](29_references.md#source-1252))
61. **Seto, A., Duran, O. K., Amer, S., Chuang, J., Genkin, D., van Schaik, S. and Garman, C. (2025).** *WireTap.* Project page for the paper at ACM CCS 2025. ([1258, Seto et al., 2025](29_references.md#source-1258))
62. **De Meulemeester, J., Oswald, D., Verbauwhede, I. and Van Bulck, J. (2026).** *Battering RAM.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([1257, De Meulemeester et al., 2026](29_references.md#source-1257))
63. **Chuang, J., Seto, A., Berrios, N., van Schaik, S., Garman, C. and Genkin, D. (2026).** *TEE.fail.* Project page for the paper at the 47th IEEE Symposium on Security and Privacy (S&P 2026). ([1256, Chuang et al., 2026](29_references.md#source-1256))
64. **Confidential Computing Consortium (2022).** *A Technical Analysis of Confidential Computing, v1.3 (November 2022).* The Linux Foundation. ([1265, Confidential Computing Consortium, 2022](29_references.md#source-1265))
65. **NVIDIA (n.d.).** *NVIDIA Remote Attestation Service (NRAS): introduction.* NVIDIA Corporation. ([1249, NVIDIA (n.d.), n.d.](29_references.md#source-1249))
66. **Birkholz, H., Thaler, D., Richardson, M., Smith, N. and Pan, W. (2023).** *Remote ATtestation procedureS (RATS) Architecture.* RFC 9334, Internet Engineering Task Force. ([1268, Birkholz et al., 2023](29_references.md#source-1268))
67. **Gu, Z., Valdez, E., Ahmed, S., Stephen, J. J., Le, M., Jamjoom, H., Zhao, S. and Lin, Z. (2026).** *Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing.* arXiv:2507.02770 (v2, 17 April 2026; MLSys 2026). ([1253, Gu et al., 2026](29_references.md#source-1253))
68. **Nevo, S., Lahav, D., Karpur, A., Bar-On, Y., Bradley, H. A. and Alstott, J. (2024).** *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models.* RAND Corporation, report RR-A2849-1. ([1246, Nevo et al., 2024](29_references.md#source-1246))
69. **Fetzer, C., Georg, C.-P., Ho, J., Kruger, B., Wetzel, J. and Demski, J. (2026).** *Trusted execution environments for central banks.* BIS Papers No 173, Bank for International Settlements, September 2026. ([1267, Fetzer et al., 2026](29_references.md#source-1267))
70. **European Commission (2026).** *Cloud Sovereignty Framework: Implementation guidance.* Publications of the European Commission (framework first presented 20 October 2025). ([680, European Commission, 2026](29_references.md#source-680))
71. **Bômont, C. (2025).** *Technical or political? When a cloud certification scheme divides Europe.* EUISS Brief, European Union Institute for Security Studies, 3 November 2025. ([1269, Bômont, 2025](29_references.md#source-1269))
72. **European Parliament and Council (2016).** *Regulation (EU) 2016/679 (General Data Protection Regulation), Article 32.* Official Journal of the European Union. ([760, European Union, 2016](29_references.md#source-760))
73. **NVIDIA (n.d.).** *NVIDIA Multi-Instance GPU User Guide: Introduction.* NVIDIA Corporation. ([1260, NVIDIA (n.d.), n.d.](29_references.md#source-1260))
74. **Gu, C., Levine, R., Zhang, Z., Sorensen, T. and Guo, Y. (2026).** *Behind Bars: A Side-Channel Attack on NVIDIA MIG Cache Partitioning Using Memory Barriers.* USENIX Security Symposium 2026. ([1264, Gu et al., 2026](29_references.md#source-1264))
75. **AMD (n.d.).** *GPU partitioning (AMD SMI documentation).* Advanced Micro Devices, Inc. ([1262, AMD (n.d.), n.d.](29_references.md#source-1262))
76. **NVIDIA (n.d.).** *Multi-Process Service: when to use MPS.* NVIDIA Corporation. ([1261, NVIDIA (n.d.), n.d.](29_references.md#source-1261))
77. **CERT Coordination Center (2024).** *VU#446598: GPU kernel implementations susceptible to memory leak (LeftoverLocals).* Carnegie Mellon University. ([1263, CERT Coordination Center, 2024](29_references.md#source-1263))
78. **Naghibijouybari, H., Neupane, A., Qian, Z. and Abu-Ghazaleh, N. (2018).** *Rendered Insecure: GPU Side Channel Attacks are Practical.* ACM Conference on Computer and Communications Security (CCS 2018). ([1236, Naghibijouybari et al., 2018](29_references.md#source-1236))
79. **Chandramouli, R. and Hibbard, E. A. (2025).** *Guidelines for Media Sanitization (NIST Special Publication 800-88 Revision 2).* National Institute of Standards and Technology. ([1270, Chandramouli & R. and Hibbard, 2025](29_references.md#source-1270))
80. **Amazon Web Services (2023).** *How AWS data centers reuse retired hardware.* About Amazon, 6 June 2023. ([1221, AWS, 2023](29_references.md#source-1221))
81. **NVIDIA (2023).** *Confidential Compute on NVIDIA Hopper H100 (white paper WP-11459-001, version 1.0).* NVIDIA Corporation. ([1271, NVIDIA, 2023](29_references.md#source-1271))
82. **NVIDIA (n.d.).** *NVIDIA DGX H100/H200 User Guide: Security (Secure Data Deletion).* NVIDIA Corporation. ([1272, NVIDIA (n.d.), n.d.](29_references.md#source-1272))
83. **Dell Technologies (2026).** *iDRAC9: How to Use RACADM systemerase to Erase Server Data and Components (knowledge base article 000460243).* Dell Technologies. ([1273, Dell Technologies, 2026](29_references.md#source-1273))
84. **Hewlett Packard Enterprise (n.d.).** *Secure System Erase (iLO Redfish services supplement document).* HPE Server Management Portal. ([1274, Hewlett Packard Enterprise (n.d.), n.d.](29_references.md#source-1274))
85. **Hands, J., Bangert, F., Steck, L., van der Hoeven, A., Warbiany, B. and Cottrell, G. (2022).** *Data Sanitization for the Circular Economy (white paper, revision 1.0, version 1.0).* Open Compute Project Foundation. ([1275, Hands et al., 2022](29_references.md#source-1275))
86. **European Parliament and Council (2021).** *Regulation (EU) 2021/821 setting up a Union regime for the control of exports, brokering, technical assistance, transit and transfer of dual-use items (recast), consolidated version of 21 September 2026.* Publications Office of the European Union. ([1279, European Union, 2021](29_references.md#source-1279))
87. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([8, Nordqvist, 2026](29_references.md#source-8))
88. **European Commission (2019).** *Commission Regulation (EU) 2019/424 laying down ecodesign requirements for servers and data storage products, consolidated version of 2021-05-01.* Official Journal of the European Union. ([1196, European Commission, 2019](29_references.md#source-1196))
89. **European Parliament and Council (2012).** *Directive 2012/19/EU on waste electrical and electronic equipment (WEEE), consolidated version of 2024-04-08.* Official Journal of the European Union. ([1198, European Union, 2012](29_references.md#source-1198))
90. **International Telecommunication Union and United Nations Institute for Training and Research (2024).** *The Global E-waste Monitor 2024.* ITU and UNITAR. ([1280, International Telecommunication Union and United Nations Institute for Training and Research, 2024](29_references.md#source-1280))
91. **European Environment Agency (2026).** *Waste electrical and electronic equipment (WEEE) collection rate indicator (European zero pollution dashboards).* EEA. ([1281, European Environment Agency, 2026](29_references.md#source-1281))
92. **Microsoft (2025).** *Four pillars of a successful circular datacenter hardware program (Circularity white paper, April 2025).* Microsoft. ([1282, Microsoft, 2025](29_references.md#source-1282))
93. **Google (2026).** *Our operations (sustainability progress: data centre circularity and waste).* Google. ([1283, Google, 2026](29_references.md#source-1283))
94. **Shankar, M., Ostrouchov, G., Maxwell, D., Rogers, J., Ashraf, R. and Engelmann, C. (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (data and code for the SC20 paper).* Oak Ridge National Laboratory, OSTI. ([1277, Shankar et al., 2020](29_references.md#source-1277))
95. **Oak Ridge National Laboratory (2020).** *GPU Lifetimes on Titan Supercomputer: Survival Analysis and Reliability (research highlight).* Oak Ridge National Laboratory. ([1278, Oak Ridge National Laboratory, 2020](29_references.md#source-1278))
96. **Schneider, I., Xu, H., Benecke, S., Patterson, D., Huang, K., Ranganathan, P. and Elsworth, C. (2025).** *Life-Cycle Emissions of AI Hardware: A Cradle-To-Grave Approach and Generational Trends.* arXiv:2502.01671. ([1284, Schneider et al., 2025](29_references.md#source-1284))
97. **North American Electric Reliability Corporation (2025).** *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions* (published 8 January 2025). NERC. ([874, NERC, 2025](29_references.md#source-874))
98. **North American Electric Reliability Corporation (2026).** *Level 3 Alert, Essential Action to Industry: Computational Load Modeling, Studies, Instrumentation, Commissioning, Operations, Protection, and Control* (initial distribution 4 May 2026). NERC. ([1021, North American Electric Reliability Corporation, 2026](29_references.md#source-1021))
99. **ENTSO-E (2025).** *ENTSO-E position on the need for national connection requirements to ensure EU power system stability* (approved 11 December 2025, System Development Committee). ENTSO-E. ([1027, ENTSO-E, 2025](29_references.md#source-1027))
100. **Li, P., Yang, J., Islam, M. A. and Ren, S. (2025).** *Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models.* arXiv:2304.03271 (v5, 26 March 2025; accepted by Communications of the ACM). ([1285, Li et al., 2025](29_references.md#source-1285))
101. **Uptime Institute (2025).** *Uptime Institute Global Data Center Survey 2025 (Keynote Report 180).* Uptime Institute. ([1286, Uptime Institute, 2025](29_references.md#source-1286))
102. **Sveriges riksdag (2025).** *Cybersäkerhetslag (2025:1506).* Svensk författningssamling, issued 11 December 2025. ([1200, Sveriges riksdag, 2025](29_references.md#source-1200))
103. **European Commission (2026).** *Commission Delegated Regulation (EU) 2026/2288 of 14 September 2026 amending Regulation (EU) 2021/821 of the European Parliament and of the Council as regards the list of dual-use items subject to controls on export.* Official Journal of the European Union, L series, 19 November 2026. ([1127, European Commission, 2026](29_references.md#source-1127))
