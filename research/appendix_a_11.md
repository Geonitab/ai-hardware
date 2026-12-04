# Appendix A fragment: Chapter 11, Interconnect

## A.11.1 Collective-cost model (long version)

Long version of the helper in the chapter. It reproduces Table 11.4 (0.509 s and 0.790 s at the assumed 140 GB; the chapter helper also prints the 16 GB measured size), the latency terms of the first sensitivity (20.46 ms for a ring and 0.20 ms for halving and doubling at p = 1,024, with an assumed latency of 10 microseconds) and the hierarchical cross-check (0.69 s). Inputs marked as assumptions are assumptions of the worked example, not measurements.

```python
"""Appendix A (Chapter 11): collective-cost model, long version."""
from math import log2

GB = 1e9


def busbw_factor(collective: str, n: int) -> float:
    """NCCL-tests correction factors (source 1131)."""
    if collective == "allreduce":
        return 2 * (n - 1) / n
    if collective in ("reducescatter", "allgather", "alltoall"):
        return (n - 1) / n
    raise ValueError(collective)


def time_from_busbw_s(collective: str, size_bytes: float, n: int, busbw_gbs: float) -> float:
    """t = S / algbw, algbw = busbw / factor."""
    return size_bytes / GB / (busbw_gbs / busbw_factor(collective, n))


def ring_allreduce_s(size_bytes: float, p: int, alpha_s: float, beta_s_per_byte: float) -> float:
    """Alpha-beta cost of a ring all-reduce without the reduction term (source 1129)."""
    return 2 * (p - 1) * alpha_s + 2 * (p - 1) / p * size_bytes * beta_s_per_byte


def halving_doubling_allreduce_s(size_bytes: float, p: int, alpha_s: float, beta_s_per_byte: float) -> float:
    """Rabenseifner cost for a power-of-two p, without the reduction term (source 1129)."""
    if p & (p - 1):
        raise ValueError("p must be a power of two")
    return 2 * log2(p) * alpha_s + 2 * (p - 1) / p * size_bytes * beta_s_per_byte


CASES = [  # operator-run busbw at 16 GB message (source 1150), E4
    {"name": "8 GPUs, one node", "n": 8, "busbw_gbs": 481.42},
    {"name": "1,024 GPUs, 128 nodes", "n": 1024, "busbw_gbs": 354.20},
]
ASSUMPTIONS = {
    "parameters": 70e9,          # assumption of the worked example
    "bytes_per_gradient": 2,     # BF16, assumption
    "alpha_s": 10e-6,            # assumption: 10 microseconds
}


def main() -> None:
    size = ASSUMPTIONS["parameters"] * ASSUMPTIONS["bytes_per_gradient"]
    print(f"gradient S = {size / GB:.0f} GB")
    for c in CASES:
        t = time_from_busbw_s("allreduce", size, c["n"], c["busbw_gbs"])
        print(f"{c['name']}: {t:.3f} s")
    # Latency sensitivity at the 1,024-GPU case: bandwidth term from busbw, latency from alpha.
    n = 1024
    for label, s_bytes in (("1 MB", 1e6), ("1 GB", 1e9), ("140 GB", size)):
        # bandwidth term from the measured bus bandwidth, latency terms from alpha (assumption)
        bw_term = s_bytes * busbw_factor("allreduce", n) / (CASES[1]["busbw_gbs"] * GB)
        ring_lat = 2 * (n - 1) * ASSUMPTIONS["alpha_s"]
        hd_lat = 2 * log2(n) * ASSUMPTIONS["alpha_s"]
        print(f"{label}: bandwidth term {bw_term * 1e3:.4f} ms, ring latency {ring_lat * 1e3:.2f} ms, "
              f"halving-doubling latency {hd_lat * 1e3:.2f} ms")
    # Hierarchical cross-check: reduce-scatter in node, then all-reduce of S/8 over one NIC per GPU.
    nodes, nic_gbs = 128, 50.0
    shard_gb = size / GB / 8
    t_net = 2 * (nodes - 1) / nodes * shard_gb / nic_gbs
    print(f"hierarchical network term: {t_net:.2f} s")


if __name__ == "__main__":
    main()
```

## A.11.2 Fabric acceptance test (long version)

Long version of the `fabric-acceptance` artefact. Thresholds are defaults to adapt; the anchor is stated where the evidence offers one and absent where it does not.

```yaml
# fabric-acceptance (long version): illustrative defaults, adapt to the contract
name: fabric-acceptance
version: 2
status: illustrative
owner_role: infrastructure architect
contracted:
  nic_gbit_per_s: 400               # Gb/s per NIC, from the order
  nics_per_node: 8
  scale_up_domain_gpus: 8
  scale_up_gbyte_per_s_per_gpu: null  # GB/s; copy from the datasheet and state the direction
  direction_convention: bidirectional
  topology: rail-optimised fat tree # as contracted
  oversubscription: null            # state the ratio at every tier; check against the order
software:
  nccl_version: null                # record it; compare results at one version only
  nccl_algo: default                # or the NCCL_ALGO value, if set
tests:
  allreduce:
    tool: nccl-tests all_reduce_perf
    command: "mpirun -np <ranks> -N <gpus_per_node> ./build/all_reduce_perf -b 8 -e 16G -f 2 -g 1 -n 20 -w 5 -c 1"
    note_flags: flags as documented in the NCCL-tests README; -N is Open MPI syntax (processes per node), so use the equivalent of srun or another launcher; the sweep starts at 8 bytes on purpose, the chapter version at 1M
    scales_gpus: [8, 64, 256, full]
    record: [algbw_gbs, busbw_gbs, time_us]
    ceiling_before_run: "nics_per_node * nic_gbit_per_s / 8 GB/s per node, stated before the run"
    pass: multi-node busbw >= 0.80 * ceiling at 16G
    stretch: 0.90 * ceiling
    anchor: source 1150, E4, one operator and one vendor stack; 88.6 to 91.8 percent of a 400 GB/s ceiling; Microsoft expected about 330 (82.5 percent) by default
    note_ceiling: in-node results can differ from link rates; the formula assumes one NIC per GPU
  alltoall:
    tool: nccl-tests alltoall_perf    # same flags; the name follows src/Makefile (BIN_FILES_LIST alltoall, built as alltoall_perf)
    scales_gpus: [8, 64, 256, full]
    pass: busbw >= 0.80 * supplier demonstrated figure at the same scale  # the book's proposal
    note: no public anchor in the evidence; fix the figure in the contract before the run
  repeat:
    runs: 5
    pass: (max - min) / median of busbw over the runs <= 0.05   # judgement, no public anchor
  concurrent_jobs:
    jobs: 2
    placement: disjoint nodes, same fabric
    pass: busbw >= 0.90 * isolated busbw   # judgement, no public anchor
  failure_injection:
    cases: [link, nic, switch_port]
    during: running all-reduce job
    record: [detection_seconds, recovery_seconds, busbw_after]
    pass: recovery_seconds <= 300     # judgement, set from the supplier contract
service:
  spares_on_site: [optical_module, cable, nic]
  spares_basis: supplier failure-rate data and measured repair time; interruption counts are only a proxy
  mttr_measured_by_real_swap: true
  co_packaged_optics:
    record: [field_replaceable_parts, parts_that_need_a_switch_swap]
waiver:
  requires: named decision with owner and review date
definition_of_done:
  - results recorded and signed by supplier and buyer
  - every failed threshold passed on retest or waived by a named decision
  - spares counted and repair time measured on a real swap
  - this file and the raw results stored in version control
```
