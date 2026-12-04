**TOPS** — trillions of operations per second, a rated peak of an NPU or accelerator whose value depends on the precision, on any sparsity assumption and on what is counted as an operation; a specification, not a result (Chapter 7).
**NPU** — neural processing unit, a block of a phone, PC or embedded system-on-chip rated for low-precision matrix work, often at INT8 (Chapter 7).
**NVLink-C2C** — NVIDIA's chip-to-chip link that joins a Grace or Vera CPU coherently to a GPU, so that the CPU can address and cache GPU memory (Chapter 7).
**Operations per byte (decode)** — at batch 1 each weight read supplies two operations, so 4-bit weights give 4 operations per byte; compared with the operations per byte a chip offers, it shows how little of the peak decode can use (Chapter 7).
**Cascade** — a routing design in which a small model answers what it can and the query goes to a larger model otherwise (Chapter 7).
**Placement record** — a version-controlled record of where a workload runs and the tests behind the choice (memory fit, duties that fix location, latency, batching) (Chapter 7).
**Edge (inference at the edge)** — inference on hardware at the source of the data: a personal device (one user) or a fixed site or machine such as a clinic modality or a vehicle (one site's load); MLPerf's "edge" system category is a different use (Chapter 7).
**Near-data server** — a regional platform close to the source of the data, counted with the pooled server side and not as edge (Chapter 7).
