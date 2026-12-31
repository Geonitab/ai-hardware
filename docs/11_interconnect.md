# Interconnect: scale-up, scale-out and the fabric {#interconnect}

A model larger than one chip needs a network, and in practice two, with different physics, owners and bandwidth. This chapter concerns **L3 Interconnect** and two workload classes: **W1 Train**, where the fabric shapes cluster size and utilisation, and, as an argument and not a measurement, **W3 Decode**, where it shapes the expert-parallel layout. It asks which layer is the **binding constraint** past one chip. It tests **T0**, that over the generations the limit moves from L1 Silicon and L2 Memory to the fabric and, at present, to L4 Facility and L5 Energy, only in part: whether the fabric is the binding constraint of leading deployments. For the generations it records that scale-up bandwidth per accelerator in the NVIDIA rows of Table 11.2 rises from 0.9 to 1.8 to 3 TB/s, 3.3 times from H100 to Vera Rubin (peak specifications, E3); the comparison with per-chip arithmetic growth belongs to Chapters 4 to 6 and the present-limit part to Chapters 16 to 19. It also tests **T5**, that dependency is an architectural risk, here in the form that Europe has no product-level scale-up fabric. Figures carry the grades **E1** to **E5** of Chapter 2 and are dated as of 2026-12-04. Chapters 4 to 6 hold the per-chip tables, Chapter 9 the memory, Chapters 13 and 14 training and serving.

*Research question: How do the two tiers of interconnect limit the useful size of a training cluster and the parallelism a decode deployment can use, and what do published reports show about how much of the lost capacity is the network?*

*Answer in brief: Availability (time lost to interruptions) and efficiency (peak arithmetic achieved while running) must be kept apart. No bound on useful cluster size is shown. Network faults were 42 of 419 unexpected interruptions in Llama 3, whose 38 to 43 per cent utilisation is not decomposed. One builder's ablation (MegaScale) attributes 6.2 of 17.6 points of MFU gain to communication overlap; the MFU gaps between reports are not decomposed, and no ablation isolates the fabric from the schedule. For T0 the fabric is a design constraint at every generation read, whether it is the binding constraint of leading deployments is open, and the generational test is not made here. Ethernet carrying scale-out for a frontier run is observable at one operator, parity claimed and not compared; displacement of InfiniBand and of proprietary scale-up fabrics is speculation, since no open Ethernet scale-up system with independent results was found. T5 is supported as to the dependency and open as to its effect.*

![A diagram of the two interconnect tiers, the parallelism each carries, the limit seen at each and what the reports leave open](images/diagram_11_interconnect.png)

*Figure 11.1: Which parallelism each tier carries, the limit seen at each tier, and the question the published reports leave open. Illustrative: the book's own arrangement of sources cited in the text.*

## The argument in eight propositions

1. **Two tiers.** In same-vendor datasheets, scale-up bandwidth per accelerator is 6 to 18 times scale-out (peak specifications; 9 to 18 for GB200, by NIC).
2. **Parallelism follows the domain.** Tensor parallelism stays inside the scale-up domain; expert parallelism does where the domain is large enough and otherwise crosses the network at a cost; data and pipeline parallelism cross it. For W3 Decode this is untested.
3. **Conversion and bounds.** A collective's time converts between algorithm and bus bandwidth and is bounded by a latency term and a NIC ceiling; no out-of-sample test of the alpha-beta model was found.
4. **Utilisation.** Published utilisation is 38 to 55 per cent. One builder ablation attributes 6.2 points of MFU to communication overlap; the gaps between reports are not decomposed, and network faults were a tenth of Llama 3's unexpected interruptions.
5. **Congestion.** Two operators report that changes to routing, flow count and topology raised all-reduce or training throughput against their own earlier designs; neither report tests link speed.
6. **Ethernet.** Ethernet carries scale-out for a frontier run at one operator (*observable*, parity not compared); "Ethernet will make proprietary fabrics obsolete" is *speculation* at both tiers.
7. **Optics.** Copper bounds rack-scale NVLink domains on vendor statements, one (20 kW of transceivers) unverified (E5); optical scale-up is deployed at Google (TPU v4, E4); optics as the next binding limit is *speculation*.
8. **Europe.** The dependency exists in the sources searched; no measured effect on delivery or cost was found.

## Why a model larger than one chip needs a network

