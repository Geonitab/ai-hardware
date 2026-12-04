# Proposition map: Chapter 11, Interconnect

Ledger IDs are those of `research/claims_11.md`. "Supports" are the rows the text rests on; "Weakens" are rows that limit, contradict or qualify the proposition and are carried into the text.

## P1. Two tiers: scale-up bandwidth is 6 to 18 times scale-out in the same datasheets
- Supports: C11-A10, A11 (Rubin 3 against 0.45 TB/s), C11-A25, A27 (MI455X 3.6 against 0.6), C11-A40 (Gaudi 3, 21 against 3 ports; ratio 7 derived), C11-A01, A02, A48 (GB200 1.8 TB/s against one 400 Gb/s NIC; ratio 18 derived), C11-A05, A06, A07, C11-B63 (direction convention), C11-A08, A29, A30, A28 (8-GPU domains), C11-A12, A13, A14, A26, A49 (Vera Rubin, NVLink Fusion, Helios), C11-A31, A38 (TPU v4, TPU7x), C11-A39, A52 (Trn3), C11-A15 to A24, A50 (UALink status and plans), C11-A46 (The Register, 72-socket remark), C11-C29, C11-C31, C11-C53 (GB200 and Rubin in use, copper).
- Weakens or qualifies: C11-A13 (3.6 TB/s and 260 TB/s against 3 TB/s and 216 TB/s), C11-A28 against A30 (153 against 144 GB/s), C11-A39 against A52 (2 against 2.56 TB/s), C11-A02 (direction not stated), C11-B38 and C11-C19 (ratio 3.2 on an export-restricted part), C11-A22 and A24 (no UALink product), C11-A25 (UALoE not shown to interoperate with UALink 1.0).

## P2. The scale-up domain sets the parallelism; for W3 Decode, limits follow the domain size (argued)
- Supports: C11-B33, B34, B35 (Megatron-LM volumes, node boundary, bisection figures), C11-B10, A45 (Llama 3 ordering), C11-B38, B40, C11-C19, C20 (DeepSeek-V3 two-tier design, 20 of 132 SMs), C11-A43, A42 (ESUN rationale), C11-A26 (72 GPUs, 31 TB), C11-B61 (512 XPUs single hop, vendor claim).
- Weakens or qualifies: C11-B39 (communication fully hidden, near-zero overhead), C11-B19 (largest collective stays at hundreds of GPUs), C11-B67 (careful partitioning keeps communication off the critical path), C11-B34 limitation (node boundary moves with larger domains). No ledger row measures decode against domain size; the W3 step is the book's inference and is said to be so.

## P3. Collective cost is predictable from a simple model and a measured bus bandwidth
- Supports: C11-B24, B25, B26 (alpha-beta, ring, halving and doubling), C11-B27, B28 (bandwidth-optimal bound), C11-B29, B30, B31 (algbw, busbw, factors), C11-B32 (collectives), C11-B64, B65 (Azure measurements), C11-B66 (worked example, recomputed: 0.509 s and 0.790 s, ratio 1.55, hierarchical 0.69 s), C11-B11 (latency up to tens of microseconds).
- Weakens or qualifies: C11-B66 limitation (16 GB measured, 140 GB assumed; sharding), C11-B29 limitation (NVLS or in-network reduction can exceed link rate), C11-B64 limitation (operator-run, one message size, table values read through a fetch tool), C11-B24 limitation (no contention).

## P4. Measured utilisation bounds cluster size; the network is not the main cause of lost time
- Supports: C11-B06, B68, C11-C04, C05 (Llama 3 MFU), C11-B07, B08, B09, B12, C11-C06, C07, C08 (interruptions, counts, straggler), C11-C12, C14 (PaLM), C11-B35, C11-C15 (Megatron-LM), C11-C21, C23, C25 (MegaScale), C11-C18 (DeepSeek-V3, no MFU), C11-C28 (MLPerf v6.1).
- Weakens or qualifies: C11-B08 (Table 5 inconsistency: 148 of 419 is 35.3 per cent against 30.1 printed; 268 of 419 is 64.0 per cent against 58.7), C11-C14 (PaLM team compiled the other MFU figures), C11-C28 (fabric not stated), C11-B22 (Alibaba: network faults matter by design), C11-B09 (watchdog timeouts may include network causes).

## P5. Congestion and load balancing, not raw bandwidth, decide the tail
- Supports: C11-B03, B04, B05 (Meta Clos, 16 flows, no DCQCN), C11-B13, B14, B15, B16, B17, B18 (SIGCOMM paper), C11-B20, B21, B22, B23 (Alibaba HPN), C11-B41 (fat tree), C11-B42 (dragonfly), C11-B43, A31 to A36 (TPU v4, OCS), C11-B47, B48 (Ultra Ethernet spraying), C11-B51, B52, B54, B55, B56, B58, B60, B61, B62, C11-C47 (hardware record), C11-C54, C58 (JUPITER, LEONARDO dragonfly).
- Weakens or qualifies: C11-B16 (TE against E-ECMP depends on capacity), C11-B23 (operator comparison against its own earlier design), C11-B57 (NVIDIA 1.6x, no method), C11-B47 (no measured effect of spraying), C11-A36 (2023 comparison against A100-era InfiniBand by a competitor).

