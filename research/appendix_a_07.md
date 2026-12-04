# Appendix A fragment, Chapter 7: arithmetic check and placement record

Illustrative. The Python script recomputes every derived number of Chapter 7 (decode ceiling, operations per byte, fibre delay, transfer time, bandwidth ratios). Run it with `python3 calc.py`; the YAML record of the chapter is repeated below.

```python
"""Chapter 7 arithmetic: decode ceiling, operations per byte, fibre delay, transfer time."""
C = 299_792_458.0            # m/s, source 796
N_GROUP = 1.4682             # 1550 nm group index, source 795

def decode_ceiling(bw_gb_s, params_b, bits):
    gb = params_b * bits / 8          # weights only, GB
    return gb, bw_gb_s / gb

def ops_per_byte(tops, bw_gb_s):
    return tops * 1e12 / (bw_gb_s * 1e9)

def utilisation_ceiling(bits, tops, bw_gb_s):
    ops_byte_decode = 2 / (bits / 8)  # one multiply and one add per weight, batch 1
    return ops_byte_decode, ops_byte_decode / ops_per_byte(tops, bw_gb_s)

def rtt_ms(km):
    v = C / N_GROUP / 1000            # km/s
    return 2 * km / v * 1000

def transfer_s(mb, mbit_s):
    return mb * 8 / mbit_s

if __name__ == "__main__":
    print("fibre km/ms", C / N_GROUP / 1e6)
    for km in (100, 500, 1000, 2000):
        print("rtt", km, round(rtt_ms(km), 2))
    print("one-way km that uses 7 ms RTT:", 7 / 2 * C / N_GROUP / 1e6)
    for name, bw, tops in (("X Elite", 135, 45), ("X2 Elite 152", 152, 80), ("X2 Elite Extreme", 228, 80)):
        print(name, "ops/byte avail", round(ops_per_byte(tops, bw), 1), utilisation_ceiling(4, tops, bw))
    print("8B @4 bit", decode_ceiling(135, 8, 4), decode_ceiling(152, 8, 4), decode_ceiling(228, 8, 4))
    print("8B @4.5 bit", decode_ceiling(135, 8, 4.5))
    print("4B 2.5GB assumption", 135 / 2.5, 14.19 / (135 / 2.5), 8.17 / (135 / 2.5), 4.65/(135/2.5))
    print("Xeon peak bw", 12 * 8800 * 8 / 1000, 12 * 6400 * 8 / 1000, 4800 / 844.8, 4800 / 614.4)
    print("llm 27/42 %", 1139.51 / 4173.25, 1916.74 / 4613.28)
    print("GB200 ratios", 16000 / 512, 900 / 512, 900 / 16000)
    print("Vera/Grace", 1.2/0.512, 1.8/0.9, 1200/ 128, 900/128)
    for mb in (8.4, 53.5):
        print("transfer", mb, round(transfer_s(mb, 100), 2), round(transfer_s(mb, 1000), 2))
    print("ratio transfer/prop at 500 km", transfer_s(53.5, 100) * 1000 / rtt_ms(500))
    print("405B int4", 405 * .5, "70B", 70*.5, "8B", 8*.5, "3.8B", 3.8*.5, "47B", 47*.5)
    print("PCIe vs C2C", 900/128)
    print("1.5TB vera vs 480GB", 1500/480)
```

```yaml
# Illustrative placement record (Chapter 7). Not a fact about a real organisation.
record: HWD-NR-0701
organisation: Nordvik Region
as_of: 2026-12-04
question: run image analysis at the modality, or on the regional platform?
workload: {class: W5 Perceive at the edge, data: health records, gdpr_article: 9}
inputs:
  payload_mb:     {low: 8.4, high: 53.5, source: 798, grade: E5, note: "2007 mammography"}
  uplink_mbit_s:  {value: 100, basis: assumption}
  distance_km:    {value: 500, basis: assumption}
  fibre_index:    {value: 1.4682, source: 795, grade: E3}
  module_memory_gb: {value: 16, basis: assumption}
  usable_share:   {value: 0.5, basis: assumption}
  model_gb:       {value: 2.0, basis: assumption, note: "imaging model, not sourced"}
derived:                          # recomputed by the Python check in Appendix A
  rtt_propagation_ms: 4.9
  transfer_s: {low: 0.67, high: 4.3}
  transfer_over_propagation: 870  # at the high payload
rules:
  - id: R1
    test: model_gb <= module_memory_gb * usable_share
    result: pass                  # 2.0 <= 8.0
  - id: R2
    test: transfer_s + rtt_propagation_ms / 1000 <= latency_budget_s
    result: undecided             # the clinic has stated no budget
  - id: R3
    test: residency_or_offline_duty_binds
    result: open                  # for the data protection officer
  - id: R4
    test: fleet_security_duty_accepted   # GDPR Article 32
    result: open
outcome:
  latency_argument: does not decide   # payload time is about 870 times propagation
  decided_by: [residency, availability, fleet security duty]
  review_after: 2027-06-30
  evidence_to_collect: [joules per image at the meter, images by location]
```
