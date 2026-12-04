**SRAM-centric design** — an accelerator whose primary working store for weights, activations and, where it fits, the KV cache is on-chip SRAM, with any larger memory acting as a second tier (Chapter 6).

**Wafer-scale integration** — building one processor from an entire silicon wafer, with the fabric routed around defective cores, so that the whole wafer's on-chip memory and links act as one device (Chapter 6).

**Dataflow architecture** — a design in which operators are mapped spatially onto compute and memory units and data moves between them directly, instead of being fetched and written back through a cache hierarchy for each operation (Chapter 6).

**Decode ceiling** — the book's bound on single-stream decode speed at batch 1: aggregate memory bandwidth divided by the bytes of weights read per token, with weights as the only traffic; a limit for screening, never a prediction (Chapter 6).

**Reconfigurable logic (FPGA)** — a chip whose logic and memory paths the buyer or a toolchain wires to fit one model or task and can rewire after delivery; low and predictable latency at batch 1, lower clock rates and, in current devices, lower memory bandwidth than GPUs (Chapter 6).

**Weight streaming** — Cerebras's training mode in which weights live in an external memory appliance and are streamed to the wafer layer by layer, so that the wafer does not hold the model (Chapter 6).

**Memory capacity** — the bytes of memory needed to hold a model's weights (and, in practice, its KV cache); with memory bandwidth it makes up L2 Memory, and it limits the size of model a system can hold and so its cost (Chapter 6).

**Time per task (Artificial Analysis)** — in the snapshot of Table 6.3, a fixed token count (73,460 for every provider listed) divided by the provider's headline output speed; the same measurement as speed, not a second one (Chapter 6).

**KV-cache traffic** — the bytes of keys and values read for attention at each decode step; unlike the weights, which one read serves every stream in a batch, each user reads their own cache, so it does not amortise with batch (Chapter 6).