## P6. Counter-position: Ethernet will make proprietary fabrics obsolete
- For: C11-B02, C11-C02 (RoCE and InfiniBand tuned to equivalent performance), C11-C32 (Ethernet entries in MLPerf v6.1), C11-B44, B45, B46, B48 (UEC 1.0 to 1.1, Unified Local profile), C11-B61 (Tomahawk 6), C11-A41, A53 (Tomahawk Ultra, Broadcom argument), C11-A42, A43 (ESUN), C11-A40 (Gaudi 3), C11-A25 (UALoE over Ethernet signalling).
- Against or open: C11-B50 (EANTC narrow test), C11-A42 (requirements, not wire protocol), C11-A14 (NVLink Fusion), C11-B57 (NVIDIA sells Ethernet), C11-A44 (Llama 3 is scale-out with 8-GPU NVLink), C11-A46 and A21 (competitive claims), C11-C30 (fabric of the largest MLPerf run not stated). Note: C11-C10 states that MegaScale and MLPerf v6.1 also used Ethernet; open issues 7 and 13 say the transport is not stated for either, so the chapter does not use that part of C11-C10.

## P7. Optics set the next limit; evidence is vendor-heavy
- Supports: C11-C52, C53 (copper), C11-A17, A51, A23, A53 (UALink copper, UALink 3.0 scoping, AL144, Broadcom), C11-C47, C48, C49 (802.3df, 802.3dj objectives and ballot), C11-C50 (LPO), C11-C34, C35, C36, C37, C38, C39, C40, C41, C42 (NVIDIA CPO claims, drift, availability, Lambda), C11-C43, C44 (Broadcom, Meta flap-free hours), C11-C46 (Ian Buck 10 per cent), C11-C24 (MegaScale link flapping).
- Weakens or qualifies: C11-C35 against C11-C37 (63x against 64x), C11-C36 and C11-C38 (3.5x to 5x without explanation; availability slips), C11-C41, C42 (trade press, microbenchmark, serviceability), C11-C43 against C11-C44 (units), C11-C46 (vendor executive, E5), C11-C49 (final approval unconfirmed). Not known and said so: copper reach in metres, optics power share, optics failure rate.

## P8. Europe and T5: no European scale-up fabric; the fabric is a lock-in layer
- Supports: C11-C54, C58 (JUPITER, LEONARDO InfiniBand), C11-C56, C57 (LUMI Slingshot, LUMI-AI), C11-C59 (Alice Recoque, BXI v3), C11-C60, C61, C69 (Bull, NET4EXA, no European scale-up fabric), C11-C63 (Chips Act, photonics), C11-C64, C65, C66 (Nokia, ST), C11-C67, C68 (NVIDIA 90 per cent claim, AI factories), C11-C40 (supply-chain names).
- Weakens or qualifies: C11-C60 (marketing), C11-C61 (BXIv3 third-party chip, FPGA NIC), C11-C67 (vendor claim without denominator), C11-C69 (absence in sources searched is not proof of absence), C11-C64 (date from the address of the release).

## Ledger IDs cited in the chapter
C11-A01, A02, A05, A06, A07, A08, A12, A13, A14, A15, A17, A18, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A38, A39, A40, A41, A42, A43, A44, A45, A46, A48, A49, A50, A51, A52, A53;
C11-B01, B02, B03, B04, B05, B06, B07, B08, B09, B10, B11, B12, B13, B14, B15, B16, B17, B19, B20, B21, B22, B23, B24, B25, B26, B27, B29, B30, B31, B32, B33, B34, B35, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B50, B51, B52, B54, B55, B56, B57, B58, B60, B61, B62, B63, B64, B65, B66, B67, B68;
C11-C02, C04, C05, C06, C07, C08, C12, C14, C15, C18, C19, C20, C21, C23, C24, C25, C28, C29, C31, C32, C34, C35, C36, C37, C38, C39, C40, C41, C42, C43, C44, C46, C47, C48, C49, C50, C52, C53, C54, C56, C57, C58, C59, C60, C61, C63, C64, C65, C66, C67, C68, C69.
Derived in the chapter (author's arithmetic, computed with Python in the scratchpad): ratios of Table 11.1 (6.7, 6.0, 7.0, 18), 15.2 per cent (20 of 132 SMs), 810 GB and 11 GPUs (405 x 10^9 parameters at 2 bytes against 80 GB), Table 11.4 (0.509 s, 0.790 s, ratio 1.55), latency terms (20.5 ms, 0.2 ms, 5.6 microseconds), 89 to 92 per cent of the NIC ceiling, 0.69 s hierarchical term, 42 of 419 (10.0 per cent), 148 of 419 (35.3 per cent), 268 of 419 (64.0 per cent), 7.8 interruptions a day (3.1 hours apart), 19 minutes per interruption at 90 per cent effective time, 2.6 interruptions for 1,024 GPUs in 54 days, 144 x 72 = 10,368 hosts, k = 64 gives 65,536 hosts.
