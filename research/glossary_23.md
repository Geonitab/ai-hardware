# Glossary terms, Chapter 23

**Goodput** — the productive share of the time or work an accelerator estate spends on a job, after interruptions, restarts, queueing and lost work. The sources define it in at least five non-equivalent ways (Meta's effective training time and ETTR, ByteDance's effective training time, Google's ML Productivity Goodput), so a ledger must name the definition it uses (Chapter 23).

**Effective Training Time Ratio (ETTR)** — Meta's cluster-level measure: productive runtime over wallclock time of a job run, with queue time included in a multi-tenant cluster (Chapter 23).

**Mean time to failure by job size** — the average time before a job of a given number of GPUs is interrupted by a failure; in Meta's research clusters it was 7.9 hours for 1,024-GPU jobs and 47.7 days for 8-GPU jobs. Values for 16,384 and 131,072 GPUs are projections (Chapter 23).

**Silent data corruption (SDC)** — a fault that produces erroneous output without triggering hardware detection. In the token ledger it is a defect, because the tokens are still produced, billed and trusted (Chapter 23).

**Screening (of accelerators)** — tests at acceptance and at intervals to find defective devices. Necessary and not sufficient, because standard microbenchmark isolation was reported to miss over 60 per cent of defective GPUs (Chapter 23).

**Metrics definition** — the artefact in version control that maps each term of the token ledger to a metric, a defining source, a boundary and a maturity status (Chapter 23).

**Measurement boundary (of an energy figure)** — the set of components inside a joules-per-token figure: GPU board, system, or facility meter. A figure without its boundary cannot be compared (Chapter 23).

**Maturity status (of a metric)** — whether the definition of a metric is a standard in development, a vendor documentation field whose name varies by version, a published method or a derivation by the book (Chapter 23).

**Layered attack surface** — the host's weaknesses grouped by the layer that owns them (container runtime and toolkit, driver, baseboard management controller and firmware, memory and side channels, supply chain), each with a class and a control (Chapter 23).

**Baseboard management controller (BMC)** — the out-of-band controller of a server that holds its own firmware, credentials and network interface, and can give a foothold before the operating system starts (Chapter 23).

**Attestation** — a signed statement of the state of hardware and firmware, checked by a verifier against reference values before a workload is trusted. For NVIDIA GPUs the offered verifier is a cloud service operated by NVIDIA (Chapter 23).

**Confidential computing (on accelerators)** — protection of data in use by computing in a hardware-based, attested trusted execution environment; on Hopper and Blackwell GPUs the GPU mode depends on a confidential virtual machine on the CPU (Chapter 23).

**Isolation ladder** — the ordering of ways to share an accelerator between tenants, from dedicated device through hardware partitions to process-level sharing, with the rung chosen by tenant trust (Chapter 23).

**Residual memory** — data left in device memory or local memory after a process ends, which a later tenant might read; the class of LeftoverLocals (Chapter 23).

**Statement of volatility** — a vendor document that lists the volatile and non-volatile memory components of a product, so that sanitisation can be planned per component. NIST SP 800-88 Revision 2 recommends asking for it (Chapter 23).

**Sanitisation (clear, purge, destroy)** — the three methods of NIST SP 800-88 Revision 2 for rendering access to data infeasible: logical techniques against simple recovery, infeasible recovery by laboratory techniques with the media reusable, and destruction without reuse (Chapter 23).

**Cryptographic erase** — a purge technique that sanitises the keys that encrypt the data; its assurance depends on key strength and the absence of recoverable key copies (Chapter 23).

**Retirement record** — the chapter's own illustrative record of what was sanitised, by which method, verified by whom, with the export check and the registers updated (Chapter 23).

**Accounting life** — the useful life a filer assumes for depreciation of servers and network equipment; a management estimate and not a measured service life (Chapter 23).
