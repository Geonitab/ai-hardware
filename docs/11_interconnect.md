# Interconnect: scale-up, scale-out and the fabric {#interconnect}

A model larger than one chip needs a network, and in practice it needs two, with different physics, different owners and a large gap in bandwidth between them. This chapter concerns **L3 Interconnect** and the two workload classes it shapes most: **W1 Train**, where the fabric bounds cluster size and utilisation, and **W3 Decode**, where it bounds batch size and expert parallelism. It asks which layer is the **binding constraint** when a system is scaled past one chip, and it tests two parts of the thesis: **T0**, that the binding constraint moves over the generations to the fabric between chips, and **T5**, that dependency is an architectural risk, here in the form that Europe has no product-level scale-up fabric. Figures carry the grades **E1** to **E5** of Chapter 2 and are dated as of 2026-12-04. Chapters 4 to 6 hold the per-chip tables, Chapter 9 the memory, Chapter 13 training and Chapter 14 serving.

*Research question: How do the two tiers of interconnect limit the useful size of a training cluster and the batch and expert-parallel limits of decode, and how much of the lost capacity in published reports is the network rather than something else?*

*Answer in brief: The scale-up domain sets which parallelism is affordable, and load balancing and congestion handling set the tail of the scale-out fabric. In the published training reports the network was a design constraint and a minor share of interruptions (42 of 419 in Llama 3), not the main cause of lost time, so T0 is supported as a design constraint and open, on this evidence weakened, as the binding constraint. Ethernet's case is observable for scale-out and speculation for scale-up. No European scale-up fabric was found, which supports T5.*

![A diagram of the two interconnect tiers, the parallelism each carries and the limits that bound them](images/diagram_11_interconnect.png)

*Figure 11.1: Scale-up carries tensor and expert parallelism, scale-out carries data and pipeline parallelism, and each tier meets its own limit.*

## The argument in eight propositions

1. **Two tiers.** Scale-up and scale-out have different physics and owners; in the same vendor datasheets scale-up bandwidth per accelerator is 6 to 18 times scale-out.
2. **Parallelism follows the domain.** Tensor and expert parallelism stay inside it; data and pipeline parallelism cross the network. For W3 Decode, batch and expert-parallel limits follow the domain size (argued, not measured).
3. **Predictable cost.** A simple model and a measured bus bandwidth predict collective cost, as an upper bound on exposed time.
4. **Utilisation.** Measured utilisation in published reports bounds useful cluster size, and in them the network is not the main cause of lost time.
5. **Congestion.** Load balancing and congestion, not raw bandwidth, decide a fabric's tail.
6. **Ethernet.** "Ethernet will make proprietary fabrics obsolete" is observable for scale-out and unproven for scale-up.
7. **Optics.** Optics set the next limit, on mostly vendor evidence.
8. **Europe.** No European scale-up fabric was found, and the fabric is a lock-in layer.

## Why a model larger than one chip needs a network

Meta trained Llama 3 405B on up to 16K H100 GPUs with 80 GB of HBM3 each ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). Taking 405 × 10^9 parameters from the model's name and BF16 weights at 2 bytes each (Chapter 10), the weights alone are 810 GB, 10.1 times the memory of one such GPU: at least 11 GPUs before any gradient, optimiser state, activation or KV cache. At FP8 the weights are 405 GB and at least 6 GPUs are needed. Capacity is Chapter 9's subject; the point here is that capacity puts the model across several chips, the time to train puts it across thousands, and every chip must exchange results with the others.

The exchange runs over two networks. The UALink Consortium describes UALink as scale-up, with accelerators in one domain addressing each other's memory directly by load and store, and Ultra Ethernet as primarily scale-out, and calls them complementary ([1109, UALink Consortium, n.d.](29_references.md#source-1109)). I use the terms in that sense. The **scale-up domain** is the set of accelerators joined by a memory-semantic fabric such as NVLink inside a server or rack. The **scale-out network** joins domains through network interface cards (NICs) and switches.

## Two tiers, two physics (proposition 1)

Table 11.1 sets scale-up beside scale-out bandwidth per accelerator, from one vendor's documents in each row so that the direction convention matches. All figures are peak specifications (E3), not measurements.

**Table 11.1: Scale-up against scale-out bandwidth per accelerator, same vendor and same direction convention.**

