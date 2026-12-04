**Rack-scale system** — a system in which the accelerators of many nodes form one scale-up domain inside a single rack, sold and tested as one unit; the GB200 NVL72 is the documented example (Chapter 12).

**Scalable unit (SU)** — in NVIDIA's DGX SuperPOD reference architectures, a group of eight rack systems (576 GPUs for the NVL72 racks) with a stated thermal design power and facility class; the unit a facility is sized to (Chapter 12).

**Reference architecture** — a vendor's published design for a system or pod that fixes its fabric topologies, storage specification, rack layout, wiring and facility requirements, and is silent on price, lead time and exit terms unless a contract says otherwise (Chapter 12).

**Software stack layers** — the four layers between a chip and an application: kernels and libraries, compilers and intermediate representations, frameworks, and serving or training engines; each has its own boundary of portability (Chapter 12).

**API coverage** — the list of hardware backends that a framework or engine states it supports; a statement of support, not of efficiency (Chapter 12).

**Efficiency parity** — the same model, precision, context length and latency target reaching comparable token-ledger terms on two platforms; measured, not inferred from API coverage (Chapter 12).

**Performance portability** — the degree to which one code base reaches a stated fraction of native efficiency on several architectures; in the study cited in Chapter 12 measured with the Pennycook metric, the harmonic mean of efficiencies across platforms.

**Lock-in below the framework** — dependence on kernels, collective libraries, translation tools, instruction sets or licence terms that a framework's hardware abstraction does not remove (Chapter 12).

**Dynamic Resource Allocation (DRA)** — the Kubernetes mechanism, stable since v1.35, by which workloads request and share devices such as accelerators through device classes and resource claims (Chapter 12).

**Gang scheduling** — all-or-nothing admission of a group of pods that must run together, as a training job needs; in Kubernetes a Beta `Workload` API from v1.37, and in Kueue a timeout-based admission (Chapter 12).

**Topology-aware scheduling** — placement of a job by the hierarchy of the system (switch, block, rack), for example Slurm's `topology/block` plugin and Kueue's topology-aware scheduling (Chapter 12).

**Translation tool** — software that converts code written for one vendor's programming model into another's, for example CUDA to HIP; documented as not covering every case or library (Chapter 12).

**Portability test** — a buyer-run measurement of a candidate platform against an incumbent on the buyer's own workload, in token-ledger terms, with a porting record, a correctness check and an exit rehearsal (Chapter 12).

**Exit rehearsal** — a timed restore of a model and its data on a different platform, run to show that an exit strategy is a capability and not a document (Chapter 12).

**Proof of equivalence (public procurement)** — under Directive 2014/24/EU Article 42(5), the means by which a tenderer shows that its solution satisfies the specified requirements in an equivalent manner, which an authority must accept (Chapter 12).

**Switching (Data Act)** — the transfer of a customer from one provider of data processing services to another or to on-premises infrastructure under Regulation (EU) 2023/2854 Articles 23 to 29, with a 30-day maximum transitional period and, from 2027-01-12, no switching charges (Chapter 12).
