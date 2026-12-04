**SIMT (single-instruction, multiple-threads)** — The execution model of NVIDIA GPUs in which one instruction controls many independent threads, each able to branch, executed in groups of 32; full efficiency requires that the threads of a group take the same path (Chapter 4).

**Warp** — The group of 32 threads that a streaming multiprocessor schedules and executes together under SIMT; the size has been 32 in NVIDIA's documentation from 2008 to 2026 (Chapter 4).

**Streaming multiprocessor (SM)** — The replicated unit of a GPU that holds the registers, the combined L1 cache and shared memory, the schedulers and the tensor cores, and on which all threads of a thread block run (Chapter 4).

**Thread block and thread block cluster** — A group of threads that run on one SM and share on-chip memory, and (from compute capability 9.0) a group of blocks with a shared level between block and grid (Chapter 4).

**Tensor core** — The hardware unit that performs a small matrix multiply-accumulate, D = A x B + C, as one operation; its supported formats widened from FP16 on Volta to FP4 on Blackwell (Chapter 4).

**Specification and delivered** — The vendor's stated figure for a part (precision, sparsity basis, scope, date) and the figure measured on a stated workload; the ratio of the second to the first is utilisation, and for training MFU (Chapter 2 defines MFU; Chapter 4).

**Dense and sparse peak** — The two ways a vendor states a tensor-core peak: dense, for any operands, and sparse, which assumes a pattern such as 2:4 structured sparsity and is attainable only on a network pruned to it; the sparse figure is twice the dense one on the vendors' pages read for this book (Chapter 4; Chapter 10 treats sparsity).

**Model FLOPs utilisation (MFU) and hardware FLOPs utilisation (HFU)** — Two bases for the ratio of delivered to peak arithmetic in training: MFU counts only the operations the model needs, HFU also counts operations repeated by activation recomputation, so HFU is the larger for the same run; sources that do not state their basis are not comparable with either (Chapter 2 defines MFU; Chapter 4).

**Ridge point** — The arithmetic intensity, in operations per byte of memory traffic, at which a part's peak arithmetic rate equals its peak bandwidth; below it a kernel is bandwidth-bound (Chapter 4 uses it for decode; Chapter 2 defines the roofline model).

**Board power (TDP, TGP, TBP)** — The power figure a vendor states for one GPU module, as thermal design power, total graphics power or total board power; it excludes host, networking, cooling and power conversion (Chapter 4).

**Scale-up domain** — The set of GPUs connected by the vendor's high-bandwidth fabric so that they behave as one device: eight on an HGX or MI355X platform, 72 in a GB200 NVL72, Vera Rubin NVL72 or Helios rack (Chapter 4; Chapter 11 treats the fabric).

**NVL72** — NVIDIA's rack-scale system in which 72 GPUs and 36 CPUs form one NVLink domain; GB200, GB300 and Vera Rubin generations carry the name (Chapter 4).

**Preview (MLPerf category)** — A submission for a system that did not qualify as Available at the previous submission date and is expected to qualify at the next; a commitment by the submitter and not a result on a shipping product (Chapter 4).

**CUDA, ROCm, HIP and oneAPI** — NVIDIA's programming platform for its GPUs, AMD's open software platform for Instinct GPUs, AMD's CUDA-like programming interface within ROCm, which AMD states is not a drop-in replacement for CUDA, and Intel's multi-vendor programming layer built on SYCL (Chapter 4; Chapter 12 develops the software stack).

**Engineering projection** — A vendor's figure for an unreleased part that the vendor itself labels as a projection and not a measurement; AMD's Helios brochure says its 19.6 TB/s per GPU is "based on engineering projections" of September 2025, and its MI455X page and white paper give 23.3 TB/s (Chapter 4).

**Tensor Core emulation (FP64 DGEMM)** — A method that reaches a double-precision matrix-multiply rate by computing it with lower-precision tensor-core operations; NVIDIA's Rubin page footnotes its 200 TFLOPS of FP64 DGEMM as "peak performance using Tensor Core-based emulation algorithms", against 33 TFLOPS of native FP64 (Chapter 4).
