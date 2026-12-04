# Appendix A fragment, Chapter 7: arithmetic check and placement record

Illustrative. The Python script recomputes every derived number of Chapter 7 (decode ceiling, operations per byte, fibre delay, transfer-time sensitivity, bandwidth ratios, the batch regime of the MLPerf CPU result). Run it with `python3 calc.py`; the YAML record of the chapter is repeated below. In the book the chapter no longer points to this script; it is to be merged into `docs/28_appendix_a_code_examples.md` at integration.

```python
"""Chapter 7 arithmetic: every derived number of the chapter. Run: python3 calc.py"""
C = 299_792_458.0            # m/s, source 796
N_GROUP = 1.4682             # 1550 nm group index, source 795

def rtt_ms(km):
    return 2 * km / (C / N_GROUP / 1000) * 1000

def transfer_ms(mb, mbit_s):
    return mb * 8 / mbit_s * 1000

def ops_bound(bits, tops, bw_gb_s):             # batch-1 decode: 2 operations per weight
    per_byte = 2 / (bits / 8)
    return per_byte / (tops * 1e12 / (bw_gb_s * 1e9))

# MLPerf Inference v6.1, closed, Llama 3.1 8B (source 713): tokens/s, (Server, Offline)
INTEL = (1139.51, 1916.74)
ROWS = {"Supermicro 2S": (1101.19, 1833.97), "Dell 2S 86c": (516.012, 1227.99), "Cisco 4S 86c": (1030.45, 2068.63),
        "Intel 4xB70": (4173.25, 4613.28), "H200 x1 (rdi)": (7376.60, 7796.59), "B300 x1": (20420.4, 21266.1),
        "8xB300 DGX": (156867, 161767), "8xMI355X MiTAC": (151116, 159278)}

if __name__ == "__main__":
    print("fibre km/ms", round(C / N_GROUP / 1e6, 2), "7 ms budget one-way km", round(3.5 * C / N_GROUP / 1e6, 1))
    for km in (50, 100, 500, 1000):
        print("rtt ms", km, round(rtt_ms(km), 2))
    for name, (s, o) in ROWS.items():
        print("Intel row as % of", name, round(100 * INTEL[0] / s, 1), round(100 * INTEL[1] / o, 1))
    # batch-1 ceilings of two sockets, 8 GB INT8 weights
    for label, mts in (("MRDIMM-8800", 8800), ("DDR5-6400", 6400)):
        bw = 2 * 12 * mts * 8 / 1000
        ceil = bw / 8
        print(label, "node GB/s", bw, "ceiling tok/s", round(ceil, 1),
              "multiples", round(INTEL[0] / ceil, 2), round(INTEL[1] / ceil, 2),
              "TB/s needed", round(8 * INTEL[0] / 1000, 2), round(8 * INTEL[1] / 1000, 2))
    print("socket GB/s", 12 * 8800 * 8 / 1000, 12 * 6400 * 8 / 1000, "H200 / socket", round(4800 / 844.8, 2))
    print("streams at 10 tok/s", round(INTEL[0] / 10, 1))
    # decode ceilings and operations per byte
    print("8B @4 bit, 135 GB/s", 135 / 4.0, "@4.5 bit", 135 / 4.5)
    print("ops per byte", round(45e12 / 135e9), "bound 4-bit / 8-bit %", round(100 * ops_bound(4, 45, 135), 2), round(100 * ops_bound(8, 45, 135), 2))
    for bits in (4.5, 8):
        gb = 4e9 * bits / 8 / 1e9
        ceil = 135 / gb
        print("Qwen3-4B", bits, "bit", gb, "GB ceiling", round(ceil, 2), "NPU %", round(100 * 14.19 / ceil), "CPU %", round(100 * 8.17 / ceil))
    ops = 14.19 * 2 * 4e9
    print("measured ops/s", ops, "share of 45 TOPS %", round(100 * ops / 45e12, 3),
          "share of 4.5-bit bound", round(ops / 45e12 / ops_bound(4.5, 45, 135), 2), "8-bit", round(ops / 45e12 / ops_bound(8, 45, 135), 2))
    print("T5000 68", 273 / 4.0, "Thor 27B 4-bit GB", 27e9 * 0.5 / 1e9, "ms per pass", round(13.5 / 273 * 1000, 1), "passes in 1466 ms", round(1466 / (13.5 / 273 * 1000), 1))
    print("LPDDR5X / HBM", round(16000 / 512, 1), "Vera / Grace memory", round(1.2 / 0.512, 2))
    print("Cisco / Dell Offline", round(2068.63 / 1227.99, 2), "Supermicro vs Intel %", round(100 * (1 - 1101.19 / 1139.51), 1), round(100 * (1 - 1833.97 / 1916.74), 1))
    for mbit in (100, 1000, 10000):
        t = transfer_ms(53.5, mbit)
        print("uplink", mbit, "transfer ms", round(t, 1), "total 50 km", round(t + rtt_ms(50), 1), "total 500 km", round(t + rtt_ms(500), 1),
              "ratio 500 km", round(t / rtt_ms(500), 1))
    print("transfer s 8.4 MB and 53.5 MB at 1 Gbit/s", transfer_ms(8.4, 1000) / 1000, transfer_ms(53.5, 1000) / 1000)
    print("INT4 GB", 8 * .5, 70 * .5, 405 * .5, "Intel NPU x", 50 / 11)
```

```yaml
# Illustrative placement record (Chapter 7). Not a fact about a real organisation.
record: HWD-NR-0701
organisation: Nordvik Region
as_of: 2026-12-04
question: run image analysis at the modality, or on the regional platform?
workload: {class: W5 Perceive at the edge, data: health records, gdpr_article: 9}
inputs:                           # assumptions unless a source is given
  payload_mb:     {low: 8.4, high: 53.5, source: 798, grade: E5, note: "2007 mammography; newer volumes larger"}
  uplink_mbit_s:  {value: 1000, basis: assumption, sensitivity: [100, 10000]}
  distance_km:    {value: 500, basis: assumption, sensitivity: [50]}
  fibre_index:    {value: 1.4682, source: 795, grade: E3}
  module_memory_gb: {value: 16, basis: assumption}
  usable_share:   {value: 0.5, basis: assumption}
  model_gb:       {value: 2.0, basis: assumption, note: "imaging model, not sourced"}
  kv_and_runtime_gb: {value: 1.0, basis: assumption}
derived:
  rtt_propagation_ms: 4.9
  transfer_s: {low: 0.067, high: 0.428}
  total_s_high: 0.433             # transfer plus round trip at 1 Gbit/s and 500 km
rules:
  - id: R1_fit
    test: model_gb + kv_and_runtime_gb <= module_memory_gb * usable_share
    result: pass                  # 3.0 <= 8.0, an assumption against an assumption
  - id: R2_quality
    test: small_model_meets_clinical_acceptance
    result: open                  # needs validation by the clinic
  - id: R3_duty
    test: residency_or_offline_duty_applies
    result: open                  # for the data protection officer
  - id: R4_latency
    test: total_s <= latency_budget_s
    result: undecided             # the clinic has stated no budget
  - id: R5_pooling
    test: regional_platform_can_pool_load_across_sites
    result: open                  # imaging from several hospitals might batch; not assessed
  - id: R6_fleet_security
    test: fleet_security_duty_accepted   # GDPR Article 32
    result: open
outcome:
  placement: undecided
  decided_by: [clinical_acceptance, latency_budget, residency, availability, fleet_security_duty]
  review_after: 2027-06-30
  evidence_to_collect: [joules per image at the wall, images by location]
```
