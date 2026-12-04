**Rack-scale system** — a system in which the accelerators of many nodes form one scale-up domain inside a single rack, sold and tested as one unit; the GB200 NVL72 is the documented example (Chapter 12).

**Scalable unit (SU)** — in NVIDIA's DGX SuperPOD reference architectures, a group of eight rack systems (576 GPUs for the NVL72 racks) with a stated thermal design power and facility class; the unit a facility is sized to. Thermal design power for the SU is not the provisioned capacity of the power shelves and not the facility load at the wall (Chapter 12).

**Cloud scale-up domain** — a large group of accelerators sold only as a cloud service under the provider's own name, for example Google's superpod or AWS's UltraServer; not a rack and not an SU (Chapter 12).

**Reference architecture** — a vendor's published design for a system or scalable unit that states its fabric topologies, storage specification, rack layout, wiring and facility requirements for that vendor's own system, and is silent on price, lead time and exit terms unless a contract says otherwise (Chapter 12).

**Software tier** — one of the four tiers into which Chapter 12 reads the software between a chip and an application: kernels and libraries, compilers and intermediate representations, frameworks, and serving or training engines; a taxonomy of the book, whose tiers overlap. Not to be confused with the series' hardware and site layers L1 to L5 (Chapter 12).

**API coverage** — the list of hardware backends that a framework or engine states it supports; a statement of support, not of efficiency (Chapter 12).

**Portability** — in Chapter 12, that a workload executes on a second platform; weaker than efficiency parity (Chapter 12).

**Efficiency parity** — the same model, precision, context length and latency target reaching comparable token-ledger terms on two platforms; measured, not inferred from API coverage (Chapter 12).

**Performance portability** — the degree to which one code base reaches a stated fraction of native efficiency on several architectures; in the study cited in Chapter 12 measured with the Pennycook metric, the harmonic mean of efficiencies across platforms, which is not parity with native code.

**Dependence** — a component of a buyer's stack for which no equivalent runs on a second platform, for example a kernel written for one architecture, a closed binary kernel inside an open engine or a licence term on translating output (Chapter 12).

**Lock-in** — the switching cost of a dependence: the extra engineering time, the loss of performance or the contractual barrier met when a stated workload moves to another platform. Chapter 12 documents dependence and finds no measurement of this cost (Chapter 12).

**Dynamic Resource Allocation (DRA)** — the Kubernetes mechanism, stable since v1.35, by which workloads request and share devices such as accelerators through device classes and resource claims (Chapter 12).

**Gang scheduling** — all-or-nothing admission of a group of pods that must run together, as a training job needs; in Kubernetes a Beta `Workload` API from v1.37, and in Kueue a timeout-based admission (Chapter 12).

**Topology-aware scheduling** — placement of a job by the hierarchy of the system (switch, block, rack), for example Slurm's `topology/block` plugin and Kueue's topology-aware scheduling (Chapter 12).

**Translation tool** — software that converts code written for one vendor's programming model into another's, for example CUDA to HIP; documented as not covering every case or library (Chapter 12).

**Portability test** — a buyer-run measurement of a candidate platform against an incumbent on the buyer's own workload, in token-ledger terms, with a porting record, a correctness check and an exit rehearsal; in a rented and an owned variant (Chapter 12).

**Exit rehearsal** — a timed restore of a model and its data on a different platform, run to show that an exit strategy is a capability and not a document (Chapter 12).

**Proof of equivalence (public procurement)** — under Directive 2014/24/EU Article 42(5), where the authority refers to standards, the tenderer proves in its tender by appropriate means that its solutions satisfy the requirements in an equivalent manner; under Article 42(6), where the authority uses functional requirements, the tenderer proves in its tender that compliance with a standard or a European technical reference system meets them. The proof is the tenderer's and not the buyer's own test (Chapter 12).

**Switching (Data Act)** — the transfer of a customer from one provider of data processing services to another or to on-premises infrastructure under Regulation (EU) 2023/2854 Articles 23 to 29, with a 30-day maximum transitional period and, from 2027-01-12, no switching charges (Chapter 12).