| System | Scale-up per accelerator | Scale-out per accelerator | Ratio | Direction | Source |
|---|---|---|---|---|---|
| NVIDIA Vera Rubin NVL72 | 3 TB/s (NVLink 6) | 0.45 TB/s | 6.7 | Bidirectional on both sides | ([1105, NVIDIA, n.d.](29_references.md#source-1105)) |
| AMD Instinct MI455X (Helios) | 3.6 TB/s (36 UALoE links of 400 Gbit/s per direction) | 0.6 TB/s (up to three AI-NICs) | 6.0 | Bidirectional on both sides | ([1112, AMD, 2026](29_references.md#source-1112)) |
| Intel Gaudi 3 | 21 × 200 GbE ports, 4.2 Tb/s | 3 × 200 GbE ports, 0.6 Tb/s | 7.0 | Per direction, by port rate (derived) | ([1120, Intel, 2025](29_references.md#source-1120)) |
| NVIDIA GB200 NVL72 (DGX) | 1.8 TB/s (NVLink 5) | One 400 Gb/s NIC, 50 GB/s per direction | 18 | Scale-up direction not stated on the page; read as bidirectional | ([1101, NVIDIA, n.d.](29_references.md#source-1101)) ([1124, NVIDIA, n.d.](29_references.md#source-1124)) |

The 18 rests on a reading. NVIDIA's NVLink page states that the NVLink 6 figure is bidirectional ([1102, NVIDIA, n.d.](29_references.md#source-1102)), and the Hopper description shows 900 GB/s for NVLink 4 as 18 links of 25 GB/s per direction, counted both ways ([1151, NVIDIA, 2022](29_references.md#source-1151)). I read the GB200 figure the same way: 900 GB/s per direction against 50 GB/s per direction is 18 on either convention. A lower ratio appears on an export-restricted part: DeepSeek reports 160 GB/s of NVLink against 50 GB/s of InfiniBand on its H800 cluster, 3.2 times ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)). The range of 6 to 18 describes current full-specification datasheets, not a law.

Vendor documents also disagree with themselves. NVIDIA's NVL72 and NVLink pages give 3 TB/s per Rubin GPU and 216 TB/s per rack, marked preliminary ([1105, NVIDIA, n.d.](29_references.md#source-1105)) ([1102, NVIDIA, n.d.](29_references.md#source-1102)); its NVLink Fusion page gives 3.6 TB/s and 260 TB/s ([1106, NVIDIA, n.d.](29_references.md#source-1106)), which would make the ratio 8. I use 3 TB/s and name the page. AMD's white paper gives MI355X links of 153 GB/s, 1.07 TB/s in total ([1112, AMD, 2026](29_references.md#source-1112)), and its brochure 7 × 144 GB/s ([1114, AMD, 2026](29_references.md#source-1114)). AWS gives Trainium3 at 2 TB/s on its instance page ([1118, AWS, n.d.](29_references.md#source-1118)) and 2,560 GB/s in its Neuron documentation ([1158, AWS, n.d.](29_references.md#source-1158)).

Table 11.2 records the scale-up domains found. Where the sources do not show shipment, the status says so.

**Table 11.2: Scale-up domains, as of 2026-12-04.**

| System | Domain | Per-accelerator bandwidth | Medium | Status | Grade, source |
|---|---|---|---|---|---|
| NVIDIA H100 (HGX) | 8 | 900 GB/s, total over 18 links | Not stated | Hopper description of March 2022 | E3 ([1151, NVIDIA, 2022](29_references.md#source-1151)) ([1102, NVIDIA, n.d.](29_references.md#source-1102)) |
| AMD MI300X | 8, full mesh, no switch | 7 × 128 GB/s = 896 GB/s (derived) | Not stated | 2023 product | E3 ([1113, AMD, 2025](29_references.md#source-1113)) |
| AMD MI355X | 8 | 1.07 or 1.01 TB/s (see above) | Not stated | 2026 documents | E3 ([1114, AMD, 2026](29_references.md#source-1114)) |
| Intel Gaudi 3 | 8, all-to-all | 21 × 200 GbE (RoCE) | Ethernet | Intel paper of March 2025; current product status not checked | E3 ([1120, Intel, 2025](29_references.md#source-1120)) |
| NVIDIA GB200 NVL72 | 72, switched | 1.8 TB/s | Copper cable cartridge | Used in an audited MLPerf Training v6.1 submission of November 2026 | E3 ([1101, NVIDIA, n.d.](29_references.md#source-1101)) ([1185, NVIDIA, 2024](29_references.md#source-1185)); E1 for the result ([1168, MLCommons, 2026](29_references.md#source-1168)) |
| NVIDIA Vera Rubin NVL72 | 72, switched | 3 TB/s (3.6 on another page) | Copper NVLink 6 spine | Page says "Available Now" and ramping; audited entries of 256 to 1,024 GPUs | E3 ([1105, NVIDIA, n.d.](29_references.md#source-1105)); E4 ([1169, NVIDIA, 2026](29_references.md#source-1169)) |
| AMD Helios (MI455X) | 72, single hop | 3.6 TB/s peak bidirectional | Ethernet signalling (UALoE) | Announced and specified; shipment not verified | E3 ([1112, AMD, 2026](29_references.md#source-1112)); E4 ([1155, AMD, 2026](29_references.md#source-1155)) |
| AWS Trn3 UltraServer | 144, all-to-all | 2 or 2.56 TB/s | Not stated | Product page; no deployment record in the evidence | E3 ([1118, AWS, n.d.](29_references.md#source-1118)) |
| Google TPU v4 | 4,096, 3D torus | 6 ICI links of 50 GB/s, direction not stated | Optical circuit switches between blocks | Deployed since 2020 per the authors | E4 ([1115, Jouppi et al., 2023](29_references.md#source-1115)) |
| Google TPU7x (Ironwood) | 9,216, 3D torus | 1.2 TB/s bidirectional (6 links of 200 GB/s) | Optical circuit switches not stated | Documented as available on Google Cloud | E3 ([1117, Google Cloud, 2026](29_references.md#source-1117)) |
| Alibaba Panjiu AL144 | 144 per rack, 288 paired | Not stated | Copper in rack, optics across racks | Planned; compatibility testing "next" (October 2026) | E4 ([1111, UALink Consortium, 2026](29_references.md#source-1111)) |
| UALink 200G 1.0 | Up to 1,024 | 200G per lane | Copper, a few metres without a repeater | Specification listed as available, undated on the page; no shipping product verified | E2 ([1108, UALink Consortium, n.d.](29_references.md#source-1108)) ([1109, UALink Consortium, n.d.](29_references.md#source-1109)) |

Three observations follow. First, the switched all-to-all domains that the evidence shows in use have 72 GPUs. The Register reported in July 2025 that it knew of no NVLink deployment beyond 72 GPU sockets, although NVIDIA says its switch technology supports 576 accelerators ([1119, Mann, 2025](29_references.md#source-1119)). AWS states 144 chips for Trn3 on a product page ([1118, AWS, n.d.](29_references.md#source-1118)) without a deployment record, so I rank no domain beyond what each source says. NVIDIA's roadmap statement of up to 1,152 accelerators carries no specification or date ([1106, NVIDIA, n.d.](29_references.md#source-1106)): *speculation*.

Second, a 9,216-chip torus and a 72-GPU switched domain are different kinds of domain: in a torus each chip has six links and distant chips communicate through others, so domain size is not the bandwidth a pair of chips sees ([1117, Google Cloud, 2026](29_references.md#source-1117)).

Third, AMD's UALoE carries the Infinity Fabric protocol over Ethernet lanes ([1112, AMD, 2026](29_references.md#source-1112)), and the sources do not show that it interoperates with UALink 1.0 silicon, so Helios is not a UALink system. As of December 2025 the UALink Consortium described IP vendors delivering IP, switch suppliers developing silicon and accelerator vendors designing parts ([1110, UALink Consortium, 2025](29_references.md#source-1110)); a post of 31 August 2026 announced demonstrations of controller IP, not products ([1156, UALink Consortium, 2026](29_references.md#source-1156)). The consortium states that open-standard products typically reach the market 1 to 2 years after a specification ([1109, UALink Consortium, n.d.](29_references.md#source-1109)). That is *expected* on its authority, with no shipping product the present fact. Alibaba's AL144 plan is *expected* only in that its targets are published and the ODCC has agreed to run compatibility tests ([1111, UALink Consortium, 2026](29_references.md#source-1111)).

The owners differ. The scale-up fabric comes with the accelerator and its vendor: NVLink with NVIDIA, Infinity Fabric and UALoE with AMD, ICI with Google, NeuronLink with AWS. NVIDIA describes NVLink Fusion as letting hyperscalers deploy custom accelerators and CPUs into its rack-scale infrastructure, without saying which parts stay NVIDIA-only ([1106, NVIDIA, n.d.](29_references.md#source-1106)). The scale-out network is bought from a different set of vendors and is the part a buyer can in principle source separately. Both facts return in the section on Europe.

## Collectives and the parallelism they dictate (proposition 2)

A collective is an operation in which a group of accelerators exchanges and combines data. NCCL, NVIDIA's collective library, implements all-reduce, broadcast, reduce, all-gather, reduce-scatter, all-to-all, gather and scatter ([1153, NVIDIA, n.d.](29_references.md#source-1153)). Four matter here.

**Table 11.3: The four collectives of this chapter.**

| Collective | Each rank ends with | NCCL-tests bus-bandwidth factor, n ranks | Where the evidence uses it |
|---|---|---|---|
| All-reduce | The sum of all ranks' vectors | 2(n−1)/n | Tensor-parallel layer reductions; data-parallel gradient reduction ([1132, Narayanan et al., 2021](29_references.md#source-1132)) |
| Reduce-scatter | One shard of the sum | (n−1)/n | First half of a ring all-reduce ([1129, Thakur et al., 2005](29_references.md#source-1129)) |
| All-gather | Every rank's shard, concatenated | (n−1)/n | Second half of a ring all-reduce ([1129, Thakur et al., 2005](29_references.md#source-1129)) |
| All-to-all | A distinct block from every other rank | (n−1)/n | Expert-parallel token dispatch ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)) |

The factors are those NCCL-tests use to convert a time into bus bandwidth ([1131, NVIDIA, n.d.](29_references.md#source-1131)). For all-reduce the factor reflects a lower bound: some process must communicate at least 2(N−1)/N times the data size, and a ring reaches it ([1130, Patarasuk & Yuan, 2009](29_references.md#source-1130)).

The Megatron-LM analysis gives the volumes that decide where each parallelism can live. Tensor parallelism all-reduces tensors of size b·s·h (microbatch, sequence length, hidden size) twice in the forward and twice in the backward pass of every layer, about 8·b·s·h·(t−1)/t per layer per device per microbatch for tensor-parallel size t; pipeline parallelism sends b·s·h between consecutive stages per microbatch ([1132, Narayanan et al., 2021](29_references.md#source-1132)). The first is a latency-sensitive collective on the critical path of every layer, the second a point-to-point transfer that tolerates distance, and the authors advise tensor parallelism inside a node and pipeline parallelism across nodes ([1132, Narayanan et al., 2021](29_references.md#source-1132)). Meta orders the Llama 3 dimensions as tensor, context, pipeline and data, because the innermost needs the highest bandwidth and lowest latency and is confined to one server ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). The trillion-parameter Megatron-LM run on 3,072 GPUs used an effective bisection bandwidth of 892 GB/s for pipeline traffic and 12.9 TB/s for data-parallel all-reduce ([1132, Narayanan et al., 2021](29_references.md#source-1132)). Both are builder reports (E4, as the next sections explain).

Mixture-of-experts models add expert parallelism, whose all-to-all sends tokens to the accelerators holding the selected experts. DeepSeek-V3 shows a design bending to the two tiers: NVLink gave 160 GB/s and InfiniBand 50 GB/s on its H800 cluster, so each token is limited to at most 4 nodes ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)). Overlapping hides the all-to-all, at a price: 20 of the 132 streaming multiprocessors of each H800, 15.2 per cent, run communication kernels instead of arithmetic, and the authors ask future hardware to offload this work and to unify the scale-out and scale-up networks ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)). The cost of the fabric moved to compute. Meta adds that multidimensional parallelism keeps the largest collective to hundreds of GPUs even in jobs of tens of thousands ([1127, Gangidi et al., 2024](29_references.md#source-1127)).

For W3 Decode I draw an inference that the ledger does not measure. Serving a mixture-of-experts model puts an all-to-all in every expert layer of every decode step. If one replica's experts sit inside one scale-up domain the all-to-all runs on the fast tier; if they spread across domains it runs on the slow one. On that reasoning the batch a replica can serve at a given latency, and the experts it can spread over accelerators, follow the domain size: 8 in a server, 72 in a rack. Operators state that applications trend towards smaller messages and lower latency across larger domains ([1122, OCP, 2026](29_references.md#source-1122)); AMD specifies 72 GPUs with 31 TB of shared memory in one domain ([1112, AMD, 2026](29_references.md#source-1112)); Broadcom claims that one Tomahawk 6 chip can connect 512 accelerators with single-hop all-to-all ([1147, Broadcom, 2026](29_references.md#source-1147)). None is a decode measurement, and the evidence holds none that relates decode throughput to domain size. This is the chapter's argument, not a general law. Chapter 14 takes up serving.

## Predicting the cost of a collective (proposition 3)

Thakur, Rabenseifner and Gropp model the time to send n bytes between two nodes as α + nβ, with α the start-up latency per message, β the transfer time per byte and γ the per-byte reduction cost ([1129, Thakur et al., 2005](29_references.md#source-1129)). A ring all-reduce on p processes costs 2(p−1)α plus a bandwidth term of 2((p−1)/p)·nβ plus the reduction; recursive halving and doubling has the same bandwidth term and a latency term of 2 lg p·α for a power-of-two p. The authors advise the ring only for small or medium process counts or large vectors, and the model ignores contention ([1129, Thakur et al., 2005](29_references.md#source-1129)).

NCCL-tests turn a time t for S bytes into an algorithm bandwidth, algbw = S/t, and a bus bandwidth comparable with hardware peak regardless of rank count: for all-reduce, busbw = algbw × 2(n−1)/n ([1131, NVIDIA, n.d.](29_references.md#source-1131)). The factor assumes point-to-point operations, so algorithms that reduce in the network or use NVLink can report more than a link rate ([1131, NVIDIA, n.d.](29_references.md#source-1131)). Solving for time gives the formula of this chapter: **t = 2(n−1)/n × S / busbw**.

### Worked example: all-reduce of a 70-billion-parameter gradient

Microsoft reports NCCL all-reduce measurements on Azure ND H100 v5 nodes (eight H100 GPUs and eight 50 GB/s ConnectX-7 NICs, about 400 GB/s per node) at a 16 GB message: 481.42 GB/s of bus bandwidth on 8 GPUs in one node and 354.20 GB/s on 1,024 GPUs across 128 nodes ([1150, Affaticati et al., 2025](29_references.md#source-1150)). It is an operator-run measurement on the operator's own cloud (E4); run dates and algorithm bandwidths are not reported, and the ledger records the table values as read through a fetch tool, to be re-checked before reuse. The first case runs on the scale-up fabric, the second across scale-out. The gradient is an assumption: 70 × 10^9 parameters at 2 bytes (BF16), S = 140 GB.

**Table 11.4: Time for an all-reduce of 140 GB (assumption) at the measured bus bandwidth.**

| Case | n | Factor 2(n−1)/n | busbw (measured, 16 GB) | algbw = busbw / factor | t = S / algbw |
|---|---|---|---|---|---|
| One node, NVLink | 8 | 1.750 | 481.42 GB/s | 275.1 GB/s | 0.509 s |
| 128 nodes, InfiniBand | 1,024 | 1.998 | 354.20 GB/s | 177.3 GB/s | 0.790 s |

The ratio is 1.55: leaving the scale-up domain lengthens this all-reduce by about half, although the in-node figure uses NCCL's NVLS algorithm, which can report more than a link rate ([1131, NVIDIA, n.d.](29_references.md#source-1131)). The helper reproduces the table and the latency terms below.

```python
"""All-reduce time from NCCL-tests bus bandwidth, and the alpha-beta terms."""
from math import log2

def allreduce_time_s(size_gb: float, ranks: int, busbw_gbs: float) -> float:
    """time = 2(n-1)/n x S / busbw  (algbw = busbw / (2(n-1)/n), t = S / algbw)."""
    return 2 * (ranks - 1) / ranks * size_gb / busbw_gbs

def latency_terms_s(ranks: int, alpha_s: float) -> dict:
    """Latency terms only: ring 2(p-1)alpha, halving-doubling 2 lg(p) alpha."""
    return {"ring": 2 * (ranks - 1) * alpha_s,
            "halving_doubling": 2 * log2(ranks) * alpha_s}

GRADIENT_GB = 70e9 * 2 / 1e9           # assumption: 70e9 parameters, BF16 gradients
CASES = [                              # operator-run busbw at 16 GB (source 1150)
    ("8 GPUs, one node, NVLink", 8, 481.42),
    ("1,024 GPUs, 128 nodes, InfiniBand", 1024, 354.20),
]

if __name__ == "__main__":
    for name, n, bus in CASES:
        factor = 2 * (n - 1) / n
        t = allreduce_time_s(GRADIENT_GB, n, bus)
        print(f"{name}: factor {factor:.3f}, algbw {bus / factor:.1f} GB/s, "
              f"t = {t:.3f} s")
    lat = latency_terms_s(1024, alpha_s=10e-6)   # assumption: alpha = 10 microseconds
    print({k: f"{v * 1e3:.1f} ms" for k, v in lat.items()})
```

Four sensitivities limit what the number means.

- **Message size.** The bus bandwidth was measured at 16 GB and applied at 140 GB, an extrapolation. At small messages the latency term takes over. Meta puts latency across a large cluster at up to tens of microseconds ([1123, Grattafiori et al., 2024](29_references.md#source-1123)); taking 10 µs as an assumption, the ring's latency term at p = 1,024 is 2 × 1,023 × 10 µs = 20.5 ms and halving and doubling's is 0.2 ms, against 5.6 µs for the bandwidth term of a 1 MB message even at the large-message bus bandwidth. Algorithm choice then matters more than link speed; which algorithm NCCL selects at a given size is not verified here.
- **Overlap.** Real training overlaps reduction with backward compute, and DeepSeek reports hiding its communication this way ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)). The 0.51 s and 0.79 s are an upper bound on exposed time, not a step time.
- **Sharding.** A 70-billion-parameter model would not all-reduce 140 GB on every GPU; sharding and tensor and pipeline parallelism divide the volume (Chapter 13).
- **Ceiling.** The multi-node figures sit at 89 to 92 per cent of the 400 GB/s per-node NIC ceiling; Microsoft expected about 330 GB/s by default and about 360 GB/s with improvements ([1150, Affaticati et al., 2025](29_references.md#source-1150)). A hierarchical cross-check, each of eight GPUs all-reducing 17.5 GB over a 50 GB/s NIC across 128 nodes, gives 2 × (127/128) × 17.5 / 50 = 0.69 s, 12 per cent below 0.79 s.

A buyer can state before purchase what a collective should cost on the contracted fabric and test the claim after delivery, as the practical guide does.

## Measured utilisation bounds useful cluster size (proposition 4)

MFU (Chapter 2) is the fraction of the accelerator's peak arithmetic rate spent on the model's own operations; denominators and the treatment of recomputation differ between papers. Table 11.5 collects the reports found. I grade builder-reported results E4 even when the paper is peer reviewed: peer review makes the text E2 for what was done, but a figure on the builder's own system that nobody else reproduced is a vendor-reported result, and I use the stricter grade throughout.

**Table 11.5: Utilisation in published training reports.**

| Report | Scale | Figure | Grade, source | Limitation |
|---|---|---|---|---|
| PaLM 540B (2022) | 6,144 TPU v4 chips, two pods | 46.2% MFU, 57.8% hardware FLOPs utilisation; two pods gave 1.95 times one pod | E4 ([1162, Chowdhery et al., 2022](29_references.md#source-1162)) | Builder-reported; hardware utilisation includes recomputation |
| Megatron-LM (2021) | 3,072 A100 GPUs | 52% of peak, 163 of 312 teraFLOP/s per GPU | E4 ([1132, Narayanan et al., 2021](29_references.md#source-1132)) | NVIDIA authors on NVIDIA's own cluster; iteration throughput, not a full run |
| MegaScale (2024) | 12,288 GPUs | 55.2% MFU, against 41.2% for Megatron-LM at the same count | E4 ([1165, Jiang et al., 2024](29_references.md#source-1165)) | The baseline was run by the MegaScale authors; fabric transport not stated in the text read |
| Llama 3 405B (2024) | 8,192 and 16,384 H100 GPUs | 43%, 41% and 38% BF16 MFU (the last with 131,072-token sequences) | E4 ([1123, Grattafiori et al., 2024](29_references.md#source-1123)) | Does not separate network from other causes |
| DeepSeek-V3 (technical report, 2025) | 2,048 H800 GPUs | No MFU reported; 2.788 million GPU-hours | E4 ([1133, DeepSeek-AI, 2025](29_references.md#source-1133)) | Export-market part with reduced NVLink |
| MLPerf Training v6.1 (16 November 2026) | Largest system 10,240 accelerators | Time to train, not utilisation | E1 ([1167, MLCommons, 2026](29_references.md#source-1167)) | Fabric of that system not stated in the sources read |

The rows are not comparable. Models, hardware generations, sequence lengths, parallelism and definitions differ, and the PaLM table that sets its 46.2 per cent against 21.3 to 32.5 per cent for earlier models was compiled by the PaLM team ([1162, Chowdhery et al., 2022](29_references.md#source-1162)). What the table supports is narrower: builder reports at thousands of accelerators reach 38 to 55 per cent, and none decomposes the remainder.

Llama 3 gives the most detail. Utilisation fell from 43 to 41 per cent when the GPU count doubled from 8,192 to 16,384 at a constant global batch, and Meta attributes the drop to the smaller batch per data-parallel group, not to the network ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). The Megatron-LM authors warn that slower inter-node interconnects or more communication-intensive partitioning would hinder scaling ([1132, Narayanan et al., 2021](29_references.md#source-1132)). The fabric limits the choice of partitioning, and careful partitioning keeps the fabric off the critical path.

The larger limit in the Llama 3 evidence is failure. In a 54-day snapshot on 16K H100 GPUs there were 466 job interruptions, 47 planned and 419 unexpected, and about 78 per cent of the unexpected ones were attributed to confirmed or suspected hardware ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). Table 5 of the report counts 148 faulty GPUs, 72 GPU HBM3 faults, 54 software bugs, 35 switch or cable faults, 32 host maintenance events, 7 NIC faults and 7 NCCL watchdog timeouts, among other rows. Switch, cable and NIC together are 42 of 419, 10.0 per cent. One GPU failure may force a restart of the whole synchronous job, and Meta reports more than 90 per cent effective training time ([1123, Grattafiori et al., 2024](29_references.md#source-1123)).

The table has an inconsistency that I flag and do not repair. The text gives GPU issues as 58.7 per cent of unexpected interruptions; the faulty-GPU row prints 148 and 30.1 per cent, but 148 of 419 is 35.3 per cent, the counts of all GPU rows sum to 268 (64.0 per cent), and the printed percentages sum to 58.7. One figure is a misprint; I use counts, and the network share of about a tenth does not depend on which is right.

Two derived numbers show what failure does to cluster size. At 419 unexpected interruptions in 54 days the job was interrupted about 7.8 times a day, once every 3.1 hours (my arithmetic; one snapshot, one operator). If 90 per cent effective time is to hold and all lost time is charged to interruptions, each has a budget of about 19 minutes for detection, restart and re-done work. MegaScale reports a run on more than 10,000 GPUs repaired and restarted more than 100 times, with over 90 per cent effective time ([1165, Jiang et al., 2024](29_references.md#source-1165)), and Meta notes that a single straggler can slow thousands of GPUs ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). In these reports the bound on useful cluster size is a per-component failure rate multiplied up by a synchronous restart, with the network a minor term. That is a finding about this run and operator; Alibaba's statistics below show that the network share depends on design.

## Topology, congestion and failure (proposition 5)

Table 11.6 records the scale-out hardware. Figures are specifications (E3) unless stated.

**Table 11.6: Scale-out and Ethernet record.**

| Item | Date | Figure | Grade, source | Limitation |
|---|---|---|---|---|
| ConnectX-7 NIC | Datasheet 2021 | Up to 400 Gb/s on PCIe Gen5 x16 or x32 | E3 ([1142, NVIDIA, 2021](29_references.md#source-1142)) | One 400G port saturates a x16 slot (derived) |
| ConnectX-8 and ConnectX-9 | 2026 product page | Up to 800 Gb/s and up to 1.6 Tb/s | E3 ([1141, NVIDIA, n.d.](29_references.md#source-1141)) | ConnectX-9 availability not verified |
| Broadcom Tomahawk 5 | 15 March 2023 | 51.2 Tb/s switching capacity | E3 ([1148, Broadcom, 2023](29_references.md#source-1148)) | Press release; comparative claim |
| NVIDIA Spectrum SN5600 | Datasheet, undated | 64 ports of 800 GbE, 51.2 Tb/s | E3 ([1143, NVIDIA, n.d.](29_references.md#source-1143)) | "Bidirectional" wording ambiguous; 64 × 800 Gb/s is 51.2 Tb/s per direction |
| NVIDIA Quantum-X800 Q3400 | 2026 datasheet | 144 ports of 800 Gb/s, 115.2 Tb/s; two tiers support over 10,000 hosts | E3 ([1140, NVIDIA, 2026](29_references.md#source-1140)) | Two tiers of 144 ports at full bisection give 144 × 72 = 10,368 hosts (derived) |
| Broadcom Tomahawk 6 | Production volume 12 March 2026 | 102.4 Tb/s class; 128K-accelerator two-tier network claimed | E3 ([1147, Broadcom, 2026](29_references.md#source-1147)) | Topology capacity, not a deployment |
| Broadcom Jericho4 | 4 August 2025, sampling | Designed to join over a million accelerators across sites; RoCE over 100 km or more | E3 ([1149, Broadcom, 2025](29_references.md#source-1149)) | Design target; no deployment verified |
| IEEE 802.3df | Approved 16 February 2024 | 400 Gb/s and 800 Gb/s Ethernet | E2 ([1179, IEEE, 2024](29_references.md#source-1179)) | |

Topology determines how the blocks are joined. Table 11.7 states what each design is, where it wins and where it fails, from the sources read.

**Table 11.7: Topologies in the evidence.**

| Topology | What it is | Where it wins | Where it fails or costs | Evidence |
|---|---|---|---|---|
| Fat tree (Clos) | Layers of switches; a k-port design supports k³/4 hosts | Full bisection bandwidth on commodity switches: k = 64 gives 65,536 hosts | A conventional tree of high-end switches may reach only 50% of edge bandwidth; many switches and cables | ([1135, Al-Fares et al., 2008](29_references.md#source-1135)) |
| Fat tree with oversubscription | Meta's 24K-GPU Clos: pods of 3,072 GPUs, eight pods, 1:7 at aggregation | Full bisection within a pod; carried a 16K-GPU run at 38 to 43% MFU | Cross-pod traffic is limited by design, so the scheduler must be topology-aware | ([1123, Grattafiori et al., 2024](29_references.md#source-1123)) |
| Rail-optimised fat tree | Each GPU's NIC attaches to a switch for that GPU's position in the node; DGX SuperPOD uses eight NDR400 links per system | Traffic between same-index GPUs of different nodes stays on one rail (the book's description; DeepSeek-V3 routes tokens this way) | Placement must respect the rails (the book's reading); HPN uses it with dual top-of-rack switches | ([1145, NVIDIA, n.d.](29_references.md#source-1145)) ([1128, Qian et al., 2024](29_references.md#source-1128)) |
| Dragonfly | Groups of high-radix routers act as one virtual router; a minimal path crosses at most one global channel | In a 2008 cost model, 20% cheaper than a flattened butterfly and 52% cheaper than a folded Clos at 16K nodes or more | Needs adaptive routing; the cost model is cable-dominated and not an AI measurement | ([1134, Kim et al., 2008](29_references.md#source-1134)); used by JUPITER and LEONARDO ([1186, Forschungszentrum Jülich, 2026](29_references.md#source-1186)) ([1190, CINECA, n.d.](29_references.md#source-1190)) |
| 3D torus with optical circuit switches | 4×4×4 blocks joined into a torus by reconfigurable optics | Routes around failures; a 64-chip rack is usable on installation; torus shape tuned per job | Scale-up only and Google-specific; the evidence shows no Ethernet equivalent | ([1115, Jouppi et al., 2023](29_references.md#source-1115)) |

What the optical circuit switches bought Google: under 5 per cent of system cost and under 3 per cent of power for the optical fabric, availability by routing around failed hosts, installation in 64-chip blocks where TPU v3 was unusable until all 1,024 chips and cables were in place, and a hybrid InfiniBand alternative for 4,096 chips that would have needed 568 InfiniBand switches against 48 optical circuit switches ([1115, Jouppi et al., 2023](29_references.md#source-1115)). These are the builder's figures (E4), compared with an A100-era InfiniBand design.

Congestion and load balancing decide the tail, and two operators report it in similar terms. Meta's SIGCOMM paper finds that default equal-cost multi-path routing (ECMP) performed poorly for training traffic because of low flow entropy: a simulation of 1,000 flows on 16 links gave a most-loaded to mean ratio above 1.2, and the paper says reality is worse ([1127, Gangidi et al., 2024](29_references.md#source-1127)). Enhanced ECMP, which also hashes on the destination queue pair, improved all-reduce by up to 40 per cent; centralised traffic engineering beat it by 5 to 10 per cent at a fixed 128-node scale, and enhanced ECMP can outperform it when failures leave less than 1:1 capacity ([1127, Gangidi et al., 2024](29_references.md#source-1127)). Tuning the congestion control DCQCN for all-to-all on 128 GPUs gained at best about 3 per cent while pause-frame counts rose two to three times, and Meta proceeded at 400G without it ([1127, Gangidi et al., 2024](29_references.md#source-1127)). In the Llama 3 cluster the collective library opens 16 flows between two GPUs and deep-buffer spine switches absorb transient congestion ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). Alibaba observes that LLM training produces a few periodic, bursty flows per host, for example at 400 Gbps, which makes ECMP prone to hash polarisation. Its HPN design, a two-tier dual-plane network joining 15K GPUs per pod on 51.2 Tbps switch chips, is reported to raise training throughput by 14.9 per cent against its traditional data-centre network and all-reduce by up to 59.3 per cent on 448 GPUs ([1128, Qian et al., 2024](29_references.md#source-1128)). These are operator comparisons against their own earlier designs (E4). The common finding is that the remedy was routing, flow count and topology, not faster links. The Ultra Ethernet specification sprays packets across many paths, which causes reordering that complicates loss detection ([1136, Ultra Ethernet Consortium, 2026](29_references.md#source-1136)); I found no measurement of its effect.

Failure rates depend on design as well as on the operator. Alibaba reports that 0.057 per cent of NIC-to-switch links fail each month and about 0.051 per cent of top-of-rack switches have critical errors; a single job met one to two crashes a month on its earlier single-switch access design, and 5K to 60K link flaps occurred each day across the fleet ([1128, Qian et al., 2024](29_references.md#source-1128)). HPN's dual top-of-rack access had run for over eight months with no switch-related single-node failure (E4). Meta's 42 of 419 and Alibaba's link rates measure different things, a job's interruptions and a fleet's link faults, and I do not combine them. Both point to a fabric decision: a single access switch or link can stop a synchronous job.

## The counter-position: Ethernet will make proprietary fabrics obsolete (proposition 6)

The view has five supports.

1. **Scale-out parity.** Meta's Llama 3 405B ran on a RoCE fabric of Arista 7800 and Minipack2 switches, smaller Llama 3 models ran on Quantum-2 InfiniBand, and Meta states that it tuned both, with 400 Gbps GPU interconnects, to equivalent performance ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). The 405B run reached 38 to 43 per cent MFU, within the range of Table 11.5. In the audited MLPerf Training v6.1 round, submitters report training over RoCE-based Ethernet: CoreWeave's Vera Rubin racks over Spectrum-X, Crusoe on 128 MI355X GPUs and Google on 256 GB300 GPUs ([1168, MLCommons, 2026](29_references.md#source-1168)).
2. **A maturing standard.** The Ultra Ethernet Consortium published Specification 1.0 on 11 June 2025 ([1138, Linux Foundation, 2025](29_references.md#source-1138)). Version 1.1 followed on 12 October 2026 after 1.0.1, 1.0.2 and 1.0.3, so the specification was revised four times in 16 months, and 1.1 defines four transport profiles including a new Unified Local profile for scale-up ([1137, Ultra Ethernet Consortium, 2026](29_references.md#source-1137)) ([1136, Ultra Ethernet Consortium, 2026](29_references.md#source-1136)). It does not require changes to the network layer or to the Ethernet physical and link layers ([1136, Ultra Ethernet Consortium, 2026](29_references.md#source-1136)).
3. **Silicon.** Broadcom's Tomahawk 6 at 102.4 Tb/s entered production volume on 12 March 2026 ([1147, Broadcom, 2026](29_references.md#source-1147)), and its press release of 15 July 2025 describes Tomahawk Ultra as shipping, with 250 ns switch latency and sub-400 ns accelerator-to-accelerator latency; these are vendor claims (E4), and I found no named deployment ([1121, Broadcom, 2025](29_references.md#source-1121)).
4. **Operator demand.** The OCP ESUN requirements specification of 9 February 2026, written by Meta and Microsoft, asks for smaller headers and lossless Ethernet topologies for scale-up ([1122, OCP, 2026](29_references.md#source-1122)). Broadcom argues that open Ethernet can deliver low latency and efficient small-message handling ([1125, Broadcom, n.d.](29_references.md#source-1125)).
5. **Precedent.** Gaudi 3 used 200 GbE ports for both its in-baseboard all-to-all domain and its scale-out ([1120, Intel, 2025](29_references.md#source-1120)), and AMD's Helios runs its scale-up protocol over Ethernet signalling ([1112, AMD, 2026](29_references.md#source-1112)).

The evidence against, or open:

- **Interoperability is thin.** The only independent interoperability result found is the EANTC 2026 test, which covered packet trimming between two vendors, Arista and Keysight, and states that it was not a comprehensive test ([1139, EANTC, 2026](29_references.md#source-1139)). No independent measurement of Ultra Ethernet against RoCEv2 or InfiniBand was found.
- **No latency comparison.** ESUN is a requirements document, not a complete wire protocol ([1122, OCP, 2026](29_references.md#source-1122)). I found no measured latency comparison of NVLink against Ethernet scale-up; every Ethernet latency figure is a vendor claim (E4), and NVLink latency is not stated on any page read.
- **The incumbent licenses, not concedes.** NVLink Fusion lets other silicon join NVIDIA's fabric ([1106, NVIDIA, n.d.](29_references.md#source-1106)). NVIDIA also sells Ethernet, Spectrum-X, and claims 1.6 times the performance of off-the-shelf Ethernet with no method stated ([1144, NVIDIA, 2026](29_references.md#source-1144)). "Ethernet" and "non-proprietary" are different properties.
- **The claim is contested.** A Broadcom executive is reported as saying that UALink is not going anywhere ([1119, Mann, 2025](29_references.md#source-1119)), while the UALink Consortium reports more than 115 members ([1110, UALink Consortium, 2025](29_references.md#source-1110)). Both are competitive claims, not measurements.
- **No verified scale-up Ethernet system.** The Llama 3 evidence is for scale-out, with NVLink inside the 8-GPU server ([1123, Grattafiori et al., 2024](29_references.md#source-1123)), and I could not establish which fabric carried the largest MLPerf run.

By label, with the basis named:

- Ethernet carries scale-out for a frontier training run: *observable*, from the Llama 3 report, with the limits that it is one operator, one workload, and no like-for-like comparison with InfiniBand, because the model sizes differ between the two fabrics.
- Ethernet specifications reach scale-up: *observable*, since Ultra Ethernet 1.1 defines the Unified Local profile and ESUN 1.0 is in effect; both are documents.
- Ethernet displaces proprietary scale-up fabrics: *speculation*, since the evidence holds no scale-up product on these specifications and no independent result. The UALink Consortium's own pattern of products 1 to 2 years after a specification is *expected* on its authority and has not yet produced a product. The book's own judgement is in the Summary.

## Optics set the next limit (proposition 7)

The optics evidence is dominated by vendors, and I say so for each item.

**Copper reach.** Scale-up domains in racks use copper. NVIDIA states that GB200 NVL72 joins its GPUs with a copper cable cartridge "for operational simplicity" ([1185, NVIDIA, 2024](29_references.md#source-1185)), and SemiAnalysis reports Jensen Huang's explanation at GTC 2024 that optics for the NVLink spine would have needed 20 kW of transceivers and retimers alone (E5, from a keynote I did not read) ([1184, SemiAnalysis, 2024](29_references.md#source-1184)). The UALink 1.0 specification is copper with a reach of a few metres without a repeater, and optics are scoped for UALink 3.0 ([1109, UALink Consortium, n.d.](29_references.md#source-1109)) ([1157, UALink Consortium, 2026](29_references.md#source-1157)). The scoping is *observable*; any date for a finished specification or product is *speculation*, because the post gives no timeline. Alibaba's AL144 plan uses copper in the rack and optics across racks ([1111, UALink Consortium, 2026](29_references.md#source-1111)), and Broadcom writes that past a single rack alternatives to copper are needed ([1125, Broadcom, n.d.](29_references.md#source-1125)). No vendor states a copper reach in metres in the sources read, so the claim that reach limits the domain to a rack rests on analyst and vendor statements, and I label it as such.

**Standards and pluggables.** IEEE 802.3df, 400 and 800 Gb/s Ethernet, was approved on 16 February 2024 ([1179, IEEE, 2024](29_references.md#source-1179)). The P802.3dj project has objectives for 1.6 Tb/s over eight lanes, including twinaxial copper to at least 1.0 m and single-mode fibre to at least 500 m and 2 km ([1180, IEEE, 2024](29_references.md#source-1180)). The second recirculation ballot closed on 15 August 2026 with 86 per cent approval against 75 per cent required; I found no notice of final approval, so I do not call 802.3dj published ([1181, IEEE, 2026](29_references.md#source-1181)). Approval is *expected* on that ballot. Linear pluggable optics remove the digital signal processing function from the module ([1182, LPO MSA, 2024](29_references.md#source-1182)).

**Co-packaged optics (CPO).** NVIDIA announced Quantum-X Photonics (144 ports of 800 Gb/s) and Spectrum-X Photonics (128 ports for 100 Tb/s or 512 ports for 400 Tb/s) on 18 March 2025, claiming 3.5 times the power efficiency, 63 times the signal integrity and 10 times the resilience of traditional methods ([1170, NVIDIA, 2025](29_references.md#source-1170)). The claims drift between NVIDIA's own pages: 64 times the signal integrity in August 2025 ([1171, NVIDIA, 2025](29_references.md#source-1171)); 5 times lower power per 1.6 Tb/s port in January 2026, without explaining the change from 3.5 times ([1172, NVIDIA, 2026](29_references.md#source-1172)). Availability moved from "later this year" 2025 ([1170, NVIDIA, 2025](29_references.md#source-1170)) to "early 2026" for Quantum-X ([1171, NVIDIA, 2025](29_references.md#source-1171)), and Spectrum-X is listed for the second half of 2026 ([1173, NVIDIA, n.d.](29_references.md#source-1173)). Trade press reports full production in August 2026 ([1174, Beeler, 2026](29_references.md#source-1174)), and TechTarget reports on 17 November 2026 that Lambda deployed NVIDIA CPO in a cluster of more than 10,000 Blackwell Ultra GPUs ([1175, TechTarget, 2026](29_references.md#source-1175)). All of this is E4 or E5. Broadcom reports one million cumulative 400G-equivalent port device hours of flap-free operation at Meta, in a high-temperature laboratory characterisation with sample size and baseline undisclosed ([1176, Broadcom, 2025](29_references.md#source-1176)); trade press quotes the unit as plain "device hours" ([1177, The Next Platform, 2025](29_references.md#source-1177)), which is not the same unit.

**What is not known.** There is no independent figure for the share of a GPU cluster's power that goes to optics. The only figure found is NVIDIA's Ian Buck saying that pluggable optics consume 10 per cent of total GPU compute power, which IEEE Spectrum's editor turns into 40 MW for a 400,000-GPU facility ([1178, Moore, 2025](29_references.md#source-1178)); that is a vendor executive's remark reported by the press (E5). There is no public failure rate for optical modules: MegaScale traced link flapping to link quality between NIC, active optical cable and switch without giving a rate ([1165, Jiang et al., 2024](29_references.md#source-1165)), and Llama 3 counts 35 switch or cable and 7 NIC interruptions in 54 days, not optics-specific ([1123, Grattafiori et al., 2024](29_references.md#source-1123)). There is no copper reach in metres and no field failure rate for CPO. Serviceability is open: light sources are field-replaceable, but the optical engines sit in the switch package, and NVIDIA did not detail how a failed one would be repaired ([1175, TechTarget, 2026](29_references.md#source-1175)).

## Europe and the dependency in the fabric (proposition 8)

The European evidence is mostly about which fabric the public systems run.

- **JUPITER** at Jülich, provided by a consortium of ParTec and Eviden, runs on an NVIDIA Mellanox InfiniBand NDR fabric in a DragonFly+ topology ([1186, Forschungszentrum Jülich, 2026](29_references.md#source-1186)).
- **LEONARDO** at CINECA runs its Booster on InfiniBand HDR in a Dragonfly+ topology ([1190, CINECA, n.d.](29_references.md#source-1190)).
- **LUMI** uses HPE Slingshot 11 ([1189, LUMI, n.d.](29_references.md#source-1189)); HPE is a US company. The announced LUMI-AI, *expected* in the second half of 2027 on the operator's schedule, is a Bull system whose network "complements the BXI interconnect by Bull", with Nokia providing networking expertise ([1188, CSC / LUMI, n.d.](29_references.md#source-1188)).
- **Alice Recoque**, whose contract EuroHPC signed on 18 November 2025, uses a Bull BXI v3 interconnect with endpoint speeds of 400 Gb/s for CPUs and 800 Gb/s for GPUs; the contract provides for installation to start in 2026, which the evidence does not confirm, and the total budget is EUR 354.8 million with 50 per cent EuroHPC funding ([1187, EuroHPC JU, 2025](29_references.md#source-1187)).
- **The AI factories.** EuroHPC lists 19 AI Factories and 13 antennas ([1198, EuroHPC JU, n.d.](29_references.md#source-1198)). NVIDIA states that its infrastructure powers over 90 per cent of Europe's AI-factory build-out (a vendor claim without denominator) and names Quantum-X800 InfiniBand for the Barcelona expansion of MareNostrum 5, IT4LIA and HLRS HammerHAI ([1197, NVIDIA, 2026](29_references.md#source-1197)).

Bull's BXI is the only European product-level interconnect in the evidence. Bull describes BXI V3 as a fully European technology ([1191, Bull, n.d.](29_references.md#source-1191)); the NET4EXA project, whose authors include Eviden, CEA and CINECA, states that the interconnect field is dominated by US actors, and that BXIv3 uses a commercially available switch chip from a third party with Bull-specified IP and an FPGA-based NIC, with an ASIC NIC and full Ultra Ethernet compatibility left to BXIv4 ([1192, Martinelli et al., 2026](29_references.md#source-1192)). I found no European scale-up fabric of the NVLink or UALink class; absence in the sources searched is not proof of absence.

Optics give a partial counterweight. Nokia announced the closing of its Infinera acquisition (the date, 28 February 2025, is read from the address of the release) ([1194, Nokia, 2025](29_references.md#source-1194)), and NVIDIA announced a USD 1 billion investment in Nokia on 28 October 2025, with the companies to "explore" Nokia's optical technologies ([1195, Nokia, 2025](29_references.md#source-1195)). STMicroelectronics reports its PIC100 silicon photonics in high-volume 300 mm production for hyperscalers (E4) ([1196, STMicroelectronics, 2026](29_references.md#source-1196)). None of the five companies that trade press names in NVIDIA's CPO supply chain (TSMC, SPIL, Lumentum, TFC Communication and Foxconn) is European ([1174, Beeler, 2026](29_references.md#source-1174)). The Chips Act, Regulation (EU) 2023/1781, mentions integrated photonics in Annex I and lists silicon photonics among pilot-line functionalities; its text contains no AI-interconnect measure ([1193, European Union, 2023](29_references.md#source-1193)).

For the buyer, the fabric is a dependency layer in three places. The scale-up fabric comes with the accelerator, and the interconnect is among the items the export-control volume treats as controlled (*AI Export Control*, Chapter 6) ([15, Nordqvist, 2026](29_references.md#source-15)). The scale-out fabric has more than one source, but the European systems named run US-origin silicon, and NET4EXA lists Ethernet among the US-dominated fields. The optics supply chain is global. This is the risk T5 describes, and the sovereignty argument is that of *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)); software lock-in is Chapter 12, and supply chain and controls are Chapter 20.

## From evidence to acceptance

### Practical guide: a fabric acceptance test

**Purpose.** Check before acceptance that the delivered fabric performs at the contracted figures, fails and recovers as specified, and can be serviced. Run it again after any change to cable plant or firmware.

**Roles.** The infrastructure architect owns the test and its thresholds; the network engineer runs it; the supplier's integration engineer attends and signs; the procurement lead holds the acceptance clause; the operations lead owns spares and repair time.

**Steps.**

1. **Fix the contracted figures.** Record per-accelerator scale-up and NIC bandwidth with the direction convention, the scale-up domain size and the topology, from the order and the datasheet. Where vendor documents disagree (Table 11.1), write down which figure the contract uses.
2. **Run all-reduce with NCCL-tests** at several message sizes (small for latency, large for bandwidth) and scales (one node, a rack, the full cluster). Predict each result with the formula of this chapter before the run, then record bus bandwidth against the contracted figure.
3. **Run all-to-all** at the same scales and sizes. It stresses bisection bandwidth and load balancing.
4. **Repeat each run** to report the spread, not only the best result.
5. **Inject failures** during a running job: disable a link, a NIC and a switch port in turn, and record detection time, recovery or restart time, and the bandwidth afterwards.
6. **Test the tail under concurrent jobs.** Run two or more jobs on disjoint nodes of the same fabric and compare each job's bus bandwidth with its isolated result.
7. **Check serviceability.** Time a real swap of an optical module or cable, count spares on site, and record the mean time to repair. For co-packaged optics, record what is field-replaceable and what is not.
8. **Compare with thresholds** (below), decide pass, fail or waiver, and record any waiver as a decision with a named owner.

**Defaults to adapt.** Multi-node all-reduce bus bandwidth at least 85 per cent of the per-node NIC ceiling at large messages; the anchor is the operator-run Azure result of 89 to 92 per cent on a 400 GB/s ceiling ([1150, Affaticati et al., 2025](29_references.md#source-1150)), which is E4 and one vendor stack. All-to-all and in-domain thresholds have no public anchor in the evidence, so use the supplier's own demonstrated figures at the same scale. Spread of repeated runs within 5 per cent. Concurrent-job bus bandwidth at least 90 per cent of isolated. Recovery from a single link failure within 5 minutes where the stack supports it; the arithmetic above bounds this, since at Llama 3's interruption rate 90 per cent effective time leaves about 19 minutes per interruption in total. For spares, Llama 3's 42 switch, cable and NIC interruptions in 54 days on 16,384 GPUs scale linearly to about 2.6 for 1,024 GPUs over the same period (derived; other hardware and fabrics differ). Adapt every default to the contract, the supplier's guarantees and the organisation's risk appetite.

```yaml
# fabric-acceptance: illustrative defaults, adapt to the contract
name: fabric-acceptance
status: illustrative
contracted:
  nic_gbps: 400
  nics_per_node: 8
  scale_up_domain_gpus: 8
  scale_up_gbs_per_gpu: null        # copy from the datasheet, state the direction
  direction_convention: bidirectional
tests:
  allreduce:
    tool: nccl-tests all_reduce_perf
    sizes: [1MiB, 64MiB, 1GiB, 16GiB]
    scales_gpus: [8, 64, 256, full]
    pass: multi-node busbw >= 0.85 * nics_per_node * nic_gbps / 8 at 16GiB
    anchor: source 1150, E4, 89 to 92 percent
  alltoall:
    tool: nccl-tests, all-to-all test
    sizes: [1MiB, 64MiB, 1GiB]
    scales_gpus: [8, 64, 256, full]
    pass: busbw >= 0.80 * supplier demonstrated figure at the same scale
  repeat:
    runs: 5
    pass: spread <= 0.05
  concurrent_jobs:
    jobs: 2
    pass: busbw >= 0.90 * isolated busbw
  failure_injection:
    cases: [link, nic, switch]
    pass: recovery_seconds <= 300
service:
  spares_on_site: [optical_module, cable, nic]
  mttr_measured_by_real_swap: true
definition_of_done:
  - results recorded, signed by supplier and buyer
  - every failed threshold passed on retest or waived by a named decision
  - spares counted and repair time measured
  - this file and the raw results stored in version control
```

**Definition of done.** Every test has run at the stated scales on the delivered cable plant; the results and this file are in version control; each failed threshold has passed on retest or has a waiver with a named owner and a review date; spares are counted and a repair time has been measured on a real swap.

### Across the usage modes

The modes are the demand side; the fabric appears to a buyer only where the buyer chooses the hardware. The table is the book's reading.

| Mode | Where the fabric enters |
|---|---|
| **Mode 0 Ambient AI** | Not at all in a data-centre sense; small models run on devices (Chapter 7). |
| **Mode 1 Conversational assistants** | Provider-run W2 and W3; the fabric shows only in price and latency (Chapter 15). |
| **Mode 2 Embedded workplace assistants** | As for Mode 1. |
| **Mode 3 Agentic work tools** | Longer sessions raise decode volume at the provider; the buyer's lever is the contract. |
| **Mode 4 Built AI applications** | Where the buyer begins to choose: whether the model fits one scale-up domain decides whether a scale-out network is needed at all. |
| **Mode 5 Autonomous production agents** | Sustained volume on fixed estates; availability and the failure domain of the fabric matter as much as bandwidth. |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has modest, mixed demand and no data centre of its own. Its W2 and W3 work at interactive latency fits on a few nodes, so the scale-up domain that matters is that of the node it buys, taken here as one 8-accelerator node, and the scale-out choice is ordinary Ethernet. The fabric question for Nordvik is whether the model and its KV cache fit one domain (Chapters 9 and 14); if so, a scale-out fabric adds cost and a dependency without adding capacity. Its heaviest work uses a national or EuroHPC allocation, where the system fixes the fabric (InfiniBand on JUPITER and LEONARDO, Slingshot on LUMI) and the portability of its code (Chapter 12) is the risk.

```yaml
# TKL-NR-1101: illustrative fabric fragment for Nordvik Region
id: TKL-NR-1101
status: illustrative
workloads: [W2, W3]
scale_up_domain_gpus: 8            # illustrative single node
scale_out: ordinary Ethernet
rule: the model and its KV cache must fit one scale-up domain; otherwise reopen the decision
heavy_work: national or EuroHPC allocation, fabric fixed by the host system
ledger_terms: set in Chapter 25
```

**Hansa Mutual** runs a research cluster for W1, used by actuarial research and Group Quantitative Research, where the fabric matters, and a fixed-size inference estate in German colocation, where each replica sits in one domain. The research cluster takes the acceptance test above, with thresholds agreed with the supplier before purchase. Its third-party risk manager records the scale-up fabric and the scale-out supplier as separate dependencies; a second source for scale-out is decided with Chapters 12 and 20.

```yaml
# TKL-HM-1101: illustrative fabric fragment for Hansa Mutual
id: TKL-HM-1101
status: illustrative
workload: W1 (research cluster)
acceptance: fabric-acceptance (practical guide of Chapter 11)
dependencies:
  scale_up_fabric: bound to the accelerator vendor
  scale_out_fabric: second source to be assessed (Chapters 12 and 20)
inference_estate: one replica per scale-up domain (colocation, Germany)
cluster_size: set in Chapter 25
```

## Summary

This chapter tested **T0** and **T5** through **L3 Interconnect**, **W1 Train** and **W3 Decode**. The interconnect has two tiers, and in the datasheets of the same vendor scale-up bandwidth per accelerator is 6 to 18 times scale-out bandwidth, as peak specifications (E3) with disagreements between vendor documents. The scale-up domain sets which parallelism is affordable: tensor and expert parallelism stay inside it, and data and pipeline parallelism cross the network. For W3 Decode the same logic suggests that batch and expert-parallel limits follow the domain size, an argument supported only by training reports and specifications, because no decode measurement was found. A collective's cost can be predicted from the alpha-beta model and a measured bus bandwidth: a 140 GB all-reduce takes 0.51 s on one NVLink node and 0.79 s across 1,024 GPUs, an upper bound on exposed time and not a step time.

For **T0** the evidence is split. As a design constraint the fabric is supported: it dictates where each parallelism lives, and DeepSeek-V3 gave up 15 per cent of its multiprocessors to hide it. As the binding constraint of a large training cluster it is open, and on the Llama 3 evidence weakened: network faults were 42 of 419 unexpected interruptions, GPU-related causes were the largest class, utilisation fell for batch-size reasons, and no builder report (E4) separates the network from other losses. Two operators addressed the tail of the fabric with routing and topology, not faster links. Ethernet carrying scale-out is *observable* in one operator's report, while Ethernet replacing proprietary scale-up fabrics is *speculation*: the specifications are new, the only independent interoperability test was narrow, and no scale-up product or latency comparison was found. In my judgement a buyer should plan for Ethernet at scale-out and for the accelerator vendor's fabric at scale-up over the planning horizon of this book, and reopen the choice when a UALink or Ultra Ethernet scale-up product has independent measurements.

For **T5** the evidence supports the thesis. No European scale-up fabric was found; Bull's BXI is the only European product-level interconnect, with a third-party switch chip and an FPGA NIC in its third version, and the European systems named run NVIDIA InfiniBand or HPE Slingshot. The optics evidence is mostly from vendors (E4 and E5): there is no independent figure for optics power, no public failure rate, no verified copper reach in metres, and the final approval of IEEE 802.3dj is unconfirmed. What stays open is how much of the lost utilisation in large clusters is the network at all; the acceptance test lets a buyer measure it on a delivered cluster. Chapter 12 turns from the fabric to the systems and software that sit on it.

## Sources

1. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture. ([3, Nordqvist, 2026](29_references.md#source-3))
2. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture. ([15, Nordqvist, 2026](29_references.md#source-15))
3. **NVIDIA (n.d.).** *NVIDIA GB200 NVL72.* NVIDIA. ([1101, NVIDIA, n.d.](29_references.md#source-1101))
4. **NVIDIA (n.d.).** *NVIDIA NVLink and NVLink Switch.* NVIDIA. ([1102, NVIDIA, n.d.](29_references.md#source-1102))
5. **NVIDIA (n.d.).** *NVIDIA Vera Rubin NVL72.* NVIDIA. ([1105, NVIDIA, n.d.](29_references.md#source-1105))
6. **NVIDIA (n.d.).** *NVIDIA NVLink Fusion.* NVIDIA. ([1106, NVIDIA, n.d.](29_references.md#source-1106))
7. **UALink Consortium (n.d.).** *Specifications.* UALink Consortium. ([1108, UALink Consortium, n.d.](29_references.md#source-1108))
8. **UALink Consortium (n.d.).** *Frequently Asked Questions.* UALink Consortium. ([1109, UALink Consortium, n.d.](29_references.md#source-1109))
9. **UALink Consortium (2025).** *UALink Consortium in 2025: A Year of Breakthrough Innovation and Industry Momentum* (blog post, 17 December 2025). UALink Consortium. ([1110, UALink Consortium, 2025](29_references.md#source-1110))
10. **UALink Consortium (2026).** *Alibaba's Panjiu AL144: Advancing Open AI Scale-Up with UALink* (blog post, 29 October 2026). UALink Consortium. ([1111, UALink Consortium, 2026](29_references.md#source-1111))
11. **AMD (2026).** *Introducing AMD CDNA 5 Architecture: Enabling the Future of Frontier AI With the AMD Helios Rackscale Solution* (white paper). Advanced Micro Devices. ([1112, AMD, 2026](29_references.md#source-1112))
12. **AMD (2025).** *AMD Instinct MI300X Data Sheet.* Advanced Micro Devices. ([1113, AMD, 2025](29_references.md#source-1113))
13. **AMD (2026).** *AMD Instinct MI355X GPU Brochure.* Advanced Micro Devices. ([1114, AMD, 2026](29_references.md#source-1114))
14. **Jouppi et al. (2023).** *TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings.* Proceedings of the 50th Annual International Symposium on Computer Architecture (ISCA '23), doi:10.1145/3579371.3589350; arXiv:2304.01433. ([1115, Jouppi et al., 2023](29_references.md#source-1115))
15. **Google Cloud (2026).** *TPU7x (Ironwood)* (Cloud TPU documentation, last updated 2026-12-02). Google Cloud. ([1117, Google Cloud, 2026](29_references.md#source-1117))
16. **AWS (n.d.).** *Amazon EC2 Trn3 UltraServers.* Amazon Web Services. ([1118, AWS, n.d.](29_references.md#source-1118))
17. **Mann (2025).** *With Tomahawk Ultra, Broadcom asks who needs UALink when there's Ethernet?* The Register, 15 July 2025. ([1119, Mann, 2025](29_references.md#source-1119))
18. **Intel (2025).** *Intel Gaudi 3 AI Accelerator* (technical paper, March 2025, V1 Rev. 2). Intel. ([1120, Intel, 2025](29_references.md#source-1120))
19. **Broadcom (2025).** *Broadcom Ships Tomahawk Ultra: Reimagining the Ethernet Switch for HPC and AI Scale-up* (press release, 15 July 2025). Broadcom. ([1121, Broadcom, 2025](29_references.md#source-1121))
20. **OCP (2026).** *OCP ESUN: Network Operator Requirements, Base Specification 1.0* (effective 9 February 2026). Open Compute Project Foundation. ([1122, OCP, 2026](29_references.md#source-1122))
21. **Grattafiori et al. (2024).** *The Llama 3 Herd of Models* (arXiv:2407.21783, v3). arXiv. ([1123, Grattafiori et al., 2024](29_references.md#source-1123))
22. **NVIDIA (n.d.).** *NVIDIA DGX GB200.* NVIDIA. ([1124, NVIDIA, n.d.](29_references.md#source-1124))
23. **Broadcom (n.d.).** *The Future of AI Infrastructure: Why Ethernet and Optical Connectivity Are Redefining Scale-Up Networks* (article by A. Khamisy). Broadcom. ([1125, Broadcom, n.d.](29_references.md#source-1125))
24. **Gangidi et al. (2024).** *RDMA over Ethernet for Distributed AI Training at Meta Scale.* ACM SIGCOMM '24, 4-8 August 2024, Sydney. DOI 10.1145/3651890.3672233. ([1127, Gangidi et al., 2024](29_references.md#source-1127))
25. **Qian et al. (2024).** *Alibaba HPN: A Data Center Network for Large Language Model Training.* ACM SIGCOMM '24, 4-8 August 2024, Sydney. ([1128, Qian et al., 2024](29_references.md#source-1128))
26. **Thakur, Rabenseifner & Gropp (2005).** *Optimization of Collective Communication Operations in MPICH.* International Journal of High Performance Computing Applications 19(1): 49-66. ([1129, Thakur et al., 2005](29_references.md#source-1129))
27. **Patarasuk & Yuan (2009).** *Bandwidth optimal all-reduce algorithms for clusters of workstations.* Journal of Parallel and Distributed Computing 69(2): 117-124. ([1130, Patarasuk & Yuan, 2009](29_references.md#source-1130))
28. **NVIDIA (n.d.).** *NCCL Tests: Performance (algorithm bandwidth and bus bandwidth).* NVIDIA/nccl-tests, doc/PERFORMANCE.md. ([1131, NVIDIA, n.d.](29_references.md#source-1131))
29. **Narayanan et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* SC '21 (arXiv:2104.04473v5). ([1132, Narayanan et al., 2021](29_references.md#source-1132))
30. **DeepSeek-AI (2025).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437v2 (technical report, preprint). ([1133, DeepSeek-AI, 2025](29_references.md#source-1133))
31. **Kim et al. (2008).** *Technology-Driven, Highly-Scalable Dragonfly Topology.* 35th International Symposium on Computer Architecture (ISCA 2008). ([1134, Kim et al., 2008](29_references.md#source-1134))
32. **Al-Fares et al. (2008).** *A Scalable, Commodity Data Center Network Architecture.* ACM SIGCOMM '08, 17-22 August 2008, Seattle. ([1135, Al-Fares et al., 2008](29_references.md#source-1135))
33. **Ultra Ethernet Consortium (2026).** *Ultra Ethernet Specification, version 1.1 (released 12 October 2026).* ([1136, Ultra Ethernet Consortium, 2026](29_references.md#source-1136))
34. **Ultra Ethernet Consortium (2026).** *Ultra Ethernet Specification 1.1 Release Notes (with document version history).* ([1137, Ultra Ethernet Consortium, 2026](29_references.md#source-1137))
35. **Linux Foundation (2025).** *UEC Launches Spec 1.0 Transforming Ethernet for AI and HPC at Scale (press release, 11 June 2025).* ([1138, Linux Foundation, 2025](29_references.md#source-1138))
36. **EANTC (2026).** *EANTC Transport & Cloud Networks Interop Test Report 2026: Ultra Ethernet Consortium (UEC).* ([1139, EANTC, 2026](29_references.md#source-1139))
37. **NVIDIA (2026).** *NVIDIA Quantum-X800 InfiniBand Switches: Datasheet.* ([1140, NVIDIA, 2026](29_references.md#source-1140))
38. **NVIDIA (n.d.).** *NVIDIA ConnectX InfiniBand Adapters (product page: ConnectX-7, ConnectX-8, ConnectX-9).* ([1141, NVIDIA, n.d.](29_references.md#source-1141))
39. **NVIDIA (2021).** *NVIDIA ConnectX-7 400G Ethernet: Datasheet.* ([1142, NVIDIA, 2021](29_references.md#source-1142))
40. **NVIDIA (n.d.).** *NVIDIA Spectrum SN5000 Series Ethernet Switches: Datasheet.* ([1143, NVIDIA, n.d.](29_references.md#source-1143))
41. **NVIDIA (2026).** *NVIDIA Spectrum-X Ethernet (product page).* ([1144, NVIDIA, 2026](29_references.md#source-1144))
42. **NVIDIA (n.d.).** *Key Components of the DGX SuperPOD (reference architecture, DGX H100).* ([1145, NVIDIA, n.d.](29_references.md#source-1145))
43. **Broadcom (2026).** *Broadcom Now Shipping World's First 102.4 Tbps Switch in Production Volume (press release, 12 March 2026).* ([1147, Broadcom, 2026](29_references.md#source-1147))
44. **Broadcom (2023).** *Broadcom Ships Tomahawk 5 (press release, 15 March 2023).* ([1148, Broadcom, 2023](29_references.md#source-1148))
45. **Broadcom (2025).** *Broadcom Ships Jericho4 (press release, 4 August 2025).* ([1149, Broadcom, 2025](29_references.md#source-1149))
46. **Affaticati et al. (2025).** *Performance at Scale: The Role of Interconnects in Azure HPC & AI Infrastructure.* Microsoft Tech Community, Azure HPC blog, 25 June 2025. ([1150, Affaticati et al., 2025](29_references.md#source-1150))
47. **NVIDIA (2022).** *NVIDIA Hopper Architecture In-Depth.* NVIDIA Technical Blog, 22 March 2022. ([1151, NVIDIA, 2022](29_references.md#source-1151))
48. **NVIDIA (n.d.).** *Overview of NCCL, NCCL 2.32.3 documentation.* ([1153, NVIDIA, n.d.](29_references.md#source-1153))
49. **AMD (2026).** *Resilient Scale-Up Networking Built for Production AI* (blog post, 23 July 2026). Advanced Micro Devices. ([1155, AMD, 2026](29_references.md#source-1155))
50. **UALink Consortium (2026).** *From Specification to Silicon: See UALink in Action at AI Infra Summit* (blog post, 31 August 2026). UALink Consortium. ([1156, UALink Consortium, 2026](29_references.md#source-1156))
51. **UALink Consortium (2026).** *What's Next for UALink: 400G Data-Rate, Optical Interconnects, End-to-End Resiliency and Richer Management Features* (blog post, 2 September 2026). UALink Consortium. ([1157, UALink Consortium, 2026](29_references.md#source-1157))
52. **AWS (n.d.).** *Trainium3 Architecture* (AWS Neuron documentation). Amazon Web Services. ([1158, AWS, n.d.](29_references.md#source-1158))
53. **Chowdhery et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 v5, 5 October 2022; published in Journal of Machine Learning Research 24(240):1-113, 2023. ([1162, Chowdhery et al., 2022](29_references.md#source-1162))
54. **Jiang et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs.* 21st USENIX Symposium on Networked Systems Design and Implementation (NSDI 24), Santa Clara, April 2024, pp. 745-760 (text read as arXiv:2402.15627 v1). ([1165, Jiang et al., 2024](29_references.md#source-1165))
55. **MLCommons (2026).** *MLCommons Releases MLPerf Training v6.1 Results, Spotlighting Recent Advances in AI Training* (16 November 2026). ([1167, MLCommons, 2026](29_references.md#source-1167))
56. **MLCommons (2026).** *Supplemental Results Discussion for MLPerf Training v6.1* (submitter statements; "do not reflect the opinions or views of MLCommons"). ([1168, MLCommons, 2026](29_references.md#source-1168))
57. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1.* NVIDIA Technical Blog, 16 November 2026. ([1169, NVIDIA, 2026](29_references.md#source-1169))
58. **NVIDIA (2025).** *NVIDIA Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AI Factories to Millions of GPUs.* Press release, GTC, 18 March 2025. ([1170, NVIDIA, 2025](29_references.md#source-1170))
59. **NVIDIA (2025).** *Scaling AI Factories with Co-Packaged Optics for Better Power Efficiency.* NVIDIA Technical Blog, 18 August 2025. ([1171, NVIDIA, 2025](29_references.md#source-1171))
60. **NVIDIA (2026).** *Scaling Power-Efficient AI Factories with NVIDIA Spectrum-X Ethernet Photonics.* NVIDIA Technical Blog, 6 January 2026. ([1172, NVIDIA, 2026](29_references.md#source-1172))
61. **NVIDIA (n.d.).** *NVIDIA Silicon Photonics* (product page, EU edition, undated). ([1173, NVIDIA, n.d.](29_references.md#source-1173))
62. **Beeler (2026).** *NVIDIA Spectrum-X Ethernet Photonics Enters Full Production with 4x Fewer Lasers and a Five-Vendor CPO Supply Chain.* StorageReview, 15 August 2026. ([1174, Beeler, 2026](29_references.md#source-1174))
63. **TechTarget (2026).** *Lambda puts Nvidia photonics to work in 10,000-GPU AI cluster.* TechTarget News, 17 November 2026. ([1175, TechTarget, 2026](29_references.md#source-1175))
64. **Broadcom (2025).** *Broadcom Showcases Industry-Leading Quality and Reliability of Co-Packaged Optics.* Press release, 1 October 2025 (text read in the Finviz copy of the release). ([1176, Broadcom, 2025](29_references.md#source-1176))
65. **The Next Platform (2025).** *The Third Time Will Be The Charm For Broadcom Switch Co-Packaged Optics.* 17 October 2025. ([1177, The Next Platform, 2025](29_references.md#source-1177))
66. **Moore (2025).** *Co-packaged optics* (IEEE Spectrum, 25 March 2025). ([1178, Moore, 2025](29_references.md#source-1178))
67. **IEEE (2024).** *IEEE P802.3df 400 Gb/s and 800 Gb/s Ethernet Task Force* (task force page: IEEE Std 802.3df-2024 approved 16 February 2024). ([1179, IEEE, 2024](29_references.md#source-1179))
68. **IEEE (2024).** *Adopted IEEE P802.3dj Objectives* (14 March 2024). ([1180, IEEE, 2024](29_references.md#source-1180))
69. **IEEE (2026).** *IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet: 2nd Standards Association recirculation ballot results* (e-mail of 17 August 2026, IEEE 802.3 B400G reflector). ([1181, IEEE, 2026](29_references.md#source-1181))
70. **LPO MSA (n.d.).** *LPO MSA: Linear Pluggable Optics* (overview page, copyright 2024). ([1182, LPO MSA, 2024](29_references.md#source-1182))
71. **SemiAnalysis (2024).** *Nvidia's Optical Boogeyman: NVL72, InfiniBand Scale Out, 800G and 1.6T Ramp.* 25 March 2024 (paywalled in part). ([1184, SemiAnalysis, 2024](29_references.md#source-1184))
72. **NVIDIA (2024).** *NVIDIA GB200 NVL72 Delivers Trillion-Parameter LLM Training and Real-Time Inference.* NVIDIA Technical Blog, 18 March 2024. ([1185, NVIDIA, 2024](29_references.md#source-1185))
73. **Forschungszentrum Jülich, Jülich Supercomputing Centre (2026).** *JUPITER Technical Overview* (last updated 26 June 2026). ([1186, Forschungszentrum Jülich, 2026](29_references.md#source-1186))
74. **EuroHPC JU (2025).** *Contract signed for Alice Recoque, Europe's new exascale supercomputer* (18 November 2025). ([1187, EuroHPC JU, 2025](29_references.md#source-1187))
75. **CSC / LUMI (n.d.).** *LUMI supercomputer and LUMI-AI* (project page). ([1188, CSC / LUMI, n.d.](29_references.md#source-1188))
76. **LUMI (n.d.).** *LUMI documentation: Hardware.* ([1189, LUMI, n.d.](29_references.md#source-1189))
77. **CINECA (n.d.).** *LEONARDO: HPC system.* ([1190, CINECA, n.d.](29_references.md#source-1190))
78. **Bull (n.d.).** *BullSequana Exascale Interconnect (BXI V3).* Product page. ([1191, Bull, n.d.](29_references.md#source-1191))
79. **Martinelli et al. (2026).** *NET4EXA: Pioneering the Future of Interconnects for Supercomputing and AI.* arXiv:2601.19413 v1, 27 January 2026 (preprint). ([1192, Martinelli et al., 2026](29_references.md#source-1192))
80. **European Union (2023).** *Regulation (EU) 2023/1781 of the European Parliament and of the Council of 13 September 2023 establishing a framework of measures for strengthening Europe's semiconductor ecosystem (Chips Act).* OJ L 229, 18.9.2023, p. 1 (read in English from the Publications Office, CELEX 32023R1781). ([1193, European Union, 2023](29_references.md#source-1193))
81. **Nokia (2025).** *Nokia completes acquisition of Infinera to create innovation powerhouse in optical networks, with the scale to power the data center revolution.* Press release (Nokia URL path dated 28 February 2025). ([1194, Nokia, 2025](29_references.md#source-1194))
82. **Nokia (2025).** *NVIDIA and Nokia to pioneer the AI platform for 6G.* Press release, Espoo, 28 October 2025. ([1195, Nokia, 2025](29_references.md#source-1195))
83. **STMicroelectronics (2026).** *STMicroelectronics enters high-volume production of its industry-leading silicon photonics platform to support AI infrastructure demand.* Press release, Geneva, 9 March 2026 (read in the Finviz copy). ([1196, STMicroelectronics, 2026](29_references.md#source-1196))
84. **NVIDIA (2026).** *Europe Unveils a Record 35 New NVIDIA AI Supercomputers.* Press release, 22 June 2026. ([1197, NVIDIA, 2026](29_references.md#source-1197))
85. **EuroHPC JU (n.d.).** *AI Factories.* ([1198, EuroHPC JU, n.d.](29_references.md#source-1198))
