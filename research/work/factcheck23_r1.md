# Fact-check, Chapter 23, round 1 (2026-12-04)

Scope: `docs/23_operating_securing_and_retiring.md` against `research/claims_23.md`, `research/claims_22.md`, the bibliographies and the sources.

Verdict key. MATCH = sentence, ledger row and re-opened source agree. MATCH (ledger) = sentence agrees with the ledger row, source not re-opened this round (listed in section C). MISMATCH, NOT IN LEDGER, UNVERIFIABLE as defined in the task. "Re-opened" means opened in this session by curl, pdftotext, `fetch_eu_law` or WebFetch.

## A. Table of sentences

### Interruption (Proposition 1)

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Prop 1, para 1 | 54-day snapshot, 466 interruptions, 47 planned, 419 unexpected, up to 16,000 H100 | 23A-01, 02 | MATCH (arXiv 2407.21783 text re-read) | none |
| same | 7.8 a day, one every 3.1 hours | 23A-06 | MATCH (419/54 = 7.76; 1,296 h/419 = 3.09 h) | none |
| same | about 78 per cent confirmed or suspected hardware; manual intervention three times | 23A-04 | MATCH (paper: "confirmed hardware issues ... or suspected hardware-related issues") | none |
| same | Table 5: 148 GPUs, 72 HBM3, 54 software bugs, 35 network | 23A-05 | MATCH (table re-read; counts sum to 419) | none |
| same | six GPU-related categories sum to 268, 64.0 per cent | 23A-05 | MATCH (148+72+19+17+6+6 = 268; 268/419 = 63.96 %) | none |
| same | 148 of 419 is 35.3 per cent, printed as 30.1 | 23A-05 | MATCH (148/419 = 35.32; printed 30.1 %; the paper's text says GPU issues are 58.7 %, the sum of printed percentages) | none |
| same | E4, one run, one window | 23A-01 | MATCH | none |
| Prop 1, para 2 | MTTF 7.9 h (1,024 GPUs) vs 47.7 days (8 GPUs), about two orders lower | 23A-11 | MATCH (47.7 d = 1,145 h; ratio 145) | none |
| same | 11 months, about 4 million jobs, over 150 million A100 GPU hours | 23A-10 | MATCH | none |
| same | projections 1.8 h (16,384) and 0.23 h (131,072); validated only to 512 servers on one cluster | 23A-12 | MATCH, imprecise. The paper says projections "closely match empirical MTTFs for 4 to 512 servers for RSC-1" and that RSC-2 is "similar" | "from a model validated against 4 to 512 servers on one cluster (RSC-1; the second cluster is described as similar)" |
| same | failure rate 2.5 to 17.5 per 1,000 node-days | 23A-13 | MATCH | none |
| Table, Acme | 4,704 A100, six months; over 82 % of GPU time, 11 % of count | 23A-19 | MATCH (Table 3 text re-read) | none |
| Table, MegaScale | over 10,000 GPUs; more than 100 restarts; over 90 % recovered automatically | 23A-22 | MATCH (paper text re-read) | none |
| Table, OPT | 1,024 A100; about 90 restarts; about two machines down a day | 23A-24 | MATCH (ledger) | none |
| Table, Delta | 1,056 GPUs, 2.5 years; 99.4 / 99.3 %; 9 to 10 min/day; about 5 % overprovisioning | 23A-16, 17 | MATCH (paper re-read) | none |
| Table, Delta | "H100 memory errors 3.2 times more frequent per GPU but only 24% per GB" | 23A-16 | MISMATCH. Paper: per-GPU MTBE is 3.2 times lower; per-GB MTBE of HBM3 is 24 % lower (88,768 h vs 283,271 h per GPU). "24%" as written reads as 24 % more frequent; it is an MTBE 24 % lower (about 1.3 times as frequent) | "H100 memory errors 3.2 times more frequent per GPU (mean time between errors 3.2 times lower), but per GB the mean time between errors is only 24% lower" |
| Para after table | failure scales with job size; one GPU failure can restart a synchronous job; one straggler can slow thousands | 23A-07 | MATCH | none |

### Goodput table

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Rows 1, 3 | effective training time, above 90 % (Meta, ByteDance); ByteDance = iterations x iteration time / total time | 23A-03, 22 | MATCH (both papers re-read) | none |
| Row 2 | ETTR includes queue time in a multi-tenant cluster | 23A-15 | MATCH (ledger) | none |
| Row 4 | MPG = Scheduling x Runtime x Program Goodput | 23A-40 | MATCH (ledger) | none |
| Row 5 | PaLM MFU 46.2 % | 23A-41 | MATCH (ledger) | none |
| Row 6 | 83 % and 85 % | 23A-14 | MATCH | none |
| Row 7 | median 97 % and 99 % in Acme vs 48 % and 4 % | 23A-20 | MATCH (re-read) | none |
| Row 8 | about 52 %, about 30 % of jobs killed or failed | 23A-42 | MATCH (ledger) | none |
| Text | "five non-equivalent ways ... utilisation at least three quantities" | 23A metric table | MATCH (count of table rows: 5 goodput-type, 3 utilisation-type) | none |

### Silent data corruption

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Prop 2 | SDC definition, OCP white paper (E3) | 23A-31 | MATCH (ledger) | none |
| same | mercurial cores "a few per several thousand machines", exact rates withheld | 23A-25 | MATCH (HotOS paper re-read, line "on the order of a few mercurial cores per several thousand machines"; "unable to reveal exact CEE rates") | none |
| same | Meta: hundreds of thousands of machines, hundreds of faulty CPUs | 23A-26 | MATCH (ledger) | none |
| same | ByteDance OSDI 2026, 23 GPUs, over 60 %, ECC and thermal | 23A-27 | MATCH (ledger) | none |
| same | detector: 3.5 x 10^7 GPU-hours, 18 incidents, 13 GPUs, 0.86 % | 23A-29 | MATCH (ledger) | none |
| same | 13 in 35 million GPU-hours is about 0.37 per million | 23A-29 | MATCH (13/35 = 0.371) | none |
| same | six of 419 attributed to SDC | 23A-30 | MATCH (table re-read) | none |
| Para 2 | OCP: tight-correctness inference susceptible; loss divergence only after many iterations | 23A-32 | MATCH (ledger) | none |
| same | replay "mitigated 40 production incidents" | 23A-28 | MATCH (ledger) | none |

### Observing the ledger (Proposition 3)

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| OTel | counters for input and output tokens; output includes reasoning; input includes cached; histograms for percentiles not total usage or cost | 23A-36 | MATCH (current doc re-read) | none |
| same | summing over spans double counts | 23A-37 | MATCH ("Don't sum gen_ai.usage.* over all spans") | none |
| same | decode latency from request duration, time to first token, output tokens | 23A-35 | MATCH (re-read) | none |
| same | both documents status Development; `gen_ai.client.token.usage` superseded by counters | 23A-36 | MATCH (v1.37.0 has the histogram; current repo has counters and per-operation histograms) | none |
| DCGM | fields 155, 156 (mJ), 203, 230; row remapping | 23A-33 | MATCH (current DCGM page re-read: BOARD_POWER_WATTS 155, TOTAL_ENERGY_CONSUMPTION 156, GPU_UTIL_RATIO 203, XID_ERROR 230, ROW_REMAP 393 ff.) | none |
| DCGM | earlier name `DCGM_FI_DEV_POWER_USAGE` | 23A-33 | UNVERIFIABLE. The name is absent from the current page and from dcgm-exporter `default-counters.csv`; the 3.3 API page returned 404. The ledger itself says "not found on the page I opened" | Either cite an older DCGM release page, or write "earlier releases and many dashboards use different names" without naming it |
| DCGM | "every value is GPU-reported and not wall power" | 23A-33 | MATCH (own conclusion) | none |
| ISO/IEC 30134-2 | three measurement categories; newer edition may have replaced 2016 text | 23A-49 | MATCH (ledger; preview only) | none |
| dcgm-exporter | publishes device fields in Prometheus format | 23A-34 | MATCH (ledger) | none |
| MLPerf Power | more than 20 organisations; 1,841 measurements; 60 systems | 23A-38 | MATCH (arXiv abstract re-read) | none |
| same | at 10,000-GPU scale estimates switches; cooling "future work"; rejects PUE | 23A-38, 39 | MATCH (ledger; body not re-read) | none |
| Worked figure | 5.0 kWh = 18 MJ; 9.0 million tokens; 2.0 J per token | derived | MATCH (5.0 x 3.6 = 18 MJ; 18/9.0 = 2.0) | none |
| No source gives wall-level J/token | | 23A-50 | MATCH (labelled E5, researcher's finding) | none |

### Attack surface (Proposition 4)

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Table row 1 | CVE-2024-0132, bulletin 2024-09-25, CVSS 9.0 Critical, fixed in 1.16.2 | 23B-01, 02 | MATCH (raw bulletin 5582 re-read: 9 / CRITICAL, fixed v1.16.2, GPU Operator 24.6.2) | none |
| same | CVE-2025-23266, bulletin 2025-07-15, 9.0 Critical, fixed in 1.17.8 | 23B-05, 06 | MATCH (raw bulletin 5659: initial release 2025-07-15, rev 2.0.0 2025-08-12, CVSS 9, fixed 1.17.8) | none |
| same | two Critical flaws in one toolkit in ten months | 23B-11 | MATCH (Sep 2024 to Jul 2025) | none |
| same | INTEL-SA-01489 Gaudi runtime | 23B-18 | MATCH (Intel page re-read; CVE-2026-32677, fixed before 1.24.0, Medium, CVSS 4.0 5.4, "08/11/2026") | none |
| Table row 2 | three 2026 driver bulletins (Jan, May, Sep) with 5, 15, 114 CVEs; none Critical in May or September | 23B-12, 13, 15, 16 | MATCH (raw bulletins 5747, 5821, 5861 re-counted: 5, 15, 114; 0 Critical; Jan 4 High 1 Medium; May 9/6; Sep 77/37) | none |
| same | citation of the January count | 23B-16 | MISMATCH in citation only. The January count of 5 is cited to [2330], [2331], [2332]. Source [2332] is the repository root (bibliography URL `https://github.com/NVIDIA/product-security`), and the January bulletin (`2026/5747/5747.md`, ledger source X8) has no bibliography number | Add a bibliography entry for the January 2026 bulletin (next free number, URL `https://raw.githubusercontent.com/NVIDIA/product-security/main/2026/5747/5747.md`) and cite it for "5"; change [2332]'s URL to `https://github.com/NVIDIA/product-security/tree/main/2026` |
| same | CSAF on GitHub from 2026-10-01 | 23B-17 | MATCH (ledger) | none |
| Table row 3 | Supermicro CVE-2025-7937 and CVE-2025-6198, High, 7.2; no exploitation known; needs high privileges | 23B-29, 30 | MATCH (vendor page re-read: High, CVSSv3 7.2 AV:N/PR:H; "not aware of any malicious exploitation") | none |
| Table row 4 | GPUHammer on RTX A6000; none on A100 or RTX 3080 | 23B-25 | MATCH (ledger) | none |
| same | LeftoverLocals CVE-2023-4969 on AMD, Apple, Qualcomm | 23B-20 | MATCH (ledger). Note CERT/CC lists AMD, Apple and Imagination, and Qualcomm as "Unknown" (23C-37); the Qualcomm claim rests on [2334] only, which is the cited source | none |
| same | ECC: up to 10 % slowdown, about 6 % capacity | 23B-27 | MATCH (ledger; sources differ 6.25 vs 6.5, "about 6" is fair) | none |
| Table row 5 | 38 attack vectors (RAND); AML.T0010.000 | 23B-46, 50 | MATCH (ledger) | none |
| Para after table | CDI mode affected "before toolkit 1.17.5" in 2025 | 23B-03, 06 | MATCH (bulletin: "CDI mode only for versions prior to 1.17.5") | none |
| same | crun not affected by CVE-2025-23266 | 23B-07 | MATCH (bulletin re-read) | none |
| same | GPUThor: four RTX workstation cards; A100, H100 not tested | 23B-28 | MATCH (ledger; secondary report, flagged in text) | none |
| AMD gap | AMD pages returned errors | 23B-19 | MATCH (ledger) | none |

### Law in Proposition 4

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| NIS 2 | Art 21(1) all-hazards; 21(2) ten measures; (d), (e), (f), (h), (i) | 22D-06, 07 | MATCH (`fetch_eu_law get 32022L2555 --article 21` re-read) | none |
| NIS 2 | Art 22 may assess; Art 21(3) take results into account | 22D-08, 09 | MATCH | none |
| NIS 2 | Art 23(4): 24 hours, 72 hours, final report within one month | 22D-10 | MATCH (final report "not later than one month after the submission of the incident notification") | none |
| Sweden | Cybersäkerhetslag (2025:1506) in force 15 January 2026; 2 kap 3 §; 2 kap 5, 6, 8 §§ | 22D-15, 17, 18 | MATCH (`sfs get` re-read) | none |
| Sweden | Cybersäkerhetsförordning (2025:1507): supervisor moves from PTS to Digitaliseringsmyndigheten on 1 January 2027 | 22D-20 | MATCH (7 §: "Upphör att gälla U:2027-01-01"; text re-read) | none |
| 2024/2690 | supplier criteria include ability to diversify sources | 22D-23 | MATCH (Annex 5.1.2(d), "where applicable") | none |
| EP procedure | "Awaiting committee decision" | 22D-63 | MATCH (OEIL page re-read, ITRE) | none |
| CRA | Art 13(8) support period at least five years; 13(9) updates ten years or remainder of support period, whichever longer | 22D-31 | MATCH (re-read) | none |
| CRA | Art 14: 24 hours, 72 hours, final | 22D-33 | MATCH | none |
| CRA | Art 71(2): reporting from 11 Sep 2026, main obligations 11 Dec 2027; Art 69(2), 69(3) | 22D-34 | MATCH (re-read) | none |
| CRA | Annexes III and IV name microprocessors, ASICs, hypervisors and container runtimes; servers and accelerators not listed | 22D-37 | MATCH (Annex III text re-read; no "server" in the Regulation text; note Annex III Class I item 10 "Physical and virtual network interfaces" is relevant to NICs and DPUs) | optional: add a clause that "physical and virtual network interfaces" are a listed Class I category, which bears on NICs and data-processing units |
| CRA | "Whether the Digital Omnibus alters these dates was not settled" | n/a | UNVERIFIABLE (declared open in the text) | none |
| DORA | applies from 17 January 2025 (Art 64) | 23D-45 | MATCH | none |
| DORA | Art 8(4), 8(6) inventory | 23D-46 | MATCH (re-read) | none |
| DORA | Art 9(4)(e), (f) | 23D-47 | MATCH | none |
| DORA | Art 28(3) register; 28(8) exit strategies | 23D-50 | MATCH | none |
| DORA | Art 30(2) locations (b) and return of data (d); 30(3)(f) exit strategies | 23D-51 | MATCH (30(3)(f) text begins "exit strategies, in particular the establishment of a mandatory adequate transition period") | none |
| DORA | worked example: Art 2(1)(n) unless Art 2(3) | not in claims_22/23 | NOT IN LEDGER, but MATCH to the instrument (Art 2(1)(n) insurance and reinsurance undertakings; Art 2(3)(b) removes those under Directive 2009/138/EC Art 4) | add a ledger row |
| DORA | first CTPP list: 19 providers, 18 November 2025; cloud and colocation; CoreWeave and NVIDIA absent | 23D-54 | MATCH (list re-read: 19 names; no CoreWeave or NVIDIA; the date 18 November is from the EIOPA release, not opened here) | none |
| Rows of Table | NIS 2 "Art 21(2)(d), 21(3); CRA Annex I Part II" | 22D-32 | MATCH | none |

### Confidential computing

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Case for maturity | CPU CVM (SEV-SNP or TDX), bounce buffers, keys destroyed at teardown or reset | 23C-01, 02, 04 | MATCH (ledger; white paper not re-opened) | none |
| same | Blackwell encrypted NVLink up to eight GPUs; TDISP and IDE | 23C-06, 08 | MATCH (ledger) | none |
| same | Azure CVM with H100 GA 24 September 2024; East US 2 and West Europe | 23C-13 | MATCH (re-read: dated 24 September 2024, "currently offered" in those regions) | none |
| same | Google page has no GA label or date | 23C-14 | MATCH (ledger) | none |
| Measured cost | "average throughput overhead below 9 per cent (below 7 in its abstract) and near zero for the largest model" | 23C-16 | MISMATCH, imprecise. The abstract's "below 7%" is for "the majority of typical LLM queries", not the average; "less than 9%" is the average (Conclusion 1) | "reports an average overhead below 9 per cent (its abstract says below 7 per cent for most typical queries) and nearly zero for larger models and longer sequences" |
| same | TTFT +18.02 % on one model on H100 and +25.60 % on H200, against about 5 % for inter-token latency | 23C-17 | MISMATCH. Table 3 (Phi3-14B): TTFT 18.02 % (H100), 25.60 % (H200); ITL 5.29 % (H100), 6.87 % (H200). "About 5" fits H100 only | "against inter-token latency overheads of 5.29 and 6.87 per cent on the same model" |
| same | E1 as measurement, preprint | 23C-16 | MATCH | none |
| Code of practice, AI Act | confidential computing "as appropriate"; Art 55(1)(d) cybersecurity for model and physical infrastructure | 22A-22, 22A-24 | MATCH for Art 55(1)(d) (re-read). The "as appropriate" quotation of the Code was not re-opened | none |
| Workload dependence | 20 to 30 % lower latency, 45 to 70 % higher throughput without protection | 23C-18 | MATCH (arXiv abstract re-read) | none |
| same | 17.7 and 21.1 % throughput fall; TTFT +21.8 and +27.8 % | 23C-19 | MATCH (arXiv API record re-read). Note: arXiv id 2607.19353 with "submitted 20 May 2026" is an odd pairing; the API record shows published 2026-05-20, as the ledger says | none |
| Threat model | NVIDIA goals and scope | 23C-03 | MATCH (ledger) | none |
| same | WireTap SGX key DDR4; Battering RAM SEV-SNP DDR4 on fully patched systems; TEE.fail DDR5 | 23C-21, 22, 23 | MATCH (tee.fail re-read: DDR5, all Intel CPUs with DDR5, AMD SEV-SNP with DDR5) | none |
| same | TEE.fail "extracted Intel attestation keys can relay NVIDIA GPU attestations from other devices" | 23C-23 | MISMATCH, imprecise. The page says extracted keys "forge attestations from both TDX and SGX" and that GPU attestation reports "are not bound to the identity of a specific CVM", so an attacker "can cheaply relay an attestation report from a spot GPU on another remote provider". It does not say the Intel keys perform the relay | "TEE.fail reports that forged CPU attestations, combined with GPU attestation reports that are not bound to a specific confidential virtual machine, let an attacker present a relayed report from another provider's GPU, without breaking the GPU itself" |
| same | Battering RAM page does not confirm TDX | 23C-22 | MATCH (ledger) | none |
| Interconnect | Hopper multi-GPU: NVLink not encrypted; eight-GPU, four-NVSwitch; no key rotation; IV exhaustion crash | 23C-05, 07 | MATCH (ledger) | none |
| Assurance | NRAS logs IP address and GPU identity | 23C-09 | MATCH (re-read: "IP addresses and information about your GPU ... device's unique identity") | none |
| same | RFC 9334 | 23C-10 | MATCH (ledger; abstract only via summariser) | none |
| same | MLSys 2026 analysis: plaintext metadata, scrub pushbuffers signed not encrypted, timing channel, no demonstrated breach, one H100, "proprietary and difficult to inspect" | 23C-26, 27 | MATCH (abstract wording re-read; the "MLSys 2026" venue is from the ledger and does not appear in the arXiv API record, v2 17 April 2026; venue unverified) | none |
| same | RAND "still nascent" | 23B-48 | MATCH (ledger) | none |
| same | BIS paper: vendor-specific attestation, outdated image on allow list | 23C-29, 30 | MATCH (ledger). Bibliography says "September 2026"; not re-opened | none |
| Sovereignty | SEAL-0 to SEAL-4; EUCS not adopted on 3 November 2025 | 23C-38, 39 | MATCH (ledger) | none |
| GDPR | Art 32(1)(a) pseudonymisation and encryption | 23C-31 | MATCH (re-read) | none |

### Isolation

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| MIG | up to seven instances; memory controllers, DRAM address buses, L2 banks, crossbar ports | 23C-32 | MATCH (ledger) | none |
| MIG | Behind Bars, 2026: infer kernel launch patterns | 23C-33 | MATCH (ledger) | none |
| AMD | partitions share HBM, power, thermal and PCIe bandwidth | 23C-35 | MATCH (ledger) | none |
| MPS | isolated address spaces; fatal fault notifies all clients; same user; multiuser mode | 23C-34 | MATCH (ledger) | none |
| Residual | LeftoverLocals; NVIDIA "not affected"; status as of January 2024 | 23B-21, 23C-37 | MATCH (ledger) | none |
| Naghibijouybari 2018 | spy infers a network's structure | 23B-24 | MATCH (ledger) | none |

### Retirement

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| NIST | SP 800-88 Rev 2, September 2025; clear, purge, destroy | 23D-01, 02 | MATCH (NIST page re-read: September 2025, Chandramouli and Hibbard, supersedes Rev 1) | none |
| same | flash: overwriting insufficient; CE assurance; volatile media in scope; statement of volatility | 23D-04 to 07 | MATCH (ledger, PDF read by researcher) | none |
| Table | H100 scrub on FLR; ephemeral keys | 23D-09, 10 | MATCH (ledger) | none |
| Table | DGX SSD deletion; Secure Flash; Dell System Erase and rollback firmware; HPE Gen11 | 23D-11 to 15 | MATCH (ledger) | none |
| Table | OCP drives paper, E4 | 23D-16 | MATCH | none |
| Export | Reg 2021/821 Art 2(2) "export" includes re-export; Art 3(1) authorisation for Annex I items | 23D-27 | MATCH (re-read) | none |
| same | consolidated Annex I (21 Sep 2026) has no 3A090, 4A090 or "advanced computing"; 4A003.b over 70 Weighted TeraFLOPS | 23D-28 | MATCH (full-text search of the 766,126-character consolidated text: 0 hits each; 4A003.b quoted) | none |
| same | Delegated Regulations 2025/2003 and 2026/1405 in the consolidated version | 23D-29 | MATCH (ledger) | none |
| Ecodesign | 2019/424 Annex II 1.2: disassembly (storage, memory, CPU, expansion and graphics cards; from 1 March 2020); secure data deletion (1 March 2020) | 22C-29 | MATCH (Annex text re-read; also lists motherboard, PSU, chassis, batteries) | none |
| same | firmware: latest firmware for at least eight years after the last unit; free security updates for at least eight years (from 1 March 2021) | 22C-29 | MISMATCH, imprecise. Point 1.2.3: the latest firmware is available from two years after the first placing on the market, for at least eight years after the last placing on the market, "free of charge or at a fair, transparent and non-discriminatory cost"; security updates from placing on the market until at least eight years after the last unit, free of charge | "the latest firmware version available from two years after first placing on the market for at least eight years after the last unit (free of charge or at a fair, transparent and non-discriminatory cost), and security updates free of charge for at least eight years after the last unit (from 1 March 2021)" |
| same | more than four sockets excluded; integrated-APA and HPC servers excluded from idle and active-state limits | 22C-26, 27 | MATCH (Annex II 2.1 re-read) | none |
| same | review due March 2022 (Art 8) | 22C-31 | MATCH | none |
| ESPR | Art 79(1)(a)(i): Directive provisions continue for servers until 31 December 2026 | 22C-33 | MATCH (re-read; servers and data storage products named) | none |
| same | product passport only after a delegated act; 2025 working plan schedules none | 22C-34 to 36 | MATCH (ledger) | none |
| WEEE | applies to all EEE since 15 August 2018 | 22C-37 | MATCH (Art 2(1)(b)) | none |
| WEEE | "Article 13 puts financing of treatment for non-household users on producers of equipment placed on the market from that date [15 August 2018]" | 22C-40 | MISMATCH. Art 13(1): financing "resulting from products placed on the market after 13 August 2005 is to be provided for by producers"; the text does not use 15 August 2018. Art 13(2) allows agreements on other financing methods. The ledger row 22C-40 carries the same error | "Article 13(1) puts the financing of collection, treatment, recovery and disposal of WEEE from users other than private households on producers for products placed on the market after 13 August 2005, and Article 13(2) lets producers and users agree other financing methods" |
| same | Art 2(4) exclusion for large-scale fixed installations | 22C-38 | MATCH (Art 2(4)(c)) | none |
| Table | 62 million tonnes (2022); 22.3 %; 82 million tonnes and 20 % by 2030 | 23D-31, 32 | MATCH (ITU page re-read; "62 billion kg") | none |
| Table | EEA 39 % (2024) vs 65 %; down from 48.6 % (2019) | 23D-33 | MATCH (re-read) | none |
| Table | Microsoft 90 % in 2024; weight-based | 23D-34, 35 | MATCH (PDF re-read: "We met that goal a year early in 2024"; 3.2 million components) | none |
| Table | Google over 7.5 million components in 2025 | 23D-36 | MATCH (re-read; "for internal reuse") | none |
| Depreciation | Alphabet six years; Oracle 1 to 6, primarily six; Meta 5.5 from 1 Jan 2025; Amazon subset six to five from 1 Jan 2025 | 23D-17, 19, 20, 21 | MATCH (SEC pages re-read by WebFetch; Amazon note also gives $1.4 billion and $1.0 billion) | none |
| same | Microsoft two to six years; CoreWeave six years, five to six in 2023 and risk factor | 23D-18, 22, 23 | MATCH (ledger; not re-opened, Microsoft read in a third-party copy) | replace third-party copy by the SEC address if reachable |
| Titan | "over six years its GPUs began to fail from silver sulfide corrosion of a resistor" | 23D-25 | MISMATCH, imprecise. ORNL: "Starting in 2016, GPGPUs started failing due to silver sulfide corrosion"; the six years is the study period | "over a six-year production period, GPUs began failing from 2016 owing to silver sulfide corrosion of a resistor" |
| same | Kepler-generation | 23D-25 | NOT IN LEDGER (ledger says K20X; "Kepler" is not on the pages read) | cite the ORNL or SC20 page for K20X or drop "Kepler-generation" |
| Embodied carbon | six-year life; embodied about 10 %, operational about 90 %; about 70 % market-based | 23D-37 | MATCH (PDF re-read; "over the six year accelerator lifetime ... ~70%") | none |

### Power and water

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Meta | tens of megawatts; 1 to 2 % diurnal | 23A-08, 09 | MATCH (re-read) | none |
| NERC | 230 kV fault, about 1,500 MW, exclusively data-centre type, not anticipated; 10 July 2024 | 23A-44 | MATCH (PDF re-read; event 10 July 2024, published 8 January 2025) | none |
| same | "they moved load to backup systems after six faults in 82 seconds" | 23A-45 | MISMATCH, imprecise. NERC: six faults in an 82-second period; most of the sustained loss (about 1,260 MW) coincided with the third voltage depression and did not return for hours; a typical counting scheme triggers at three disturbances within about a minute | "the 230 kV line faulted six times in 82 seconds; about 1,260 MW dropped off at the third voltage depression, because the data centres' own scheme, which typically counts three disturbances in about a minute, moved load to backup and held it off until manual reconnection" |
| same | NERC Level 3 alert, 4 May 2026; ride-through, recorders, ramp rate | 23A-46, 47 | MATCH (ledger; seven actions not all read) | none |
| ENTSO-E | 11 December 2025; spikes, drops, oscillations; several GW; above 1 kV | 23A-48 | MATCH (ledger) | none |
| Water | 5.4 million litres, 700,000 on site | 23D-40 | MATCH (PDF re-read) | none |
| same | 1 to 9 L/kWh server energy; 3.1 L/kWh off-site | 23D-41 | MATCH (re-read; 3.1 appears; US average EWIF 3.14 in tables) | none |
| same | Uptime 47 % | 23D-43 | MATCH (ledger; PDF read by researcher) | none |
| Microsoft | zero water since August 2024; over 125 million litres; late 2027; nominal energy rise | 23D-44 | MATCH (blog re-read). The blog says new designs "since August 2024" and pilots "in 2026" coming online late 2027 | none |

### Remaining chapter items

| Location | Sentence | Ledger | Verdict | Correction |
|---|---|---|---|---|
| Practical guide | defaults: DCGM scrape 15 s, meter 15 min, screen every 90 days, patch Critical 7 days, High 30, firmware 90 | none | NOT IN LEDGER (the chapter states "none comes from a source") | none; acceptable as declared defaults |
| Worked example | record numbers, TKL, RDR-HM-2301 | EXAMPLE_ORGANISATIONS | MATCH (illustrative; formats declared) | none |
| Org profiles | Nordvik about 6,000 employees, 450,000 residents; Hansa about 9,500, seven countries, Hamburg | EXAMPLE_ORGANISATIONS.md | MATCH (re-read) | none |
| Series references | "*AI Export Control*, Chapter 6" and "Chapter 8" | none | UNVERIFIABLE here (series chapter numbers not checked against the earlier volume) | confirm against Book 15 |
| Summary | 419 in 54 days; 1,500 MW; accounting lives 5.5 to 6 years | as above | MATCH, but "5.5 to 6" omits Microsoft two to six, Amazon five for a subset and Oracle 1 to 6 | "five to six years (Amazon five for a subset, Meta 5.5, others six)" |
| Source labels | `[2375, Chandramouli & R. and Hibbard, 2025]`, `[2351, NVIDIA (n.d.), n.d.]`, `[2386, CoreWeave & Inc, 2026]`, `[2381, Alphabet Inc, 2026]`, `[2201, European Union (2024 & consolidated 2026-07-27), 2024]` | bibliography | MISMATCH of form. Link labels are malformed author strings (stray "R.", doubled "(n.d.), n.d.", "& Inc") | normalise to `Chandramouli and Hibbard, 2025`, `NVIDIA, n.d.`, `CoreWeave, 2026`, `Alphabet, 2026`, `European Union, 2024`; run `format_citations --fix` |

## B. Sentences beyond class and control (exploitation detail)

None gives a step, payload or proof of concept. Borderline sentences that a reviewer may wish to soften:

1. Prop 4 limits paragraph: "Container Device Interface mode ... was itself affected ... before toolkit 1.17.5, and the choice of low-level runtime changes exposure to CVE-2025-23266". This is configuration-level exposure information. It is in the vendor bulletin and is defensive, so it may stay, but "the choice of low-level runtime" could be reduced to "exposure depends on runtime configuration, as the bulletin states".
2. Prop 5 assurance: the list "metadata in plaintext shared memory, scrub pushbuffers signed but not encrypted and a possible transfer-size timing channel" names specific GPU data paths. It is the authors' abstract-level finding, not a procedure. Consider "several data paths that are not fully protected" and keep the paper cited.
3. Prop 5 threat model: "TEE.fail ... relay NVIDIA GPU attestations from other devices" describes an attack outcome by class; no steps. Keep, with the correction above.
4. Attack-surface table, "Wiz ... could reach other customers' data and models" is already labelled a reported consequence. No change.

No cost figures, tooling, parts lists or reproduction steps for WireTap, Battering RAM, GPUHammer or GPUThor appear.

## C. Sources not re-opened this round (rows marked "ledger")

NVIDIA CC white paper v1.3 and R590 release notes, RAND report, CCC analysis, BIS paper, Cloud Sovereignty Framework, EUCS brief, MIG, MPS, AMD partition pages, CERT/CC, Trail of Bits, GPUHammer, BleepingComputer, GPU.zip, Hacker News (GPUThor, Supermicro), CISA, NIST 800-193, DMTF, TCG, PUE preview, NIST 800-88r2 body, NVIDIA H100 and DGX pages, Dell, HPE, OCP drive paper, PaLM, Wongpanich, Jeon, Hochschild (quote only), Dixit, Zheng and Lei (OSDI pages), MLPerf Power body, Microsoft and CoreWeave 10-K, Uptime, ENTSO-E, NERC alert, Code of Practice text, EUR-Lex links for the Commission Guidelines. The two TEE.fail and NRAS rows, and the Azure, ITU, EEA, Microsoft, Google, ORNL pages, were checked by WebFetch, which summarises; their quoted words should be matched once against the page before print.

## D. Open items for the lead

1. Add the January 2026 NVIDIA bulletin to the bibliography and repoint [2332].
2. Correct WEEE Art 13 sentence and ledger row 22C-40.
3. Correct the Delta MTBE sentence, the Zhu et al. sentences (three corrections), the NERC mechanism sentence, the Titan sentence, the Ecodesign firmware sentence and the TEE.fail relay sentence as above.
4. Find a source for the earlier DCGM field name or drop the name.
5. Confirm the series cross-references to *AI Export Control* chapters.
