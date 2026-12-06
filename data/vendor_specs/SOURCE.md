# vendor_specs: source notes for tidy.csv

Source numbers: the `source_id` values are the canonical numbers of `docs/29_references.md`. The researchers' provisional keys were converted on 2026-12-06 by matching each source's address (key to address from `research/claims_15.md` and `research/bibliography_15.md`; table in `research/final_report_G6.md`). `unlisted:<address>` marks a source that is in no bibliography entry yet: the Cloud TPU v4 blog post that describes v4 pod slices as available (C1571 in the ledger), cited in the notes of the TPU v4 row: https://cloud.google.com/blog/products/compute/google-unveils-worlds-largest-publicly-available-ml-cluster.

Retrieved 2026-12-04 by the Chapter 15 research pass (prefix C15C). Every row is a vendor specification (E3): a peak figure, not a result. Blank means the source opened does not state the value. Claim IDs refer to the C15C rows of research/claims_15.md.

Conventions
- Dense vs sparse: NVIDIA pages list FP16/BF16/FP8 'with sparsity' (page footnote); dense columns for H100, H200, B200, B300 FP8/FP16 and GB200/GB300 are half the listed sparse figure, per the footnote 'Dense is 1/2 sparse spec shown' (HGX, GB200 NVL72 pages) and the same halving in AMD footnote MI325-002. Where the vendor lists the dense figure itself (FP4 on HGX B200 72 PFLOPS, HGX B300 108 PFLOPS, NVL72 720 and 1,080 PFLOPS; AMD 'peak theoretical' columns; Google tables) it is copied.
- 'Derived' per-GPU values divide a stated 8-GPU (HGX) or 72-GPU (NVL72) total by the GPU count. They are the researcher's arithmetic, not vendor-stated per-chip figures.
- Google lists no sparsity assumption on its TPU pages; values are recorded as printed.
- scaleup_bw_gb_s: NVIDIA NVLink figure per GPU as printed (V100 300; A100 600; H100/H200 900; Blackwell 1,800). AMD: links x per-link rate (computed). Google: bidirectional ICI per chip as printed.
- tdp_w: vendor maximum thermal design power or maximum TBP. Blank for Blackwell, TPUs and Rubin: no per-chip figure was stated on the pages opened.

Per-row place in source (id: location)
- V100 SXM2 (source 539, C15C-01): datasheet 'Specifications' table, column SXM2: Tensor Performance 125 TFLOPS, GPU Memory 32GB/16GB HBM2, Memory Bandwidth 900GB/sec, Interconnect Bandwidth 300GB/sec, Max Power Consumption 300 W. © 2018.
- A100 SXM 80GB (source 737, C15C-02): datasheet 'A100 Tensor Core GPU specifications' table, SXM 80GB column: FP16 Tensor Core 312 TFLOPS | 624 TFLOPS* (*with sparsity), GPU memory bandwidth 2,039GB/s, TDP 400W, NVLink 600GB/s. © 2021.
- H100 SXM (source 43, C15C-03): product page specification table, column H100 SXM: GPU Memory 80GB, 3.35TB/s, FP16 Tensor Core 1,979 teraFLOPS*, FP8 3,958 teraFLOPS*, TDP up to 700W, NVLink 900GB/s; '* With sparsity'.
- H200 SXM (source 148, C15C-04): product page table: 141GB, 4.8TB/s, FP16 1,979 TFLOPS (footnote 2 'With sparsity'), up to 700W, NVLink 900GB/s; footnote 1 'Preliminary specifications'.
- HGX B200 / B300 (source 44, C15C-05): product page 'HGX B300 | HGX B200' table: FP4 144 PFLOPS | 72 PFLOPS dense (B200), 144 | 108 (B300); FP8/FP6 72 PFLOPS (footnote 2 sparse); FP16/BF16 36 PFLOPS (footnote 2); total memory 2.1 TB / 1.4 TB; NVLink GPU-to-GPU 1.8 TB/s; footnote 4 'shipping now'. B200 memory 1,440 GB and 64 TB/s: DGX B200 page (source 45, C15C-06), 'Total GPU memory'.
- GB200 NVL72 (sources 47, 149, C15C-07 and C15C-08): product page specifications table (NVL72 column and superchip column); rack ~120 kW from DGX GB rack system user guide, 'Power Shelves'.
- GB300 NVL72 (source 151, C15C-09): product page table: FP4 1440 | 1080 PFLOPS (footnotes 1 and 2), FP8/FP6 720 PFLOPS, FP16/BF16 360 PFLOPS, GPU memory 20 TB, up to 576 TB/s, NVLink 130 TB/s.
- Vera Rubin NVL72 per GPU (source 153, C15C-16): product page, 'NVIDIA Rubin GPU' column.
- MI300X (source 49, C15C-10): datasheet 'AI peak theoretical performance' (FP16 1307.4 / 2614.9 with sparsity; FP8 2614.9 / 5229.8) and Specifications (192 GB HBM3, 5.3 TB/s, 7x 128 GB/s, Maximum TBP 750W).
- MI325X (source 160, C15C-11): datasheet same table layout (256 GB HBM3E, 6 TB/s, 7x 128 GB/s, 1000W).
- MI355X (source 48, C15C-12): datasheet: FP16 matrix 2.5166 PFLOPS, OCP-FP8 5.0332, MXFP4 10.0663, 288 GB HBM3E, 8 TB/s, 7 x 144 GB/s, Maximum TBP 1400W.
- TPU v4 (source 220, C15C-13): docs 'System architecture' table: Peak compute per chip 275 teraflops (bf16 or int8), HBM2 32 GiB 1200 GBps, measured power 90/170/192 W.
- TPU v5p, v6e, TPU7x (sources 544, 546, C15C-14 and C15C-15): docs TPU7x page comparison table (BF16, FP8, HBM GiB, HBM GBps, ICI GBps); v6e INT8 1836 from the v6e docs page; v5p 95 GiB user-allocatable of 96 GiB physical (note under table).
- year_ga: see claim rows C15C-17 to C15C-25 for the dated statements; years rest on vendor statements and are labelled where the statement is a plan ('expected', 'on track').