Meta trained Llama 3 405B on up to 16K H100 GPUs with 80 GB of HBM3 each ([15, Llama Team, 2024](29_references.md#source-15)). At BF16 (Chapter 10) the weights alone are about 810 GB (405 × 10^9 parameters × 2 bytes), ten times the memory of one such GPU (Chapter 9 sizes memory). Capacity puts a model across several chips and the time to train across thousands, and every chip must exchange results with the others.

The exchange runs over two networks. I use the UALink Consortium's terms: scale-up connects accelerators in one domain that address each other's memory by load and store, Ultra Ethernet is primarily scale-out, and the two are complementary ([570, UALink Consortium, n.d.](29_references.md#source-570)). Two properties are involved, memory semantics and position (the first, highest-bandwidth tier inside a server or rack). Tables 11.1 and 11.2 admit rows by position; Gaudi 3's ports carry RDMA over Ethernet and meet that property only. The **scale-out network** joins domains through network interface cards (NICs) and switches.

## Two tiers, two physics (proposition 1)

Table 11.1 sets scale-up beside scale-out bandwidth per accelerator, from one vendor's documents in each row. All figures are peak specifications (E3), not measurements.

**Table 11.1: Scale-up against scale-out bandwidth per accelerator, same vendor; direction convention stated per row.**

| System | Scale-up per accelerator | Scale-out per accelerator | Ratio | Direction | Status | Source |
|---|---|---|---|---|---|---|
| NVIDIA Vera Rubin NVL72 | 3 TB/s (NVLink 6) | 0.45 TB/s | 6.7 | Bidirectional on both sides | NVLink figure marked preliminary; NVL72 page says "Available Now"; NVIDIA states that it has shipped (17 November 2026, E4) ([125, NVIDIA, 2026](29_references.md#source-125)); no delivery count is public | ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) ([567, NVIDIA, n.d.](29_references.md#source-567)) |
| AMD Instinct MI455X (Helios) | 3.6 TB/s (36 UALoE links of 400 Gbit/s per direction) | 0.6 TB/s (up to three AI-NICs) | 6.0 | Bidirectional on both sides | Announced and specified; shipment not verified | ([162, AMD, 2026](29_references.md#source-162)) |
| Intel Gaudi 3 | 21 × 200 GbE ports, 4.2 Tb/s | 3 × 200 GbE ports, 0.6 Tb/s | 7.0 | Per direction, by port rate (derived) | Intel paper of March 2025; scale-up by position only | ([171, Intel, 2025](29_references.md#source-171)) |
| NVIDIA GB200 NVL72 (DGX) | 1.8 TB/s (NVLink 5) | One 400 Gb/s NIC, 50 GB/s per direction | 18 | Scale-up not stated, read as bidirectional; ratio per direction (900 / 50) | DGX configuration | ([47, NVIDIA, n.d.](29_references.md#source-47)) ([577, NVIDIA, n.d.](29_references.md#source-577)) |

The 18 rests on a reading. NVIDIA's NVLink page states that the NVLink 6 figure is bidirectional ([567, NVIDIA, n.d.](29_references.md#source-567)), and the Hopper description shows 900 GB/s for NVLink 4 as 18 links of 25 GB/s per direction, counted both ways ([146, Andersch et al., 2022](29_references.md#source-146)); I read the GB200 figure the same way. The NIC is the 400 Gb/s one of the DGX configuration; NVIDIA lists 800 Gb/s adapters ([591, NVIDIA, n.d.](29_references.md#source-591)), which would make the ratio 9 (derived), and I did not verify which a shipped rack uses. A lower ratio appears on an export-restricted part (DeepSeek's H800 cluster, 160 against 50 GB/s, 3.2 times, an author-reported effective figure of unstated direction ([22, DeepSeek-AI, 2024](29_references.md#source-22))). The range describes these four datasheets and is not a law.

Vendor documents also disagree with themselves. NVIDIA's NVL72 page gives 3 TB/s per Rubin GPU ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) and its NVLink Fusion page 3.6 TB/s, a ratio of 8 ([568, NVIDIA, n.d.](29_references.md#source-568)); I use 3 TB/s, and the 0.45 TB/s is the NVL72 page's figure, not reconciled with the ConnectX-9 line rate. AWS gives Trainium3 at 2 TB/s ([573, AWS, n.d.](29_references.md#source-573)) and 2,560 GB/s ([231, AWS, 2026](29_references.md#source-231)); AMD's MI355X link figures are in Table 11.2.

Table 11.2 records the scale-up domains found, with the direction of each figure where a source gives it. Where the sources do not show shipment, the status says so.

**Table 11.2: Scale-up domains, as of 2026-12-04.**

| System | Domain | Per-accelerator bandwidth (direction) | Medium | Status | Grade, source |
|---|---|---|---|---|---|
| NVIDIA H100 (HGX) | 8 | 900 GB/s, total over 18 links (both directions counted) | Not stated | Hopper description of March 2022 | E3 ([146, Andersch et al., 2022](29_references.md#source-146)) ([567, NVIDIA, n.d.](29_references.md#source-567)) |
| AMD MI300X | 8, seven links per GPU (datasheet: "full connectivity between eight GPUs in a ring") | 7 × 128 GB/s = 896 GB/s (derived; AMD gives links as bidirectional between GPU pairs) | Not stated | 2023 product | E3 ([49, AMD, 2025](29_references.md#source-49)) |
| AMD MI355X | 8 | 7 × 153 GB/s = 1.07 TB/s (white paper, direction not stated); 7 × 144 GB/s = 1.01 TB/s (brochure: 144 GB/s bidirectional between each GPU) | Not stated | 2026 documents | E3 ([48, AMD, 2026](29_references.md#source-48)) |
| Intel Gaudi 3 | 8, all-to-all | 21 × 200 GbE (RoCE), 525 GB/s per direction (derived) | Ethernet | Intel paper of March 2025; current product status not checked | E3 ([171, Intel, 2025](29_references.md#source-171)) |
| NVIDIA GB200 NVL72 | 72, switched | 1.8 TB/s (not stated; read as bidirectional) | Copper cable cartridge | Named in submitter statements for MLPerf Training v6.1 (November 2026) | E3 ([47, NVIDIA, n.d.](29_references.md#source-47)) ([613, NVIDIA, 2024](29_references.md#source-613)); E4 ([601, MLCommons, 2026](29_references.md#source-601)) |
| NVIDIA Vera Rubin NVL72 | 72, switched | 3 TB/s bidirectional (3.6 on another page) | Copper NVLink 6 spine | Page says "Available Now"; NVIDIA states that it has shipped (17 November 2026, E4) ([125, NVIDIA, 2026](29_references.md#source-125)); no delivery count is public; NVIDIA reports audited entries of 256 to 1,024 GPUs | E3 ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)); E4 ([182, NVIDIA, 2026](29_references.md#source-182)) |
| AMD Helios (MI455X) | 72, single hop | 3.6 TB/s peak, bidirectional | Ethernet signalling (UALoE, per AMD) | Announced and specified; shipment not verified | E3 ([162, AMD, 2026](29_references.md#source-162)); E4 ([597, AMD, 2026](29_references.md#source-597)) |
| AWS Trn3 UltraServer | 144, all-to-all | 2 or 2.56 TB/s (not stated) | Not stated | Product page; no deployment record in the evidence | E3 ([573, AWS, n.d.](29_references.md#source-573)) |
| Google TPU v4 | 4,096, 3D torus | 6 ICI links of 50 GB/s (not stated) | Optical circuit switches between blocks | Deployed since 2020 per the authors | E4 ([92, Jouppi et al., 2023](29_references.md#source-92)) |
| Google TPU7x (Ironwood) | 9,216, 3D torus | 1.2 TB/s bidirectional (6 links of 200 GB/s) | Optical circuit switches not stated | Documented as available on Google Cloud | E3 ([216, Google Cloud, 2026](29_references.md#source-216)) |
| Alibaba Panjiu AL144 | 144 per rack, 288 paired | Not stated | Copper in rack, optics across racks | Planned; compatibility testing "next" (October 2026) | E4 ([572, UALink Consortium, 2026](29_references.md#source-572)) |
| UALink 200G 1.0 | Up to 1,024 | 200G per lane | Copper, a few metres without a repeater | Specification listed as available, undated on the page; released 8 April 2025 per the press (E4) ([1288, The Register, 2025](29_references.md#source-1288)); no shipping product verified | E3 ([569, UALink Consortium, n.d.](29_references.md#source-569)) ([570, UALink Consortium, n.d.](29_references.md#source-570)) |

Three observations follow. First, the switched domains with a deployment or submission record have 72 GPUs. The Register reported in July 2025 that it knew of no NVLink deployment beyond 72 GPU sockets, although NVIDIA says its switch technology supports 576 accelerators ([574, Mann, 2025](29_references.md#source-574)); I did not check later. NVIDIA's roadmap statement of up to 1,152 accelerators carries no specification or date ([568, NVIDIA, n.d.](29_references.md#source-568)): *expected*, on NVIDIA's statement alone.

Second, a 9,216-chip torus and a 72-GPU switched domain differ in kind: in a torus distant chips communicate through others, so domain size is not the bandwidth a pair sees ([216, Google Cloud, 2026](29_references.md#source-216)).

Third, AMD's UALoE carries the Infinity Fabric protocol over Ethernet lanes, and AMD lists UALink / UALoE among supported technologies ([162, AMD, 2026](29_references.md#source-162)); the sources do not show Helios interoperating with UALink 1.0 silicon. A UALink Consortium post of 31 August 2026 announced demonstrations of controller IP and electrical signalling technology at an event, not products ([598, UALink Consortium, 2026](29_references.md#source-598)). The consortium states that open-standard products typically reach the market 1 to 2 years after a specification ([570, UALink Consortium, n.d.](29_references.md#source-570)): *expected* on its authority. The Register reported the 1.0 release on 8 April 2025, with the consortium chair saying that compliant hardware was about 18 months away, which points to about October 2026 ([1288, The Register, 2025](29_references.md#source-1288)); no shipping product is verified, so the statement is not met in the sources read.

The scale-up fabric comes with the accelerator and its vendor: NVLink with NVIDIA, Infinity Fabric and UALoE with AMD, ICI with Google, NeuronLink with AWS.

## Collectives and the parallelism they dictate (proposition 2)

A collective is an operation in which a group of accelerators exchanges and combines data. NCCL, NVIDIA's collective library, implements all-reduce, broadcast, reduce, all-gather, reduce-scatter, all-to-all, gather and scatter ([596, NVIDIA, n.d.](29_references.md#source-596)). Four matter here.

**Table 11.3: The four collectives of this chapter.**

| Collective | Each rank ends with | NCCL-tests bus-bandwidth factor, n ranks (E3) | Where the evidence uses it |
|---|---|---|---|
| All-reduce | The sum of all ranks' vectors | 2(n−1)/n | Tensor-parallel layer reductions; data-parallel gradient reduction ([210, Narayanan et al., 2021](29_references.md#source-210)) |
| Reduce-scatter | One shard of the sum | (n−1)/n | First half of a ring all-reduce ([581, Thakur et al., 2005](29_references.md#source-581)) |
| All-gather | Every rank's shard, concatenated | (n−1)/n | Second half of a ring all-reduce ([581, Thakur et al., 2005](29_references.md#source-581)) |
| All-to-all | A distinct block from every other rank | (n−1)/n | Expert-parallel token dispatch ([22, DeepSeek-AI, 2024](29_references.md#source-22)) |

The factors are those NCCL-tests use to convert a time into bus bandwidth ([583, NVIDIA, n.d.](29_references.md#source-583)); for all-reduce the factor is a lower bound on the data some process must communicate, and a ring reaches it ([582, Patarasuk & Yuan, 2009](29_references.md#source-582)).

The Megatron-LM analysis gives the volumes that decide where each parallelism can live. Tensor parallelism all-reduces tensors of size b·s·h (microbatch, sequence length, hidden size) twice in each forward and backward pass of every layer; pipeline parallelism sends b·s·h between consecutive stages ([210, Narayanan et al., 2021](29_references.md#source-210)). The first is a latency-sensitive collective on the critical path of every layer, the second a point-to-point transfer, and the authors advise tensor parallelism inside a node and pipeline parallelism across nodes ([210, Narayanan et al., 2021](29_references.md#source-210)). Meta orders the Llama 3 dimensions as tensor, context, pipeline and data, because the innermost needs the highest bandwidth and lowest latency and is confined to one server ([15, Llama Team, 2024](29_references.md#source-15)).

Mixture-of-experts models add expert parallelism, whose all-to-all sends tokens to the accelerators holding the selected experts. DeepSeek-V3 shows that this all-to-all crosses nodes by design: NVLink gave 160 GB/s and InfiniBand 50 GB/s on its H800 cluster, so each token is limited to at most 4 nodes ([22, DeepSeek-AI, 2024](29_references.md#source-22)). Overlap hides the all-to-all, which the authors call near-zero overhead while the computation-to-communication ratio stays constant (E4, no breakdown of exposed time), at a price: 20 of the 132 streaming multiprocessors of each H800, 15.2 per cent, run communication kernels instead of arithmetic ([22, DeepSeek-AI, 2024](29_references.md#source-22)). Bandwidth-hungry traffic is thus cheapest where bandwidth is highest, and a smaller domain pushes expert traffic onto the network at a cost paid in compute.

For W3 Decode I draw an inference that the ledger does not measure. The expert-parallel degree a replica can place on the fast tier follows the scale-up domain size, 8 in a server and 72 in a rack, while the batch it can serve at a given latency follows memory and latency (Chapters 9 and 14). Every expert layer of every decode step holds an all-to-all, which runs on the fast tier only if the replica's experts sit in one domain. None of this is a decode measurement; a test would measure decode throughput at a fixed latency for one model with its experts in domains of different sizes (Chapter 14).

## Converting and bounding the cost of a collective (proposition 3)

Thakur, Rabenseifner and Gropp model the time to send n bytes between two nodes as α + nβ, with α the start-up latency per message and β the transfer time per byte ([581, Thakur et al., 2005](29_references.md#source-581)). A ring all-reduce on p processes costs 2(p−1)α plus a bandwidth term of 2((p−1)/p)·nβ plus the reduction; recursive halving and doubling has the same bandwidth term and a latency term of 2 lg p·α for a power-of-two p ([581, Thakur et al., 2005](29_references.md#source-581)). The model has no contention term; that reading is mine.

NCCL-tests turn a time t for S bytes into an algorithm bandwidth, algbw = S/t, and a bus bandwidth comparable with hardware peak regardless of rank count: for all-reduce, busbw = algbw × 2(n−1)/n, independent of the algorithm as long as it uses point-to-point operations ([583, NVIDIA, n.d.](29_references.md#source-583)). Solving for time gives **t = 2(n−1)/n × S / busbw**. That is the definition of bus bandwidth rearranged and predicts nothing alone; it converts a measured bus bandwidth to a time at another message size or rank count and, with a latency term and a NIC ceiling, bounds what a fabric can deliver.

### Worked example: all-reduce of a 70-billion-parameter gradient

Microsoft reports NCCL all-reduce measurements on Azure ND H100 v5 nodes (eight H100 GPUs and eight 50 GB/s ConnectX-7 NICs, about 400 GB/s per node) at a 16 GB message: 481.42 GB/s of bus bandwidth on 8 GPUs in one node, a row the table labels NVLS, and 354.20 GB/s on 1,024 GPUs across 128 nodes ([595, Affaticati et al., 2025](29_references.md#source-595)). It is operator-run (E4); run dates and algorithm bandwidths are not reported. The gradient is an assumption: 70 × 10^9 parameters at 2 bytes (BF16), S = 140 GB, more than the 80 GB of one H100; a real job shards gradients (Chapter 13). The example illustrates the formula and is not a prediction of a training step.

**Table 11.4: Time for an all-reduce at the measured bus bandwidth.**

| Case | n | Factor 2(n−1)/n | busbw (measured, 16 GB) | algbw = busbw / factor | t at 16 GB (as measured) | t at 140 GB (assumption) |
|---|---|---|---|---|---|---|
| One node, NVLink | 8 | 1.750 | 481.42 GB/s | 275.1 GB/s | 0.058 s | 0.509 s |
| 128 nodes, InfiniBand | 1,024 | 1.998 | 354.20 GB/s | 177.3 GB/s | 0.090 s | 0.790 s |

The ratio of the two times is 1.55 at either size. It is the ratio of the two algorithm bandwidths, not the cost of leaving the scale-up domain: the 1,024 ranks also have NVLink inside each node, and the cases differ in rank count and, by the table's labels, in algorithm. It does not contradict the 6 to 18 times of Table 11.1, which compares peak per-GPU link rates (for H100, 450 against 50 GB/s per direction, 9 times, derived); the 1.55 compares end-to-end times of two collectives. If each of eight GPUs all-reduces its 17.5 GB shard over a 50 GB/s NIC across 128 nodes, the network phase alone takes 2 × (127/128) × 17.5 / 50 = 0.69 s, below 0.79 s as a phase-only figure should be (derived).

```python
"""All-reduce time from NCCL-tests bus bandwidth, and the alpha-beta latency terms."""
from math import log2

def allreduce_time_s(size_gb: float, ranks: int, busbw_gbs: float) -> float:
    """t = 2(n-1)/n x S / busbw: the definition of busbw solved for time."""
    return 2 * (ranks - 1) / ranks * size_gb / busbw_gbs

def latency_terms_s(ranks: int, alpha_s: float) -> dict:
    """Latency terms only: ring 2(p-1)alpha, halving-doubling 2 lg(p) alpha."""
    return {"ring": 2 * (ranks - 1) * alpha_s,
            "halving_doubling": 2 * log2(ranks) * alpha_s}

SIZES_GB = (16.0, 70e9 * 2 / 1e9)      # 16 GB as measured; 140 GB assumed (70e9 params, BF16)
CASES = [                              # operator-run busbw at 16 GB (source 595)
    ("8 GPUs, one node, NVLink", 8, 481.42),
    ("1,024 GPUs, 128 nodes, InfiniBand", 1024, 354.20),
]

if __name__ == "__main__":
    for name, n, bus in CASES:
        factor = 2 * (n - 1) / n
        times = ", ".join(f"S = {s:.0f} GB: {allreduce_time_s(s, n, bus):.3f} s" for s in SIZES_GB)
        print(f"{name}: factor {factor:.3f}, algbw {bus / factor:.1f} GB/s, {times}")
    lat = latency_terms_s(1024, alpha_s=10e-6)   # assumption: alpha = 10 microseconds
    print({k: f"{v * 1e3:.1f} ms" for k, v in lat.items()})
```

Three sensitivities limit what the number means.

- **Message size.** The bus bandwidth was measured at 16 GB and is applied at 140 GB, an extrapolation. At small messages the latency term takes over: with 10 µs as an assumption, the ring's term at p = 1,024 is 2 × 1,023 × 10 µs = 20.5 ms and halving and doubling's is 0.2 ms, against 5.6 µs for the bandwidth term of a 1 MB message.
- **Overlap and contention.** The figures are unoverlapped, idle-fabric estimates. Overlap lowers the exposed part; contention, stragglers and congestion (proposition 5) raise the whole.
- **Ceiling.** The multi-node rows sit at 88.6 to 91.8 per cent of the 400 GB/s per-node NIC ceiling (354.20 GB/s at 1,024 GPUs); Microsoft expected about 330 GB/s by default and about 360 GB/s with improvements ([595, Affaticati et al., 2025](29_references.md#source-595)).

No out-of-sample test of the alpha-beta model against a measured all-reduce was found, so proposition 3 claims conversion and bounds, not prediction.

## Measured utilisation and what it does not show (proposition 4)

Availability is the share of wall-clock time a job runs; efficiency is the share of peak arithmetic achieved while it runs, the MFU of Chapter 2, whose definitions differ between papers. Interruption statistics speak to the first and cannot answer how much of the second is the network. Table 11.5 collects only what bears on the fabric (Chapters 13 and 23 hold the full records). I grade builder-reported results E4 even when peer reviewed: a figure on the builder's own system, not reproduced, is a vendor-reported result.

**Table 11.5: Utilisation in published training reports.**

| Report | Scale | Figure | Grade, source | Limitation |
|---|---|---|---|---|
| PaLM 540B (2022) | 6,144 TPU v4 chips, two pods | 46.2% MFU, 57.8% hardware FLOPs utilisation; two pods gave 1.95 times one pod | E4 ([17, Chowdhery et al., 2022](29_references.md#source-17)) | Builder-reported; hardware utilisation includes recomputation |
| Megatron-LM (2021) | 3,072 A100 GPUs | 52% of peak, 163 of 312 teraFLOP/s per GPU | E4 ([210, Narayanan et al., 2021](29_references.md#source-210)) | NVIDIA authors on NVIDIA's own cluster; iteration throughput, not a full run |
| MegaScale (2024) | 12,288 GPUs | 55.2% MFU, against 41.2% for Megatron-LM at the same count | E4 ([600, Jiang et al., 2024](29_references.md#source-600)) | The baseline was run by the MegaScale authors; fabric transport not stated in the text read; strong scaling at a fixed batch |
| MegaScale ablation (2024) | 256 GPUs, 175B model, batch 256 | 47.7% baseline to 65.3%: +5.6 algorithmic, +6.2 communication overlap (tensor +2.2, pipeline +2.5, data +1.5), +1.7 operators, +1.1 other, +3.0 batch 256 to 768 | E4 ([600, Jiang et al., 2024](29_references.md#source-600)) | Builder's own baseline, networking optimisations on in both; overlap is scheduling, not fabric |
| Llama 3 405B (2024) | 8,192 and 16,384 H100 GPUs | 43%, 41% and 38% BF16 MFU (the last with 131,072-token sequences) | E4 ([15, Llama Team, 2024](29_references.md#source-15)) | Does not separate network from other causes |
| NVIDIA Vera Rubin NVL72, MLPerf Training v6.1 (2026) | 256 to 1,024 GPUs, DeepSeek-V3 | Scaling efficiency above 97% relative to the 256-GPU result (16.12 to 4.14 minutes, 3.9 times for 4 times the GPUs); no MFU | E4 ([182, NVIDIA, 2026](29_references.md#source-182)) | Vendor statement on audited results; one model, far below the 10,240-accelerator largest system |
| DeepSeek-V3 (technical report, 2025) | 2,048 H800 GPUs | No MFU reported; 2.788 million GPU-hours | E4 ([22, DeepSeek-AI, 2024](29_references.md#source-22)) | Export-market part with reduced NVLink |
| MLPerf Training v6.1 (16 November 2026) | Largest system 10,240 accelerators | Time to train, not utilisation | E1 ([35, MLCommons, 2026](29_references.md#source-35)) | Fabric of that system not stated in the sources read |

The rows are not comparable: models, hardware, sequence lengths, parallelism and definitions differ, and the PaLM comparison with earlier models was compiled by the PaLM team ([17, Chowdhery et al., 2022](29_references.md#source-17)). What the table supports is narrower: builder reports at thousands of accelerators reach 38 to 55 per cent, one builder's ablation attributes part of the gap to communication, and the gaps between reports are not decomposed.

**Efficiency.** MegaScale's ablation on 256 GPUs and a 175B model starts from Megatron-LM at 47.7 per cent MFU, with networking optimisations on in both, and reaches 65.3 per cent: 5.6 points from algorithmic changes, 6.2 from overlapping communication in tensor, pipeline and data parallelism, 1.7 from operators, 1.1 from other changes and 3.0 from a larger batch ([600, Jiang et al., 2024](29_references.md#source-600)). The authors call communication the major bottleneck of large-scale LLM training and attribute the fall of MFU from 59.1 to 55.2 per cent between 3,072 and 12,288 GPUs at a fixed batch to a falling computation-to-communication ratio ([600, Jiang et al., 2024](29_references.md#source-600)). This is E4 evidence that communication design moves MFU by several points in at least one system, with limits: one builder, its own baseline, 256 GPUs, overlap that is software scheduling and not fabric, and steps added in one order. It does not isolate the fabric from the schedule or explain the gaps between reports (Llama 3's 38 to 43 per cent against MegaScale's 55.2 per cent). Llama 3's utilisation fell from 43 to 41 per cent when the GPU count doubled from 8,192 to 16,384 at a constant global batch, and Meta attributes the drop to the lower batch size per data-parallel group ([15, Llama Team, 2024](29_references.md#source-15)). At 38 to 43 per cent, 57 to 62 per cent of peak was unrealised in the Llama 3 runs, and the report does not separate exposed communication from other causes.

**Availability.** In a 54-day snapshot on 16K H100 GPUs Meta counted 466 job interruptions, 47 planned and 419 unexpected, and reports more than 90 per cent effective training time ([15, Llama Team, 2024](29_references.md#source-15)). Table 5 of the report attributes 35 interruptions to network switch or cable (category Network) and 7 to NICs (category Host): 42 of 419, 10.0 per cent, or 49 of 419, 11.7 per cent, with the 7 NCCL watchdog timeouts (category Unknown). The printed table is internally inconsistent: the 18 printed counts sum to 419 only with 148 faulty-GPU interruptions, which are 35.3 per cent of 419 where 30.1 per cent is printed, so the percentage is the likely misprint (the printed percentages sum to 94.9), and the text's 58.7 per cent for GPU issues does not match the 268 GPU-category counts (64.0 per cent). I use counts. MegaScale restarted a run on more than 10,000 GPUs more than 100 times; its Section 4 states an effective training time above 90 per cent for its recovery procedure, and the paper does not tie that figure to the run ([600, Jiang et al., 2024](29_references.md#source-600)).

**What this shows.** The interruption share is a statement about availability and does not test whether the fabric limits efficiency. Nor do the reports yield a bound on useful cluster size: restart cost depends on recovery engineering, which differs between operators, and the measured scaling losses were attributed to batch size per group (Llama 3) and to the computation-to-communication ratio at fixed batch (MegaScale).

## Topology, congestion and failure (proposition 5)

Table 11.6 records the scale-out hardware that the argument uses. Figures are specifications (E3) unless stated.

**Table 11.6: Scale-out and Ethernet record.**

| Item | Date | Figure | Grade, source | Limitation |
|---|---|---|---|---|
| ConnectX-8 and ConnectX-9 NICs | 2026 product page | Up to 800 Gb/s and up to 1.6 Tb/s | E3 ([591, NVIDIA, n.d.](29_references.md#source-591)) | ConnectX-9 availability not verified |
| NVIDIA Quantum-X800 Q3400 | 2026 datasheet | 144 ports of 800 Gb/s, 115.2 Tb/s; a two-level fat tree of up to 10,368 NICs, as the datasheet states | E3 ([590, NVIDIA, 2026](29_references.md#source-590)) | Topology capacity, not a deployment; the figure equals 144 × 72 |
| Broadcom Tomahawk 6 | Production volume 12 March 2026 | 102.4 Tb/s class; a 128K-accelerator two-tier network stated by an analyst quoted in the release | E3 for the product, E4 for the capacity ([594, Broadcom, 2026](29_references.md#source-594)) | Topology capacity, not a deployment |
| IEEE 802.3df | Approved 16 February 2024 | 400 Gb/s and 800 Gb/s Ethernet | E2 ([609, IEEE, 2024](29_references.md#source-609)) | |

Topology determines how the blocks are joined. Table 11.7 states what each design is, what its source says it offers and what it costs, with grade and date.

**Table 11.7: Topologies in the evidence.**

| Topology | What it is | What the source says it offers | Where it fails or costs | Grade, date, source |
|---|---|---|---|---|
| Fat tree (Clos) | Layers of switches; a k-port design supports k³/4 hosts | Full bisection bandwidth on commodity switches: k = 64 gives 65,536 hosts | A conventional tree of high-end switches may reach only 50% of edge bandwidth; many switches and cables | E2, 2008 ([585, Al-Fares et al., 2008](29_references.md#source-585)) |
| Fat tree with oversubscription | Meta's 24K-GPU Clos: pods of 3,072 GPUs, eight pods, 1:7 at aggregation | Full bisection within a pod; carried a 16K-GPU run at 38 to 43% MFU | Cross-pod traffic is limited by design, so the scheduler must be topology-aware | E4, 2024 ([15, Llama Team, 2024](29_references.md#source-15)) |
| Rail-optimised fat tree | Each GPU's NIC attaches to a switch for that GPU's position in the node; DGX SuperPOD uses eight NDR400 links per system | HPN uses it with dual top-of-rack switches; no measured advantage of the rail layout alone was found | Placement must respect the rails | E3, undated ([593, NVIDIA, n.d.](29_references.md#source-593)); E4, 2024 ([580, Qian et al., 2024](29_references.md#source-580)) |
| Dragonfly | Groups of high-radix routers act as one virtual router; a minimal path crosses at most one global channel | In a 2008 cost model, 20% cheaper than a flattened butterfly and 52% cheaper than a folded Clos at 16K nodes or more | Needs adaptive routing; the cost model is cable-dominated and not an AI measurement; JUPITER and LEONARDO use Dragonfly+, a variant that the 2008 model does not cover ([524, Forschungszentrum Jülich & Jülich Supercomputing Centre, 2026](29_references.md#source-524)) ([616, CINECA, n.d.](29_references.md#source-616)) | E2, 2008 ([584, Kim et al., 2008](29_references.md#source-584)) |
| 3D torus with optical circuit switches | 4×4×4 blocks joined into a torus by reconfigurable optics | Routes around failures; a 64-chip rack is usable on installation; torus shape tuned per job | Scale-up only and Google-specific; the evidence shows no Ethernet equivalent | E4, 2023 ([92, Jouppi et al., 2023](29_references.md#source-92)) |

Congestion and load balancing limit throughput on scale-out fabrics, and two operators report it in similar terms. Meta's SIGCOMM paper finds that default equal-cost multi-path routing (ECMP) performed poorly for training traffic because of low flow entropy: a simulation of 1,000 flows on 16 links gave a most-loaded to mean ratio above 1.2 ([579, Gangidi et al., 2024](29_references.md#source-579)). Enhanced ECMP, which also hashes on the destination queue pair, improved all-reduce by up to 40 per cent together with queue-pair scaling, against ECMP without it; centralised traffic engineering beat it by 5 to 10 per cent at a fixed 128-node scale ([579, Gangidi et al., 2024](29_references.md#source-579)). Alibaba reports hash polarisation under ECMP; its HPN design, a two-tier dual-plane network, is reported to raise training throughput by 14.9 per cent against its traditional data-centre network and all-reduce by up to 59.3 per cent on 448 GPUs ([580, Qian et al., 2024](29_references.md#source-580)). These are E4 operator comparisons against their own earlier designs, and neither report tests link speed.

Failure rates depend on design as well as on the operator. Alibaba reports that 0.057 per cent of NIC-to-switch links fail each month and about 0.051 per cent of top-of-rack switches have critical errors; the paper estimates from these rates that a single training job would meet one to two crashes a month ([580, Qian et al., 2024](29_references.md#source-580)). HPN's dual top-of-rack access had run for over eight months with no switch-related single-node failure (E4).

## The counter-position: Ethernet will make proprietary fabrics obsolete (proposition 6)

The claim is about displacement and differs by tier. I use *open Ethernet scale-up* for Ethernet signalling with an open memory-semantic protocol, and keep three things apart: carriage (Ethernet runs a workload), specification (a standard describes it) and displacement (the proprietary fabric is no longer needed). The view has five supports.

1. **Scale-out parity.** Meta's Llama 3 405B ran on a RoCE fabric of Arista 7800 and Minipack2 switches, smaller Llama 3 models on Quantum-2 InfiniBand, and Meta states that it tuned both to equivalent performance, a statement and not a comparison, since the model sizes differ ([15, Llama Team, 2024](29_references.md#source-15)). In MLPerf Training v6.1, submitters report RoCE-based Ethernet: CoreWeave's Vera Rubin racks, Crusoe on 128 MI355X GPUs and Google on 256 GB300 GPUs (E4, submitter statements that do not reflect MLCommons' views) ([601, MLCommons, 2026](29_references.md#source-601)).
2. **A maturing standard.** The Ultra Ethernet Consortium published Specification 1.0 on 11 June 2025 ([588, Linux Foundation, 2025](29_references.md#source-588)). Version 1.1 followed on 12 October 2026 and defines four transport profiles including a new Unified Local profile for scale-up ([587, Ultra Ethernet Consortium, 2026](29_references.md#source-587)) ([586, Ultra Ethernet Consortium, 2026](29_references.md#source-586)).
3. **Silicon.** Broadcom's release of 15 July 2025 describes Tomahawk Ultra as shipping, with 250 ns switch latency and, with Scale-Up Ethernet, sub-400 ns accelerator-to-accelerator latency including switch transit; these are vendor claims (E4), and I found no named deployment ([575, Broadcom, 2025](29_references.md#source-575)).
4. **Operator demand.** The OCP ESUN requirements specification of 9 February 2026, written by Meta and Microsoft, asks for smaller headers and lossless Ethernet topologies for scale-up ([576, OCP, 2026](29_references.md#source-576)), and Broadcom argues that open Ethernet can deliver low latency ([578, Broadcom, n.d.](29_references.md#source-578)). I found no source that quantifies a cost advantage.
5. **Precedent.** Two vendors run an Ethernet physical layer under their own protocol: Gaudi 3 used 200 GbE ports for RDMA over Ethernet inside its baseboard ([171, Intel, 2025](29_references.md#source-171)), with Intel quoted on all-to-all across up to 64 accelerators per rack on Tomahawk Ultra ([575, Broadcom, 2025](29_references.md#source-575)), and AMD's Helios runs Infinity Fabric over Ethernet signalling ([162, AMD, 2026](29_references.md#source-162)). Neither is an open, memory-semantic protocol.

The evidence against, or open:

- **Interoperability is thin.** The only independent result found is the EANTC 2026 test of packet trimming between Arista and Keysight, which states that it was not comprehensive ([589, EANTC, 2026](29_references.md#source-589)); no independent measurement of Ultra Ethernet against RoCEv2 or InfiniBand was found.
- **No latency comparison.** ESUN is a requirements document, not a complete wire protocol ([576, OCP, 2026](29_references.md#source-576)), and every Ethernet scale-up latency figure found is a vendor claim (E4).
- **The incumbent licenses, not concedes.** NVLink Fusion lets other silicon join NVIDIA's fabric, without NVIDIA saying which parts stay its own ([568, NVIDIA, n.d.](29_references.md#source-568)), the NVLink Switch provides in-switch reductions ([567, NVIDIA, n.d.](29_references.md#source-567)), and NVIDIA sells Ethernet, Spectrum-X, claiming 1.6 times the performance of off-the-shelf Ethernet with no method stated ([592, NVIDIA, 2026](29_references.md#source-592)). "Ethernet" and "non-proprietary" are different properties.
- **The claim is contested.** A Broadcom executive is reported as saying that UALink is not going anywhere ([574, Mann, 2025](29_references.md#source-574)), while the UALink Consortium reports more than 115 members ([571, UALink Consortium, 2025](29_references.md#source-571)).
- **No open Ethernet scale-up system has independent results.** The sources show specifications, vendor claims and vendor-protocol products, none with an independent result; the Llama 3 evidence is for scale-out, and I could not establish which fabric carried the largest MLPerf run. The sources searched hold no other operator's report of a very large Ethernet training cluster; absence in the sources searched is not proof of absence.

What would settle it is the same workload on the same number of accelerators, once in an NVLink domain and once in an open Ethernet scale-up domain, reporting all-to-all bandwidth, latency and step time, measured by a party independent of both vendors. None was found.

By label, with the basis named:

- Ethernet carries scale-out for a frontier-scale training run: *observable*, from the Llama 3 report (E4); parity with InfiniBand is claimed, not compared. MLPerf submitters report RoCE at 128 to 256 accelerators.
- Ethernet displaces InfiniBand at scale-out: *speculation*. The evidence shows two fabrics coexisting at one operator, no independent comparison, and InfiniBand as the fabric of JUPITER, LEONARDO and the AI factories NVIDIA names (Europe section).
- Ethernet specifications reach scale-up: *observable*, since Ultra Ethernet 1.1 defines the Unified Local profile and ESUN 1.0 is in effect; both are documents.
- Open Ethernet scale-up displaces proprietary scale-up fabrics: *speculation*. The basis is thin: Tomahawk Ultra is described as shipping by its vendor, Gaudi 3 and Helios use Ethernet signalling under vendor protocols, and no independent result exists.

## Optics and the limit of copper (proposition 7)

The sources show what bounds rack-scale NVLink domains today, and that optical scale-up is deployed at one vendor: Google's TPU v4 joins 4×4×4 blocks into a domain of up to 4,096 chips through optical circuit switches (E4, Table 11.2). The copper-versus-optics line is therefore a statement about rack-scale domains, not about scale-up in general; whether optics become the next binding limit is a future claim, labelled where it appears.

**Copper reach.** Scale-up domains in racks use copper. NVIDIA states that GB200 NVL72 joins its GPUs with a copper cable cartridge "for operational simplicity" ([613, NVIDIA, 2024](29_references.md#source-613)), and SemiAnalysis reports Jensen Huang's explanation at GTC 2024 that optics for the NVLink spine would have needed 20 kW of transceivers and retimers (E5, from a keynote I did not read, so unverified) ([612, SemiAnalysis, 2024](29_references.md#source-612)). The UALink 1.0 specification is copper with a reach of a few metres without a repeater ([570, UALink Consortium, n.d.](29_references.md#source-570)). The consortium's post of 2 September 2026 says that work is under way to scope the UALink 3.0 specification and names "400G Data-Rate with Optics Support" and "Optical Interconnects" among its main focus areas; it gives no date and no timeline ([599, UALink Consortium, 2026](29_references.md#source-599)). The scoping is *observable*. Alibaba's AL144 plan uses optics across racks (Table 11.2), and Broadcom writes that past a single rack "you need alternatives" ([578, Broadcom, n.d.](29_references.md#source-578)). No vendor states a copper reach in metres in the sources read, so the rack limit rests on analyst and vendor statements.

**Standards.** IEEE 802.3df (400 and 800 Gb/s Ethernet) was approved on 16 February 2024 ([609, IEEE, 2024](29_references.md#source-609)). The P802.3dj objectives for 1.6 Tb/s include twinaxial copper to at least 1.0 m and single-mode fibre to at least 500 m and 2 km ([610, IEEE, 2024](29_references.md#source-610)); its second recirculation ballot closed on 15 August 2026 at 86 per cent approval against 75 required, and I found no notice of final approval ([611, IEEE, 2026](29_references.md#source-611)), so approval is *expected* on that ballot.

**Co-packaged optics (CPO).** NVIDIA announced Quantum-X Photonics and Spectrum-X Photonics on 18 March 2025, claiming 3.5 times the power efficiency, 63 times the signal integrity and 10 times the resilience of traditional methods ([452, NVIDIA, 2025](29_references.md#source-452)). The claims drift: 64 times the signal integrity in August 2025 ([602, NVIDIA, 2025](29_references.md#source-602)) and 5 times lower power per 1.6 Tb/s port in January 2026, unexplained ([603, NVIDIA, 2026](29_references.md#source-603)). Trade press reports full production in August 2026 ([604, Beeler, 2026](29_references.md#source-604)), and TechTarget reports on 17 November 2026 that Lambda deployed NVIDIA CPO in a cluster of more than 10,000 Blackwell Ultra GPUs, with latency figures from a microbenchmark ([605, TechTarget, 2026](29_references.md#source-605)). Broadcom's release gives one million cumulative 400G-equivalent port device hours of flap-free operation at Meta, in a laboratory characterisation with sample size and baseline undisclosed ([606, Broadcom, 2025](29_references.md#source-606)), which The Next Platform says was explicitly trying to cause failures ([607, The Next Platform, 2025](29_references.md#source-607)). By label: one trade-press report of one deployment is *observable* (E5); full-scale availability is *expected* on NVIDIA's own schedule; shipment volume and field failure rate are not verified.

**What is not known.** There is no independent figure for the share of cluster power that goes to optics; the only one found is NVIDIA's Ian Buck saying that pluggable optics consume 10 per cent of total GPU compute power, which IEEE Spectrum's editor turns into 40 MW for a 400,000-GPU facility ([608, Moore, 2025](29_references.md#source-608)), a vendor executive's remark reported by the press (E5). There is no public failure rate for optical modules: MegaScale traced link flapping to link quality between NIC, active optical cable and switch without giving a rate ([600, Jiang et al., 2024](29_references.md#source-600)), and Llama 3's 35 switch or cable and 7 NIC interruptions are not optics-specific ([15, Llama Team, 2024](29_references.md#source-15)). On the Google side, the evidence gives no failure or power figure for the optical circuit switches beyond the authors' availability model ([92, Jouppi et al., 2023](29_references.md#source-92)). There is no copper reach in metres and no field failure rate for CPO, and serviceability is open: the optical engines sit in the switch package, and NVIDIA did not detail how a failed one would be repaired ([605, TechTarget, 2026](29_references.md#source-605)). That optics will be the next binding limit is *speculation*, with no basis in an independent power, reach or failure measurement.

## Europe and the dependency in the fabric (proposition 8)

The European evidence is mostly about which fabric the public systems run.

- **JUPITER** at Jülich runs on an NVIDIA Mellanox InfiniBand NDR fabric in a DragonFly+ topology ([524, Forschungszentrum Jülich & Jülich Supercomputing Centre, 2026](29_references.md#source-524)); **LEONARDO** at CINECA runs its Booster on InfiniBand HDR in a Dragonfly+ topology ([616, CINECA, n.d.](29_references.md#source-616)).
- **LUMI** uses HPE Slingshot 11 ([615, LUMI, n.d.](29_references.md#source-615)); HPE is a US company. The announced LUMI-AI (*expected* in the second half of 2027, on the operator's schedule) is a Bull system whose network "complements the BXI interconnect by Bull" ([614, CSC / LUMI, n.d.](29_references.md#source-614)).
- **Alice Recoque**, whose contract EuroHPC signed on 18 November 2025, is to use a Bull BXI v3 interconnect with endpoint speeds of 400 Gb/s for CPUs and 800 Gb/s for GPUs; installation is not confirmed ([265, EuroHPC JU, 2025](29_references.md#source-265)).
- **The AI factories.** EuroHPC lists 19 AI Factories and 13 antennas ([623, EuroHPC JU, n.d.](29_references.md#source-623)). NVIDIA states that its infrastructure powers over 90 per cent of Europe's AI-factory build-out (a vendor claim without denominator, E4) and names Quantum-X800 InfiniBand for three sites ([622, NVIDIA, 2026](29_references.md#source-622)).

Bull's BXI is the only European product-level interconnect in the evidence: BXI v2 provided 100 Gb/s links and was in a 2021 Top500 system, and v3 is the planned successor (E4, a builder-written preprint) ([618, Martinelli et al., 2026](29_references.md#source-618)). Bull describes BXI V3 as "the sovereign interconnect for exascale HPC and AI" ([617, Bull, n.d.](29_references.md#source-617)). The NET4EXA paper, by authors including Eviden, CEA and CINECA, states that the field is dominated by US actors and describes BXIv3 as planned around a third-party switch ASIC in a Bull-specified configuration, in tape-out when written, with an FPGA-based NIC ([618, Martinelli et al., 2026](29_references.md#source-618)). I found no European scale-up fabric of the NVLink or UALink class; absence in the sources searched is not proof of absence.

**Optics: European presence found, and its limits.** Nokia's release on the completion of its Infinera acquisition is dated 28 February 2025 ([619, Nokia, 2025](29_references.md#source-619)), and NVIDIA announced a USD 1 billion investment in Nokia on 28 October 2025, with the companies to "explore" Nokia's optical technologies ([620, Nokia, 2025](29_references.md#source-620)); in my reading that ties a European optics firm's plans in part to a US vendor. STMicroelectronics reports its PIC100 silicon photonics in high-volume production for hyperscalers (E4) ([621, STMicroelectronics, 2026](29_references.md#source-621)). None of the five companies that trade press names in NVIDIA's CPO supply chain is European ([604, Beeler, 2026](29_references.md#source-604)). The evidence shows European presence in optics and no European CPO supplier; the wider supply chain is Chapter 20's subject.

For the buyer, the fabric is a dependency layer in three places. The scale-up fabric comes with the accelerator; control of it is for Chapter 20 and *AI Export Control*, Chapter 6 ([8, Nordqvist, 2026](29_references.md#source-8)), and I state no control fact here. The scale-out fabric has more than one source, but the European systems named run US-origin silicon, and NET4EXA lists Ethernet among the US-dominated fields, so plural sources are not sovereign diversification. The optics supply chain is global. The sample is the systems the sources name, selected by what the searches found and not a census. The evidence supports that the dependency exists; it holds no measurement of an effect on delivery times or cost, which a test of T5 would need. The sovereignty argument is that of *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)).

## From evidence to acceptance

### Practical guide: a fabric acceptance test

**Purpose.** Check before acceptance that the delivered fabric performs at the contracted figures, fails and recovers as specified, and can be serviced. It measures the fabric against the contract and does not attribute lost utilisation; that would need MFU measured against collective bandwidth on the delivered cluster.

**Roles.** The infrastructure architect owns the test and its thresholds; the network engineer runs it; the supplier's integration engineer attends and signs; the procurement lead holds the acceptance clause; the operations lead owns spares and repair time.

**Steps.**

1. **Fix the contracted figures.** Record per-accelerator scale-up and NIC bandwidth with the direction convention, the scale-up domain size, the topology and the oversubscription at each tier. Where vendor documents disagree (Table 11.1), write down which figure the contract uses.
2. **Run all-reduce with NCCL-tests** at several message sizes and scales (one node, a rack, the full cluster). State the ceiling before the run (NICs per node × NIC rate × the stated efficiency), then record bus bandwidth against it with the NCCL version and algorithm setting. Take the launcher and flags from the NCCL-tests README, whose examples run `all_reduce_perf` with `-b`, `-e`, `-f` and `-g` under `mpirun`.
3. **Run all-to-all** at the same scales and sizes with the all-to-all binary of the same suite; it stresses bisection bandwidth and load balancing.
4. **Repeat each run** to report the spread, not only the best result.
5. **Inject failures** during a running job: disable a link, a NIC and a switch port in turn, and record detection time, recovery or restart time, and the bandwidth afterwards.
6. **Test the tail under concurrent jobs** on disjoint nodes of the same fabric, and compare each job's bus bandwidth with its isolated result.
7. **Check serviceability.** Time a real swap of an optical module or cable, count spares on site and record the mean time to repair; for co-packaged optics, record what is field-replaceable.
8. **Compare with thresholds**, decide pass, fail or waiver, and record any waiver as a decision with a named owner.

**Defaults to adapt.** Multi-node all-reduce bus bandwidth at least 80 per cent of the per-node NIC ceiling at large messages, just below the 82.5 per cent (330 of 400 GB/s) that Microsoft expected by default, with 90 per cent as a stretch; the anchor is the Azure result of 88.6 to 91.8 per cent ([595, Affaticati et al., 2025](29_references.md#source-595)), E4 and one vendor stack, and the ceiling formula assumes one NIC per GPU. All-to-all and in-domain thresholds have no public anchor; use 0.80 of the supplier's demonstrated figure, which is only as strong as that figure. The spread limit of 5 per cent over five runs, the concurrent-job floor of 90 per cent of isolated and the 5-minute recovery are the book's judgement, set from the supplier's contract. The supplier fixes and records the software stack before the run, and the contract should say whether a failed threshold withholds acceptance and who may waive it. Size spares from the supplier's failure-rate data and the repair time measured at acceptance.

```yaml
# fabric-acceptance: illustrative defaults, adapt to the contract
name: fabric-acceptance
status: illustrative
contracted:
  nic_gbit_per_s: 400               # Gb/s per NIC
  nics_per_node: 8
  scale_up_domain_gpus: 8
  scale_up_gbyte_per_s_per_gpu: null  # GB/s; copy from the datasheet, state the direction
  direction_convention: bidirectional
  oversubscription: null            # state per tier; check against the order
  topology: null                    # for example fat tree or rail-optimised
software:
  nccl_version: null                # record it; compare results at one version only
  nccl_algo: default                # or the NCCL_ALGO value, if set
tests:
  allreduce:
    tool: nccl-tests all_reduce_perf
    command: "mpirun -np <ranks> -N <gpus_per_node> ./build/all_reduce_perf -b 1M -e 16G -f 2 -g 1 -n 20 -w 5 -c 1"
    scales_gpus: [8, 64, 256, full]
    pass: multi-node busbw >= 0.80 * nics_per_node * nic_gbit_per_s / 8 at 16G  # GB/s
    stretch: 0.90 times the same ceiling
    anchor: source 595, E4, one operator, 88.6 to 91.8 percent
  alltoall:
    tool: nccl-tests alltoall_perf  # same flags; confirm the binary name in the build
    scales_gpus: [8, 64, 256, full]
    pass: busbw >= 0.80 * supplier demonstrated figure at the same scale
  repeat:
    runs: 5
    pass: (max - min) / median of busbw <= 0.05
  concurrent_jobs:
    jobs: 2
    pass: busbw >= 0.90 * isolated busbw
  failure_injection:
    cases: [link, nic, switch]
    pass: recovery_seconds <= 300   # judgement, set from the contract
service:
  spares_on_site: [optical_module, cable, nic]
  spares_basis: supplier failure-rate data; interruption counts are only a proxy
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
| **Mode 4 Built AI applications** | Where a buyer can begin to choose: whether the model fits one scale-up domain decides whether a scale-out network is needed at all (the book's reading). |
| **Mode 5 Autonomous production agents** | Sustained volume on fixed estates; availability and the failure domain of the fabric matter as much as bandwidth. |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has no data centre of its own and runs its assistants on a regional shared-services platform and a public cloud contract, so the platform operator chooses the accelerator and the fabric; the node is taken here as one 8-accelerator node. Nordvik's lever is the record: it asks the operator to state the scale-up domain and the scale-out arrangement for each assistant and contracts for them. For its W2 and W3 work the question is whether the model and its KV cache fit one domain (Chapters 9 and 14); a replica that spans domains is a cost that Nordvik must ask the operator about. Its heaviest work uses a national or EuroHPC allocation, where the system fixes the fabric. The fragment records the request against its ledger target TKL-NR-1101.

```yaml
# Illustrative fabric requirement for Nordvik Region, attached to its ledger target
fabric_requirement:
  ledger_entry: TKL-NR-1101
  status: illustrative
  workloads: [W2, W3]
  provider: regional shared-services platform and public cloud contract
  asked_of_operator:
    scale_up_domain_gpus: 8            # illustrative single node
    scale_out_arrangement: stated per assistant
  rule: model and KV cache must fit one scale-up domain; otherwise ask the operator to state the cross-domain fabric
  heavy_work: national or EuroHPC allocation, fabric fixed by the host system
```

**Hansa Mutual** runs a research cluster for W1, used by actuarial research and Group Quantitative Research, where the fabric matters, and a fixed-size inference estate in German colocation. For the estate, assume a model whose weights and KV cache fit within one 8-accelerator domain (illustrative), so each replica sits in one domain. The research cluster takes the acceptance test above, with thresholds agreed with the supplier before purchase, and its third-party risk manager records the scale-up fabric and the scale-out supplier as separate dependencies (Chapters 12 and 20).

```yaml
# Illustrative fabric requirement for Hansa Mutual, attached to its ledger target
fabric_requirement:
  ledger_entry: TKL-HM-1101
  status: illustrative
  workload: W1 (research cluster)
  acceptance: fabric-acceptance (practical guide of Chapter 11)
  dependencies:
    scale_up_fabric: bound to the accelerator vendor
    scale_out_fabric: second source to be assessed (Chapters 12 and 20)
  inference_estate: one replica per scale-up domain (colocation, Germany; assumed model fits one 8-accelerator domain)
  cluster_size: set in Chapter 25
```

## Summary

This chapter tested **T0** and **T5** through **L3 Interconnect**, **W1 Train** and, as an argument, **W3 Decode**. In the same-vendor datasheets read, scale-up bandwidth per accelerator is 6 to 18 times scale-out (9 to 18 for GB200, by NIC), as peak specifications (E3). The scale-up domain sets which parallelism is affordable: tensor parallelism stays inside it, and expert parallelism stays inside where the domain is large enough and otherwise crosses the network at a cost. For W3 Decode this is an argument without a decode measurement, and the 1.55 ratio of the worked example is an unoverlapped estimate, not a prediction of a training step.

For **T0** the evidence is mixed, and the chapter tests only part of it. The fabric is a design constraint at every generation read, and scale-up bandwidth per accelerator in the NVIDIA rows rose 3.3 times from H100 to Vera Rubin, but whether the fabric became the binding constraint over the generations needs the arithmetic comparison of Chapters 4 to 6 and is not tested here, and the present-limit part of T0 belongs to Chapters 16 to 19. That the fabric is the binding constraint of leading deployments is open. Against it, network faults were 42 of 419 unexpected interruptions in Llama 3, and NVIDIA reports scaling efficiency above 97 per cent from 256 to 1,024 GPUs on Vera Rubin (Table 11.5; E4, relative to the 256-GPU result, one model). For it, MegaScale's ablation attributes 6.2 of 17.6 points of MFU to communication overlap, and two operators raised throughput by changing routing and topology (HPN 14.9 per cent, enhanced ECMP with queue-pair scaling up to 40 per cent on all-reduce), all E4. Communication design moves MFU by several points in at least one builder's ablation; the gaps between reports are not decomposed, and none isolates the fabric from the schedule. Ethernet carrying scale-out for a frontier training run is *observable* at one operator, with parity claimed and not compared; Ethernet displacing InfiniBand, and open Ethernet scale-up displacing proprietary scale-up fabrics, are *speculation*. Tomahawk Ultra is described as shipping by its vendor and Gaudi 3 uses Ethernet ports under a vendor protocol, while Helios is announced and its shipment is not verified; none has an independent result, and a same-workload measurement against NVLink would settle it.

For **T5** the evidence supports the dependency and leaves its effect open. No European scale-up fabric was found in the sources searched; Bull's BXI is the only European product-level interconnect, and the European systems named run NVIDIA InfiniBand or HPE Slingshot. No effect on delivery or cost was measured. What stays open is how much of the lost utilisation in large clusters is the network; the acceptance test measures the fabric against the contract and is an input to that question, not a measurement of it. Chapter 12 turns from the fabric to the systems and software that sit on it.

## Sources
1. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture. ([3, Nordqvist, 2026](29_references.md#source-3))
2. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture. ([8, Nordqvist, 2026](29_references.md#source-8))
3. **NVIDIA (n.d.).** *NVIDIA GB200 NVL72.* NVIDIA. ([47, NVIDIA, n.d.](29_references.md#source-47))
4. **NVIDIA (n.d.).** *NVIDIA NVLink and NVLink Switch.* NVIDIA. ([567, NVIDIA, n.d.](29_references.md#source-567))
5. **NVIDIA (n.d.).** *NVIDIA Vera Rubin NVL72.* NVIDIA. ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153))
6. **NVIDIA (n.d.).** *NVIDIA NVLink Fusion.* NVIDIA. ([568, NVIDIA, n.d.](29_references.md#source-568))
7. **UALink Consortium (n.d.).** *Specifications.* UALink Consortium. ([569, UALink Consortium, n.d.](29_references.md#source-569))
8. **UALink Consortium (n.d.).** *Frequently Asked Questions.* UALink Consortium. ([570, UALink Consortium, n.d.](29_references.md#source-570))
9. **UALink Consortium (2025).** *UALink Consortium in 2025: A Year of Breakthrough Innovation and Industry Momentum* (blog post, 17 December 2025). UALink Consortium. ([571, UALink Consortium, 2025](29_references.md#source-571))
10. **UALink Consortium (2026).** *Alibaba's Panjiu AL144: Advancing Open AI Scale-Up with UALink* (blog post, 29 October 2026). UALink Consortium. ([572, UALink Consortium, 2026](29_references.md#source-572))
11. **AMD (2026).** *Introducing AMD CDNA 5 Architecture: Enabling the Future of Frontier AI With the AMD Helios Rackscale Solution* (white paper). Advanced Micro Devices. ([162, AMD, 2026](29_references.md#source-162))
12. **AMD (2025).** *AMD Instinct MI300X Data Sheet.* Advanced Micro Devices. ([49, AMD, 2025](29_references.md#source-49))
13. **AMD (2026).** *AMD Instinct MI355X GPU Brochure.* Advanced Micro Devices. ([48, AMD, 2026](29_references.md#source-48))
14. **Jouppi et al. (2023).** *TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings.* Proceedings of the 50th Annual International Symposium on Computer Architecture (ISCA '23), doi:10.1145/3579371.3589350; arXiv:2304.01433. ([92, Jouppi et al., 2023](29_references.md#source-92))
15. **Google Cloud (2026).** *TPU7x (Ironwood)* (Cloud TPU documentation, last updated 2026-12-02). Google Cloud. ([216, Google Cloud, 2026](29_references.md#source-216))
16. **AWS (n.d.).** *Amazon EC2 Trn3 UltraServers.* Amazon Web Services. ([573, AWS, n.d.](29_references.md#source-573))
17. **Mann (2025).** *With Tomahawk Ultra, Broadcom asks who needs UALink when there's Ethernet?* The Register, 15 July 2025. ([574, Mann, 2025](29_references.md#source-574))
18. **Intel (2025).** *Intel Gaudi 3 AI Accelerator* (technical paper, March 2025, V1 Rev. 2). Intel. ([171, Intel, 2025](29_references.md#source-171))
19. **Broadcom (2025).** *Broadcom Ships Tomahawk Ultra: Reimagining the Ethernet Switch for HPC and AI Scale-up* (press release, 15 July 2025). Broadcom. ([575, Broadcom, 2025](29_references.md#source-575))
20. **OCP (2026).** *OCP ESUN: Network Operator Requirements, Base Specification 1.0* (effective 9 February 2026). Open Compute Project Foundation. ([576, OCP, 2026](29_references.md#source-576))
21. **Grattafiori et al. (2024).** *The Llama 3 Herd of Models* (arXiv:2407.21783, v3). arXiv. ([15, Llama Team, 2024](29_references.md#source-15))
22. **NVIDIA (n.d.).** *NVIDIA DGX GB200.* NVIDIA. ([577, NVIDIA, n.d.](29_references.md#source-577))
23. **Broadcom (n.d.).** *The Future of AI Infrastructure: Why Ethernet and Optical Connectivity Are Redefining Scale-Up Networks* (article by A. Khamisy). Broadcom. ([578, Broadcom, n.d.](29_references.md#source-578))
24. **Gangidi et al. (2024).** *RDMA over Ethernet for Distributed AI Training at Meta Scale.* ACM SIGCOMM '24, 4-8 August 2024, Sydney. DOI 10.1145/3651890.3672233. ([579, Gangidi et al., 2024](29_references.md#source-579))
25. **Qian et al. (2024).** *Alibaba HPN: A Data Center Network for Large Language Model Training.* ACM SIGCOMM '24, 4-8 August 2024, Sydney. ([580, Qian et al., 2024](29_references.md#source-580))
26. **Thakur, Rabenseifner & Gropp (2005).** *Optimization of Collective Communication Operations in MPICH.* International Journal of High Performance Computing Applications 19(1): 49-66. ([581, Thakur et al., 2005](29_references.md#source-581))
27. **Patarasuk & Yuan (2009).** *Bandwidth optimal all-reduce algorithms for clusters of workstations.* Journal of Parallel and Distributed Computing 69(2): 117-124. ([582, Patarasuk & Yuan, 2009](29_references.md#source-582))
28. **NVIDIA (n.d.).** *NCCL Tests: Performance (algorithm bandwidth and bus bandwidth).* NVIDIA/nccl-tests, doc/PERFORMANCE.md. ([583, NVIDIA, n.d.](29_references.md#source-583))
29. **Narayanan et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* SC '21 (arXiv:2104.04473v5). ([210, Narayanan et al., 2021](29_references.md#source-210))
30. **DeepSeek-AI (2025).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437v2 (technical report, preprint). ([22, DeepSeek-AI, 2024](29_references.md#source-22))
31. **Kim et al. (2008).** *Technology-Driven, Highly-Scalable Dragonfly Topology.* 35th International Symposium on Computer Architecture (ISCA 2008). ([584, Kim et al., 2008](29_references.md#source-584))
32. **Al-Fares et al. (2008).** *A Scalable, Commodity Data Center Network Architecture.* ACM SIGCOMM '08, 17-22 August 2008, Seattle. ([585, Al-Fares et al., 2008](29_references.md#source-585))
33. **Ultra Ethernet Consortium (2026).** *Ultra Ethernet Specification, version 1.1 (released 12 October 2026).* ([586, Ultra Ethernet Consortium, 2026](29_references.md#source-586))
34. **Ultra Ethernet Consortium (2026).** *Ultra Ethernet Specification 1.1 Release Notes (with document version history).* ([587, Ultra Ethernet Consortium, 2026](29_references.md#source-587))
35. **Linux Foundation (2025).** *UEC Launches Spec 1.0 Transforming Ethernet for AI and HPC at Scale (press release, 11 June 2025).* ([588, Linux Foundation, 2025](29_references.md#source-588))
36. **EANTC (2026).** *EANTC Transport & Cloud Networks Interop Test Report 2026: Ultra Ethernet Consortium (UEC).* ([589, EANTC, 2026](29_references.md#source-589))
37. **NVIDIA (2026).** *NVIDIA Quantum-X800 InfiniBand Switches: Datasheet.* ([590, NVIDIA, 2026](29_references.md#source-590))
38. **NVIDIA (n.d.).** *NVIDIA ConnectX InfiniBand Adapters (product page: ConnectX-7, ConnectX-8, ConnectX-9).* ([591, NVIDIA, n.d.](29_references.md#source-591))
39. **NVIDIA (2026).** *NVIDIA Spectrum-X Ethernet (product page).* ([592, NVIDIA, 2026](29_references.md#source-592))
40. **NVIDIA (n.d.).** *Key Components of the DGX SuperPOD (reference architecture, DGX H100).* ([593, NVIDIA, n.d.](29_references.md#source-593))
41. **Broadcom (2026).** *Broadcom Now Shipping World's First 102.4 Tbps Switch in Production Volume (press release, 12 March 2026).* ([594, Broadcom, 2026](29_references.md#source-594))
42. **Affaticati et al. (2025).** *Performance at Scale: The Role of Interconnects in Azure HPC & AI Infrastructure.* Microsoft Tech Community, Azure HPC blog, 25 June 2025. ([595, Affaticati et al., 2025](29_references.md#source-595))
43. **NVIDIA (2022).** *NVIDIA Hopper Architecture In-Depth.* NVIDIA Technical Blog, 22 March 2022. ([146, Andersch et al., 2022](29_references.md#source-146))
44. **NVIDIA (n.d.).** *Overview of NCCL, NCCL 2.32.3 documentation.* ([596, NVIDIA, n.d.](29_references.md#source-596))
45. **AMD (2026).** *Resilient Scale-Up Networking Built for Production AI* (blog post, 23 July 2026). Advanced Micro Devices. ([597, AMD, 2026](29_references.md#source-597))
46. **UALink Consortium (2026).** *From Specification to Silicon: See UALink in Action at AI Infra Summit* (blog post, 31 August 2026). UALink Consortium. ([598, UALink Consortium, 2026](29_references.md#source-598))
47. **UALink Consortium (2026).** *What's Next for UALink: 400G Data-Rate, Optical Interconnects, End-to-End Resiliency and Richer Management Features* (blog post, 2 September 2026). UALink Consortium. ([599, UALink Consortium, 2026](29_references.md#source-599))
48. **AWS (n.d.).** *Trainium3 Architecture* (AWS Neuron documentation). Amazon Web Services. ([231, AWS, 2026](29_references.md#source-231))
49. **Chowdhery et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 v5, 5 October 2022; published in Journal of Machine Learning Research 24(240):1-113, 2023. ([17, Chowdhery et al., 2022](29_references.md#source-17))
50. **Jiang et al. (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs.* 21st USENIX Symposium on Networked Systems Design and Implementation (NSDI 24), Santa Clara, April 2024, pp. 745-760 (text read as arXiv:2402.15627 v1). ([600, Jiang et al., 2024](29_references.md#source-600))
51. **MLCommons (2026).** *MLCommons Releases MLPerf Training v6.1 Results, Spotlighting Recent Advances in AI Training* (16 November 2026). ([35, MLCommons, 2026](29_references.md#source-35))
52. **MLCommons (2026).** *Supplemental Results Discussion for MLPerf Training v6.1* (submitter statements; "do not reflect the opinions or views of MLCommons"). ([601, MLCommons, 2026](29_references.md#source-601))
53. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1.* NVIDIA Technical Blog, 16 November 2026. ([182, NVIDIA, 2026](29_references.md#source-182))
54. **NVIDIA (2025).** *NVIDIA Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AI Factories to Millions of GPUs.* Press release, GTC, 18 March 2025. ([452, NVIDIA, 2025](29_references.md#source-452))
55. **NVIDIA (2025).** *Scaling AI Factories with Co-Packaged Optics for Better Power Efficiency.* NVIDIA Technical Blog, 18 August 2025. ([602, NVIDIA, 2025](29_references.md#source-602))
56. **NVIDIA (2026).** *Scaling Power-Efficient AI Factories with NVIDIA Spectrum-X Ethernet Photonics.* NVIDIA Technical Blog, 6 January 2026. ([603, NVIDIA, 2026](29_references.md#source-603))
57. **Beeler (2026).** *NVIDIA Spectrum-X Ethernet Photonics Enters Full Production with 4x Fewer Lasers and a Five-Vendor CPO Supply Chain.* StorageReview, 15 August 2026. ([604, Beeler, 2026](29_references.md#source-604))
58. **TechTarget (2026).** *Lambda puts Nvidia photonics to work in 10,000-GPU AI cluster.* TechTarget News, 17 November 2026. ([605, TechTarget, 2026](29_references.md#source-605))
59. **Broadcom (2025).** *Broadcom Showcases Industry-Leading Quality and Reliability of Co-Packaged Optics.* Press release, 1 October 2025 (text read in the Finviz copy of the release). ([606, Broadcom, 2025](29_references.md#source-606))
60. **The Next Platform (2025).** *The Third Time Will Be The Charm For Broadcom Switch Co-Packaged Optics.* 17 October 2025. ([607, The Next Platform, 2025](29_references.md#source-607))
61. **Moore (2025).** *A Crucial Optical Technology Has Finally Arrived* (IEEE Spectrum, 25 March 2025; page title "Nvidia Unveils Game-Changing Optical Network Switch"). IEEE Spectrum. ([608, Moore, 2025](29_references.md#source-608))
62. **IEEE (2024).** *IEEE P802.3df 400 Gb/s and 800 Gb/s Ethernet Task Force* (task force page: IEEE Std 802.3df-2024 approved 16 February 2024). ([609, IEEE, 2024](29_references.md#source-609))
63. **IEEE (2024).** *Adopted IEEE P802.3dj Objectives* (14 March 2024). ([610, IEEE, 2024](29_references.md#source-610))
64. **IEEE (2026).** *IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet: 2nd Standards Association recirculation ballot results* (e-mail of 17 August 2026, IEEE 802.3 B400G reflector). ([611, IEEE, 2026](29_references.md#source-611))
65. **SemiAnalysis (2024).** *Nvidia's Optical Boogeyman: NVL72, InfiniBand Scale Out, 800G and 1.6T Ramp.* 25 March 2024 (paywalled in part). ([612, SemiAnalysis, 2024](29_references.md#source-612))
66. **NVIDIA (2024).** *NVIDIA GB200 NVL72 Delivers Trillion-Parameter LLM Training and Real-Time Inference.* NVIDIA Technical Blog, 18 March 2024. ([613, NVIDIA, 2024](29_references.md#source-613))
67. **Forschungszentrum Jülich, Jülich Supercomputing Centre (2026).** *JUPITER Technical Overview* (last updated 26 June 2026). ([524, Forschungszentrum Jülich & Jülich Supercomputing Centre, 2026](29_references.md#source-524))
68. **EuroHPC JU (2025).** *Contract signed for Alice Recoque, Europe's new exascale supercomputer* (18 November 2025). ([265, EuroHPC JU, 2025](29_references.md#source-265))
69. **CSC / LUMI (n.d.).** *LUMI supercomputer and LUMI-AI* (project page). ([614, CSC / LUMI, n.d.](29_references.md#source-614))
70. **LUMI (n.d.).** *LUMI documentation: Hardware.* ([615, LUMI, n.d.](29_references.md#source-615))
71. **CINECA (n.d.).** *LEONARDO: HPC system.* ([616, CINECA, n.d.](29_references.md#source-616))
72. **Bull (n.d.).** *BullSequana Exascale Interconnect (BXI V3).* Product page. ([617, Bull, n.d.](29_references.md#source-617))
73. **Martinelli et al. (2026).** *NET4EXA: Pioneering the Future of Interconnects for Supercomputing and AI.* arXiv:2601.19413 v1, 27 January 2026 (preprint). ([618, Martinelli et al., 2026](29_references.md#source-618))
74. **Nokia (2025).** *Nokia completes acquisition of Infinera to create innovation powerhouse in optical networks, with the scale to power the data center revolution.* Press release, Espoo, 28 February 2025. ([619, Nokia, 2025](29_references.md#source-619))
75. **Nokia (2025).** *NVIDIA and Nokia to pioneer the AI platform for 6G.* Press release, Espoo, 28 October 2025. ([620, Nokia, 2025](29_references.md#source-620))
76. **STMicroelectronics (2026).** *STMicroelectronics enters high-volume production of its industry-leading silicon photonics platform to support AI infrastructure demand.* Press release, Geneva, 9 March 2026 (read in the Finviz copy). ([621, STMicroelectronics, 2026](29_references.md#source-621))
77. **NVIDIA (2026).** *Europe Unveils a Record 35 New NVIDIA AI Supercomputers.* Press release, 22 June 2026. ([622, NVIDIA, 2026](29_references.md#source-622))
78. **EuroHPC JU (n.d.).** *AI Factories.* ([623, EuroHPC JU, n.d.](29_references.md#source-623))
79. **The Register (2025).** *UALink 200G 1.0 specification* (news report, 8 April 2025). The Register. ([1288, The Register, 2025](29_references.md#source-1288))
80. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027.* Press release, 17 November 2026. ([125, NVIDIA, 2026](29_references.md#source-125))
