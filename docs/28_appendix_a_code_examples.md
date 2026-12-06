# Appendix A: Code examples {#appendix-a-code-examples .unnumbered}

Fuller versions of the artefacts introduced in the chapters: scripts, records and models that a reader can copy and adapt. Every example is illustrative unless it says otherwise; each section names the chapter that introduces it and the grade of its inputs.

## Appendix A: Chapter 2, roofline script and claim card

Longer versions of the artefacts of Chapter 2. Every number is identical to the chapter; the grades are E3 for the specification inputs and E5 for every result. The script was run with `python3 -I` (requires PyYAML).

### Roofline, KV-cache and decode-bound script (`chapter02_roofline.py`)

The specification block is YAML inside the script, so a part, a model or a case is added by editing the block. Tests 1 (fit and TPOT batch), 2 (roofline) and 4 (site, chip TDP only) are computed; test 3 (fabric) is not, because no measured communication time is in the sources opened for the chapter. The TPOT target of 50 ms is an assumption of the book. Capacity sets the batch in every case.

```python
# Chapter 2, Appendix A: roofline, KV-cache and the four tests (tests 1, 2, 4).
# Peaks and sizes are vendor specifications (E3) or paper values; every result
# is a derived bound (E5), not a measurement. Tests 3 (fabric) is not computed:
# no measured communication time is in the sources opened for the chapter.
import yaml

SPEC = yaml.safe_load("""
tpot_s: 0.050            # assumed TPOT target, 20 tokens/s per user
ctx: 8192                # tokens of context per sequence
kv_heads: 8              # Llama 3: 8 KV heads in all three sizes
head_dim: 128            # book's derivation: model dimension / heads
parts:                   # dense BF16 TFLOP/s, HBM TB/s, HBM GB, chip TDP W
  MI300X:       {peak: 1307.4, bw: 5.3,  hbm: 192}
  H100 SXM:     {peak: 989.5,  bw: 3.35, hbm: 80, tdp: 700}  # 1,979 sparse / 2
  B200:         {peak: 2250.0, bw: 8.0,  hbm: 180}           # per GPU, book's division
  MI355X:       {peak: 2516.6, bw: 8.0,  hbm: 288}
  MI300X (GiB): {peak: 1307.4, bw: 5.3,  hbm: 206.158}       # if 192 is binary
models:                  # nominal parameter counts, layers
  8B:   {params: 8.0e+9,   layers: 32}
  70B:  {params: 70.0e+9,  layers: 80}
  405B: {params: 405.0e+9, layers: 126}
cases:
  - {model: 8B,  part: H100 SXM,     accs: 1}
  - {model: 70B, part: H100 SXM,     accs: 1}
  - {model: 70B, part: H100 SXM,     accs: 2}
  - {model: 70B, part: MI300X,       accs: 1}
  - {model: 70B, part: MI300X (GiB), accs: 1}
""")

def kv_per_token(layers, nbytes=2):
    """KV cache bytes per token: 2 (K, V) x heads x head_dim x layers x bytes."""
    return 2 * SPEC["kv_heads"] * SPEC["head_dim"] * layers * nbytes

def ridge_table():
    for name, p in SPEC["parts"].items():
        r = p["peak"] / p["bw"]                  # FLOP per byte; intensity ~ batch
        print(f"{name:13s} ridge {r:4.0f}; share of peak at batch 1 "
              f"{min(p['peak'], p['bw']) / p['peak']:.2%}, at batch 256 "
              f"{min(p['peak'], 256 * p['bw']) / p['peak']:.1%}")

def kv_table():
    for name, m in SPEC["models"].items():
        b = kv_per_token(m["layers"])
        print(f"{name:5s} {b:,} B/token; {b * 131072 / 2**30:.1f} GiB at 131,072")
    w = 2 * SPEC["models"]["405B"]["params"]
    print(f"405B: batch where KV read = weight read: "
          f"{w / (kv_per_token(126) * 131072):.2f}")

def decode_case(model, part, accs):
    """Test 1 (fit and TPOT batch), test 2 (roofline), test 4 (chip-TDP site bound)."""
    m, p = SPEC["models"][model], SPEC["parts"][part]
    w = 2 * m["params"]                                  # BF16 weights, bytes
    kv_seq = kv_per_token(m["layers"]) * SPEC["ctx"]
    hbm, bw, peak = p["hbm"] * 1e9 * accs, p["bw"] * 1e12 * accs, p["peak"] * 1e12 * accs
    b_fit = int((hbm - w) // kv_seq)                     # 1. fit
    b_tpot = int((SPEC["tpot_s"] * bw - w) // kv_seq)    #    TPOT batch
    b = min(b_fit, b_tpot)
    label = f"{model} on {accs} x {part}"
    if b < 1:
        return f"{label}: " + ("does not fit" if b_fit < 1 else "misses the TPOT target")
    t_mem = (w + b * kv_seq) / bw                        # 2. roofline
    t_cmp = b * 2 * m["params"] / peak
    step = max(t_mem, t_cmp)
    rate = b / step / accs                               # tokens/s per accelerator
    out = (f"{label}: batch {b} (fit {b_fit}, TPOT {b_tpot}), {t_mem*1e3:.1f} ms "
           f"vs {t_cmp*1e3:.2f} ms, {rate:,.0f} tok/s per accelerator, "
           f"{1/step:.1f} per user, {'memory' if t_mem > t_cmp else 'compute'}-bound")
    if "tdp" in p and accs == 1:                                       # 4. site, chip power only
        j = p["tdp"] / rate
        out += f"; {j:.2f} J/token, {1e6 / j:,.0f} tok/s per MW (chip TDP only)"
    return out

if __name__ == "__main__":
    ridge_table()
    kv_table()
    for c in SPEC["cases"]:
        print(decode_case(**c))
    peak_rate = SPEC["parts"]["H100 SXM"]["peak"] * 1e12 / (2 * 8e9)
    print(f"peak-based bound, 8B: {peak_rate:,.0f} tok/s")
```

Output of the script as tested:

```text
MI300X        ridge  247; share of peak at batch 1 0.41%, at batch 256 100.0%
H100 SXM      ridge  295; share of peak at batch 1 0.34%, at batch 256 86.7%
B200          ridge  281; share of peak at batch 1 0.36%, at batch 256 91.0%
MI355X        ridge  315; share of peak at batch 1 0.32%, at batch 256 81.4%
MI300X (GiB)  ridge  247; share of peak at batch 1 0.41%, at batch 256 100.0%
8B    131,072 B/token; 16.0 GiB at 131,072
70B   327,680 B/token; 40.0 GiB at 131,072
405B  516,096 B/token; 63.0 GiB at 131,072
405B: batch where KV read = weight read: 11.97
8B on 1 x H100 SXM: batch 59 (fit 59, TPOT 141), 23.7 ms vs 0.95 ms, 2,491 tok/s per accelerator, 42.2 per user, memory-bound; 0.28 J/token, 3,558,342 tok/s per MW (chip TDP only)
70B on 1 x H100 SXM: does not fit
70B on 2 x H100 SXM: batch 7 (fit 7, TPOT 72), 23.7 ms vs 0.50 ms, 148 tok/s per accelerator, 42.2 per user, memory-bound
70B on 1 x MI300X: batch 19 (fit 19, TPOT 46), 36.0 ms vs 2.03 ms, 527 tok/s per accelerator, 27.7 per user, memory-bound
70B on 1 x MI300X (GiB): batch 24 (fit 24, TPOT 46), 38.6 ms vs 2.57 ms, 622 tok/s per accelerator, 25.9 per user, memory-bound
peak-based bound, 8B: 61,844 tok/s
```

### Claim card, long form

The fuller card adds provenance (document type, retrieval date, the quoted words), the scope level, the roofline inputs still missing and the next step. It records the same seven fields as `not stated` as the card in the chapter.

```yaml
# Claim card, long form (illustrative). Every value is taken from the cited
# source or marked not stated; the grade rule is the one of Chapter 2.
card:
  id: claim-card-30x-hotchips-2024
  as_of: 2026-12-04
  reader_1: architect
  reader_2: second reader               # repeats steps 2 to 7 from the card alone
source:
  citation: "Tirumala and Wong, Hot Chips 2024 slides (source 248)"
  document_type: vendor presentation    # E4
  grade: E4
  retrieved: 2026-12-04
  quote: "30x real-time MoE inference"
  footnote_quote: "Projected performance subject to change"
claim:
  statement: "GB200 against H100, per GPU, GPT-MoE-1.8T at 50 ms token latency"
  ratio_claimed: 30
  object: vendor-reported projection
  compared_per: GPU
scope:
  baseline: "8 HGX H100, air-cooled, 400 GB IB network"
  candidate: "18 GB200 Superchips, liquid-cooled, NVL36"
  level: rack-scale system against baseboard system
workload:
  model: "GPT-MoE-1.8T"
  workload_class: [W2, W3]
  input_tokens: 32768
  output_tokens: 1024
  first_token_latency_s: 5
  token_latency_ms: 50
precision:
  baseline: not stated                  # not named on the claim slide
  candidate: not stated                 # FP4/FP8 labels sit on another slide
  sparsity: not stated
software_stack:
  baseline: not stated
  candidate: not stated
availability:
  category: "projected, not a submitted result"
  audited: false
boundary:
  energy: not stated
  cost: not stated
  currency_date: not applicable
tokeniser:
  ratio_measured: not applicable        # measure on own corpus for a purchase
roofline:
  recomputed: false
  needs: [precision, active_parameters]
  note: "mixture of experts and speculative decoding can raise the bound"
decision:
  convertible_to_ledger_line: false
  reason: "precision, stack and energy boundary not stated on the claim"
  fields_not_stated: 7
  threshold: 2                          # assumed default; not used in a decision at or above it
  next_step: "request the vendor's configuration and precision, or run an own test"
```

### Appendix A: Chapter 4, ridge points, decode bounds and generation steps

The long version of the artefact of Chapter 4, section 4. It extends the 26-line version in the chapter with FP16 ridge points, four model sizes, the ratios between consecutive parts of one line and power per GPU by boundary. Inputs are vendor peak specifications (E3), per GPU, dense, as of 2026-12-04; every output is derived arithmetic (E5). The Rubin FP16 row is not stated as dense on the vendor page and the Rubin FP8 row is the page's training row for FP8 and FP6. Run with `python3 -I appendix_ch04.py`.

```python
"""Appendix A, Chapter 4: ridge points, decode bounds and the memory-led/precision-led split.
Inputs are vendor peak specifications (E3), per GPU, dense, as of 2026-12-04.
Every output is derived arithmetic (E5). Source numbers are those of docs/29_references.md."""
from dataclasses import dataclass

@dataclass
class Gpu:
    name: str
    year: int
    fp16_tflops: float   # dense; None where the vendor page does not give a per-GPU figure
    fp8_tflops: float    # dense; None where the part has no FP8
    hbm_tbs: float       # TB/s
    hbm_gb: float
    src: str
    note: str = ""

GPUS = [
    Gpu("V100", 2017, 125.0, None, 0.9, 16, "401"),
    Gpu("A100 40GB", 2020, 312.0, None, 1.555, 40, "402"),
    Gpu("H100 SXM", 2022, 989.5, 1979.0, 3.35, 80, "407", "dense = sparse / 2 (page lists sparse)"),
    Gpu("H200 SXM", 2024, 989.5, 1979.0, 4.8, 141, "409"),
    Gpu("B200 HGX/top", 2025, 2250.0, 5000.0, 8.0, 192, "411,415", "FP16 = HGX board / 8; FP8 and HBM from blog"),
    Gpu("B300 top", 2025, 2250.0, 5000.0, 8.0, 288, "411,415", "FP8 unchanged from B200"),
    Gpu("Rubin page", 2026, 4000.0, 17500.0, 19.2, 288, "419", "FP16 row not stated as dense; FP8 = training row"),
    Gpu("MI250X", 2021, 383.0, None, 3.2, 128, "430"),
    Gpu("MI300X", 2023, 1307.4, 2614.9, 5.3, 192, "427"),
    Gpu("MI325X", 2024, 1307.4, 2614.9, 6.0, 256, "429"),
    Gpu("MI355X", 2025, 2520.0, 5030.0, 8.0, 288, "425"),
    Gpu("MI455X", 2026, 5000.0, 20100.0, 23.3, 432, "433"),
]

def table_ridge():
    print("Ridge point, FLOP per byte of HBM traffic (peak / bandwidth)")
    for g in GPUS:
        r16 = g.fp16_tflops / g.hbm_tbs
        r8 = g.fp8_tflops / g.hbm_tbs if g.fp8_tflops else float("nan")
        print(f"{g.name:14s} {g.year}  FP16 {r16:6.0f}  FP8 {r8:6.0f}  [{g.src}] {g.note}")

def decode_bound(weights_gb, bytes_per_weight=1.0):
    print(f"\nBatch-1 decode bound and batch at ridge, {weights_gb:.0f} GB of weights (FP8 where available)")
    for g in GPUS:
        if g.fp8_tflops is None or weights_gb > g.hbm_gb:
            print(f"{g.name:14s} n/a (no FP8 or weights do not fit in {g.hbm_gb:.0f} GB)")
            continue
        tok_s = g.hbm_tbs * 1000.0 / weights_gb
        batch = (g.fp8_tflops / g.hbm_tbs) / (2.0 / bytes_per_weight)
        print(f"{g.name:14s} bound {tok_s:7.1f} tok/s  ridge batch {batch:5.0f}  spare HBM {g.hbm_gb - weights_gb:5.0f} GB")

def generation_steps():
    print("\nWhat changed between consecutive parts of one line (ratios, new / old)")
    pairs = [("H100 SXM", "H200 SXM"), ("MI300X", "MI325X"), ("B200 HGX/top", "B300 top"),
             ("B300 top", "Rubin page"), ("MI355X", "MI455X")]
    by = {g.name: g for g in GPUS}
    for a, b in pairs:
        x, y = by[a], by[b]
        print(f"{a} -> {b}: FP8 x{y.fp8_tflops / x.fp8_tflops:4.2f}  bandwidth x{y.hbm_tbs / x.hbm_tbs:4.2f}  capacity x{y.hbm_gb / x.hbm_gb:4.2f}")

def power_per_gpu():
    print("\nPower per GPU by boundary (kW)")
    for name, kw, gpus, boundary in [("DGX B200", 14.3, 8, "system, maximum"),
                                     ("GB200 NVL72", 120.0, 72, "rack"),
                                     ("Rubin facility", 100000.0, 40000, "facility, boundary unstated")]:
        print(f"{name:15s} {kw / gpus:5.2f} kW per GPU  ({boundary})")

if __name__ == "__main__":
    table_ridge()
    for w in (20, 40, 70, 140):
        decode_bound(w)
    generation_steps()
    power_per_gpu()
```

### Appendix A.5: Chapter 5 artefacts (TPUs and custom ASICs)

Three artefacts: the full script behind Table 5.7 of Chapter 5, a template for the five questions of the practical guide, and an illustrative AI Decision Record for Nordvik Region. All values are illustrative or taken from the ledger `research/claims_05.md` as of 2026-12-04; the grade of every derived number is E5.

#### A.5.1 Decode ceiling and chip-hour calculator (Python)

```python
"""Chapter 5 worked example: bandwidth-bound decode ceiling per chip-hour.

Reads the YAML block of the worked example (saved as ch05_ceiling.yaml) and prints Table 5.7.
Boundary: chip-hour at list price; excludes KV cache, interconnect, utilisation, power and staff.
Result is a ceiling (a lower bound on chip cost per million tokens), not a measured cost per token.
"""
import sys
import yaml

def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)

def ceiling_tokens_per_s(hbm_gb_s, weight_gb, batch=1):
    """Each decoded token reads all weights once; batch tokens share one read while bandwidth-bound."""
    return batch * hbm_gb_s / weight_gb

def usd_per_million_tokens(usd_per_hour, tokens_per_s):
    return usd_per_hour / (tokens_per_s * 3600.0) * 1.0e6

def compute_ceiling_tokens_per_s(peak_tflops, params_billion, flop_per_param=2):
    """Compute-bound ceiling per chip at the stated peak (precision and dense/sparse as in the source)."""
    return peak_tflops * 1.0e12 / (flop_per_param * params_billion * 1.0e9)

def main(path):
    d = load(path)
    w = d["model"]["weight_gb"]
    print(f"{'part':16s} {'GB/s':>6s} {'USD/h':>8s} {'tok/s b1':>9s} {'USD/M b1':>9s} {'USD/M b64':>10s}")
    for c in d["chips"]:
        t1 = ceiling_tokens_per_s(c["hbm_gb_s"], w)
        print(f"{c['name']:16s} {c['hbm_gb_s']:6d} {c['usd']:8.4f} {t1:9.1f} "
              f"{usd_per_million_tokens(c['usd'], t1):9.2f} "
              f"{usd_per_million_tokens(c['usd'], 64 * t1):10.3f}")
    # Ridge for Ironwood at FP8 (4,614 TFLOPS peak, dense or sparse not stated by the vendor)
    t_c = compute_ceiling_tokens_per_s(4614, d["model"]["parameters_billion"],
                                       d["model"]["flop_per_parameter_per_token"])
    t_b = ceiling_tokens_per_s(7380, w)
    print(f"Ironwood compute ceiling {t_c:,.0f} tok/s; bandwidth ceiling reaches it at batch {t_c / t_b:.0f}")
    # European premium on Google list prices (same product, different region)
    for name, eu, us in (("Ironwood", 13.20, 12.00), ("Trillium", 2.97, 2.70), ("v5e", 1.56, 1.20)):
        print(f"{name}: European list premium {100 * (eu / us - 1):.0f}%")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ch05_ceiling.yaml")
```

#### A.5.2 Custom-silicon figure intake record (YAML template)

```yaml
# Template: one record per candidate and per figure that enters a decision (Chapter 5, practical guide)
record: CSF-NR-0501            # illustrative identifier, Nordvik Region, Chapter 5, sequence 01
as_of: 2026-12-04
candidate: managed assistant service on vendor custom silicon   # illustrative
figure:
  quantity: peak throughput              # peak, ratio, price, result
  value: 2.52
  unit: PFLOPS
  precision: FP8
  dense_or_sparse: not stated            # if not stated, do not compare across vendors
  scope: chip                            # chip, package, node, rack
source:
  number: 525
  grade: E3                              # E1 to E5; vendor specification
  run_by: vendor
  date: 2025-12-02
baseline_of_ratio: null                  # part, generation, software, model, context, latency; null if none
price_basis:
  purchase_model: on-demand              # on-demand, committed, capacity-block
  region: eu-north-1
  date: 2026-12-03
  per: chip-hour
throughput_measured:
  model: null                            # required before a chip-hour price becomes a token price
  tokens_per_s: null
vendor_support_lifetime_years: null      # ask; Inf1 support ended less than seven years after launch
decision: do-not-compare-until-basis-stated
```

#### A.5.3 AI Decision Record, Nordvik Region (illustrative)

```yaml
aidr: AIDR-1700                # illustrative, reserved range 1700 to 1749
title: Custom silicon is bought as a property of a managed service, not as capacity
status: proposed
as_of: 2026-12-04
organisation: Nordvik Region   # illustrative
context:
  demand: [W2 Prefill, W3 Decode, W4 Retrieve and embed]
  constraints: [residency rules for health and social-care records, public procurement]
decision:
  - do not procure custom-silicon capacity directly
  - require each managed-service supplier to state silicon, region, price per million tokens at a stated model and latency, and software support lifetime
  - record any figure used in the decision with the intake record of A.5.2
exit_conditions:
  - supplier cannot state the silicon or the region
  - price per million tokens is not given at a stated model and latency
review: when the supplier's silicon changes or a new generation is announced
evidence: [525, 531, 532, 544]
```

### Appendix A fragment: Chapter 6, latency-versus-capacity screening

Illustrative. Inputs are cited specifications (source numbers in the chapter); every derived value is E5. Run with Python 3 and PyYAML; the script prints the units needed and the decode ceiling for each candidate and checks them against a target.

```yaml
screening_record:
  id: HWD-NR-0602
  as_of: 2026-12-04
  workload: {class: "W3 Decode", model_parameters: 70000000000, bytes_per_weight: 1, kv_cache_included: false}
  target: {tokens_per_second_per_user: 20}
  candidates:
    - {name: hbm_gpu_h100_sxm,  memory_gb_per_unit: 80,    bandwidth_gb_s_per_unit: 3350,     source: 677}
    - {name: wafer_scale_wse3,  memory_gb_per_unit: 44,    bandwidth_gb_s_per_unit: 21000000, source: 601}
    - {name: sram_rack_lpx,     memory_gb_per_unit: 128,   bandwidth_gb_s_per_unit: 40000000, source: 624}
    - {name: lp30_chip,         memory_gb_per_unit: 0.5,   bandwidth_gb_s_per_unit: 150000,   source: 624}
    - {name: groq_gen1_chip,    memory_gb_per_unit: 0.2307, bandwidth_gb_s_per_unit: null,    source: 622}
    - {name: graphcore_gc200,   memory_gb_per_unit: 0.9,   bandwidth_gb_s_per_unit: null,     source: 637}
    - {name: sn40l_hbm_tier,    memory_gb_per_unit: 68.72, bandwidth_gb_s_per_unit: 1800,     source: 656}
    - {name: blackhole_p150_gddr6, memory_gb_per_unit: 32, bandwidth_gb_s_per_unit: 512,     source: 641}
    - {name: corsair_capacity_mem, memory_gb_per_unit: 256, bandwidth_gb_s_per_unit: null,   source: 647}
    - {name: fpga_hbm_v80,      memory_gb_per_unit: 32,    bandwidth_gb_s_per_unit: 820,      source: 665}
  review_point: "next generation of any candidate, or a result published under a stated method"
  grade: E5
```

```python
import math, yaml, sys
rec = yaml.safe_load(open(sys.argv[1]))["screening_record"]
w = rec["workload"]
for bytes_per_weight in (1, 2):
    gb = w["model_parameters"] * bytes_per_weight / 1e9
    print(f"--- weights {gb:.0f} GB ({bytes_per_weight} byte per weight) ---")
    for c in rec["candidates"]:
        units = math.ceil(gb / c["memory_gb_per_unit"])
        bw = c["bandwidth_gb_s_per_unit"]
        ceiling = units * bw / gb if bw else None   # aggregate bandwidth / weight bytes, perfect parallel read
        ok = None if ceiling is None else ceiling >= rec["target"]["tokens_per_second_per_user"]
        print(f"{c['name']:24s} units={units:5d} ceiling={ceiling} meets_target={ok}")
```

Reading: a ceiling is an upper bound for one stream, not a prediction; a candidate that fails the target is rejected, a candidate that passes is asked for a measured result at stated model, precision, context and concurrency. Where bandwidth is null the source gives no per-unit figure.

## Appendix A fragment, Chapter 7: arithmetic check and placement record

Illustrative. The Python script recomputes every derived number of Chapter 7 (decode ceiling, operations per byte, fibre delay, transfer-time sensitivity, bandwidth ratios, the batch regime of the MLPerf CPU result). Run it with `python3 calc.py`; the YAML record of the chapter is repeated below.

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
    for name, s, o in (("H200", 7376.60, 7796.59), ("B300", 20420.4, 21266.1), ("8xB300", 156867, 161767)):
        print("cpu node as % of", name, round(100 * 1139.51 / s, 1), round(100 * 1916.74 / o, 1))
    # batch regime of the MLPerf CPU result (source 713): 8 GB INT8 weights, two sockets at 844.8 GB/s peak
    bw_node = 2 * 12 * 8800 * 8 / 1000            # GB/s
    ceiling = bw_node / 8                         # tokens/s at batch 1
    print("batch-1 ceiling", bw_node, round(ceiling, 1), "x Server", round(1139.51 / ceiling, 2), "x Offline", round(1916.74 / ceiling, 2))
    print("TB/s needed if weights streamed once per token", 8 * 1139.51 / 1000, 8 * 1916.74 / 1000)
    print("assumed AMX peak TOPS per socket at 2.0 GHz", 128 * 2048 * 2.0e9 / 1e12)
    print("max streams at 10 tokens/s each", 1139.51 / 10)
    print("measured NPU decode as share of 45 TOPS peak", 0.263 * 4 / (45e12 / 135e9))
    for gbit in (0.1, 1, 10):
        for km in (50, 500):
            print("transfer/propagation", gbit, "Gbit/s", km, "km", round(transfer_s(53.5, gbit * 1000) * 1000 / rtt_ms(km)))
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
  uplink_mbit_s:  {value: 1000, basis: assumption, sensitivity: [100, 10000]}
  distance_km:    {value: 500, basis: assumption, sensitivity: [50]}
  fibre_index:    {value: 1.4682, source: 795, grade: E3}
  module_memory_gb: {value: 16, basis: assumption}
  usable_share:   {value: 0.5, basis: assumption}
  model_gb:       {value: 2.0, basis: assumption, note: "imaging model, not sourced"}
derived:                          # recomputed by the Python check in Appendix A
  rtt_propagation_ms: 4.9
  transfer_s: {low: 0.067, high: 0.428}
  transfer_over_propagation: 87   # at the high payload and 1 Gbit/s; 870 at 100 Mbit/s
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
  latency_argument: undecided     # transfer is about 87 times propagation at 1 Gbit/s
  decided_by: [latency_budget, residency, availability, fleet security duty]
  review_after: 2027-06-30
  evidence_to_collect: [joules per image at the meter, images by location]
```

### Appendix A, Chapter 8: long versions of the artefacts

#### A.8.1 Post-silicon watch list (illustrative, Nordvik Region)

```yaml
register: HWD-NR-0801
kind: post-silicon-watch-list
illustrative: true
as_of: 2026-12-04
review_interval_months: 6
next_review: 2027-06-04
owner_role: hardware architect
sponsor_role: architecture board
reviewer_role: independent reviewer
reviewer_rule: re-open at least two cited sources per review
scale: [research, demonstrator, limited_product, product]
rules:
  vendor_statement_moves_up: one class at most, never to product
  promotion_evidence: E1 or E2 at node or wall boundary, equal accuracy, model class in use
  removal: no new evidence for 24 months, or source corrected or withdrawn
  regrade_after_correction_days: 30
  max_entries: 8
entries:                     # best_result_grade: best grade of a figure in Tables 8.1 and 8.2; specifications, roadmaps and reviews are not results
  - id: W-01
    approach: co-packaged optics
    layer: L3
    workload_classes: [W1, W3]
    readiness: limited_product   # vendor statements move an entry one class at most
    best_result_grade: E4
    sources: [837, 838, 839, 841, 842, 844]
    note: three vendor statements on different products and metrics (3.5x, 5x, up to 5x; 10x, 15x); not comparable
    promote_when: field data on power and failure rate from a second operator
    second_source_condition: a second supplier offered in the platform bought
  - id: W-02
    approach: digital in-memory and in-DRAM inference
    layer: L2
    workload_classes: [W3]
    readiness: limited_product
    best_result_grade: E4
    sources: [816, 817, 818, 819, 826]
    note: one speedup at equal energy (Gimlet Labs, partly modelled), no joules per token
    promote_when: E1 energy per token at equal accuracy on a decoder model
  - id: W-03
    approach: photonic co-processor
    layer: L1
    workload_classes: [W3, W4]
    readiness: limited_product
    best_result_grade: E2        # laboratory results (830, 832); the offered product is E5
    offered_product_grade: E5
    sources: [830, 831, 832, 833, 834, 835, 836]
    note: per-channel rate only; modified model in the hybrid demonstration; LRZ reports 50 to 84 percent lower power between generations without a workload or boundary
    promote_when: E1 node-level result including conversion, memory and host
  - id: W-04
    approach: analogue in-memory
    layer: L2
    workload_classes: [W5]
    readiness: demonstrator
    best_result_grade: E2
    sources: [801, 814, 815]
    note: weight-stationary; attention digitised
    promote_when: transformer attention mapped without digital fallback
  - id: W-05
    approach: neuromorphic
    layer: L1
    workload_classes: [W5]
    readiness: demonstrator
    best_result_grade: E4        # NorthPole efficiency, Innatera, Akida; Hala Point specification is E3
    sources: [802, 805, 809, 811]
    note: edge parts vendor-reported only
    promote_when: matched transformer-class task at E1
  - id: W-06
    approach: superconducting and reversible logic
    layer: L1
    workload_classes: []
    readiness: research
    best_result_grade: E5
    sources: [845, 846]
    promote_when: published chip energy with cooling power inside the boundary
  - id: W-07
    approach: quantum for AI
    layer: none
    workload_classes: []
    readiness: research
    best_result_grade: E2
    sources: [847, 849, 851, 852, 857, 865]
    note: access through EuroHPC for evaluation only
    promote_when: end-to-end resource estimate for a named machine-learning task
review_log:
  - date: 2026-12-04
    change: register created
    reviewer_role: independent reviewer
```

#### A.8.2 From TOPS/W to joules per token, with sensitivity (illustrative)

```python
# Inputs from source 801 (Ambrogio et al., 2023) unless marked A (assumption).
eff = 12.4e12                # operations per joule, best of five chips, 8-bit inputs
eff_sys = 6.7e12             # the paper's estimated system-sustained figure
dev_per_chip = 35e6
cases = [                    # (label, weights, devices per weight, operations per joule)
    ("70e9, 3.1 dev/weight (A1, A3)", 70e9, 3.1, eff),
    ("70e9, 2.0 dev/weight (best chip)", 70e9, 2.0, eff),
    ("70e9, system estimate", 70e9, 3.1, eff_sys),
    ("13e9, 3.1 dev/weight", 13e9, 3.1, eff),
    ("7e9, 3.1 dev/weight", 7e9, 3.1, eff),
]
for label, w, dpw, e in cases:
    chips = w * dpw / dev_per_chip
    mj = w * 2 / e * 1e3     # A2: two operations per weight (weight matrices only)
    print(f"{label}: {chips:,.0f} chips, {mj:.2f} mJ per token")
print(f"A5, 9e6 weights per chip (45e6 weights / 5 chips, derived from 801): {70e9 / 9e6:,.0f} chips")
layers, width = 80, 8192     # A4
for ctx in (8192, 131072):
    ops = 4 * layers * width * ctx   # score and value products, two operations each, unscaled
    print(f"attention at {ctx} tokens: {ops:.3e} operations, {ops / 1.4e11:.2f} of the weight operations")
```

Output: 6,200 chips and 11.29 mJ; 4,000 chips and 11.29 mJ; 6,200 chips and 20.90 mJ; 1,151 chips and 2.10 mJ; 620 chips and 1.13 mJ; 7,778 chips at A5; attention 2.147e+10 operations (0.15 of the weight operations) at 8,192 tokens and 3.436e+11 (2.45) at 131,072. Attention runs digitally, at an efficiency the sources do not give, so these counts are not converted to joules. The 11.29 mJ is a floor, at the best chip's efficiency, for the weight matrices at the chip boundary, not joules per token at the wall.

### Appendix A: Chapter 9, memory budget model (long version)

The chapter shows a short budget (under 60 lines) for one model and one node. This long version holds three public models and one counterfactual, three context lengths and a script that recomputes the table. Every input is a specification or a marked assumption; the output is an estimate (E5) at peak bandwidth and is not a measurement. Source numbers in the comments refer to the Sources of Chapter 9. Keep both files under version control and rerun the script when a model, a node or an assumption changes. The script needs PyYAML.

#### Budget file (`memory_budget.yaml`)

```yaml
# Appendix A, Chapter 9: memory budget model, long version (illustrative)
# GQA/MHA: kv_bytes_per_token = 2 x layers x kv_heads x head_dim x bytes_per_element
# MLA:     kv_bytes_per_token = (kv_lora_rank + qk_rope_head_dim) x layers x bytes_per_element
record: HWD-NR-0901
as_of: 2026-12-04
units: {gb: 1.0e+9 bytes, bandwidth: peak, specification}
assumptions:
  weight_bytes_per_param: 2        # BF16
  kv_bytes_per_element: 2          # BF16 cache
  reserve_fraction: 0.10           # activations, fragmentation, runtime; measure it; 0.0 gives a ceiling
  contexts: [8192, 32768, 131072]
node:
  accelerators: 8
  hbm_gb_each: 80                  # NVIDIA H100 SXM, specification (source 910)
  peak_bw_tb_s_each: 3.35          # specification, peak (source 910)
models:
  llama-3.1-70b:                   # sources 953, 954
    attention: gqa
    parameters: 70000000000        # nominal
    layers: 80
    kv_heads: 8
    head_dim: 128                  # derived: 8192 / 64
  llama-3.1-405b:                  # source 953
    attention: gqa
    parameters: 405000000000       # nominal
    layers: 126
    kv_heads: 8
    head_dim: 128                  # derived: 16384 / 128
  deepseek-v2:                     # sources 955, 956
    attention: mla
    parameters: null               # not verified in the evidence base
    context_stated: 131072         # 128K by the authors (source 955); the config file allows 163840 (source 956)
    layers: 60
    kv_lora_rank: 512
    qk_rope_head_dim: 64
  llama-3.1-70b-mha-counterfactual:
    attention: gqa
    parameters: 70000000000
    layers: 80
    kv_heads: 64
    head_dim: 128
```

#### Script (`memory_budget.py`)

```python
"""Appendix A, Chapter 9: recompute the memory budget table from budget.yaml (needs PyYAML)."""
import sys, yaml

def kv_bytes_per_token(m, a):
    b = a["kv_bytes_per_element"]
    if m["attention"] == "mla":
        return (m["kv_lora_rank"] + m["qk_rope_head_dim"]) * m["layers"] * b
    return 2 * m["layers"] * m["kv_heads"] * m["head_dim"] * b

def main(path):
    d = yaml.safe_load(open(path))
    a, n = d["assumptions"], d["node"]
    total_gb = n["accelerators"] * n["hbm_gb_each"]
    bw_gb_s = n["accelerators"] * n["peak_bw_tb_s_each"] * 1000
    print(f"node: {total_gb} GB, {bw_gb_s / 1000:.1f} TB/s aggregate peak")
    for name, m in d["models"].items():
        per_token = kv_bytes_per_token(m, a)
        weights = m["parameters"] * a["weight_bytes_per_param"] / 1e9 if m["parameters"] else None
        free = total_gb * (1 - a["reserve_fraction"]) - weights if weights is not None else None
        print(f"{name}: {per_token:,} B per token ({per_token / 1024:.1f} KiB), weights {weights} GB")
        for ctx in a["contexts"]:
            seq = per_token * ctx / 1e9
            line = f"  context {ctx:>7,}: {seq:7.2f} GB per sequence"
            if free is not None and free > 0:
                fit = int(free // seq)
                line += f", {fit} fit"
                if fit:
                    step_ms = (weights + fit * seq) / bw_gb_s * 1000
                    line += f", step floor {step_ms:.2f} ms, {fit / step_ms * 1000:,.0f} tokens/s per node"
            elif free is not None:
                line += ", weights exceed node memory"
            print(line)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "budget.yaml")
```

#### Output on 2026-12-04

The output below is the result of running the script on the file above. DeepSeek-V2 shows cache sizes only, because its parameter count is not verified in the evidence base; the 405B model does not fit on the node at BF16 because its nominal weights (810 GB) exceed 640 GB. The budget file carries a 10 per cent reserve; setting `reserve_fraction` to 0.0 gives the ceiling of 186, 46 and 11 sequences for Llama 3.1 70B.

```text
node: 640 GB, 26.8 TB/s aggregate peak
llama-3.1-70b: 327,680 B per token (320.0 KiB), weights 140.0 GB
  context   8,192:    2.68 GB per sequence, 162 fit, step floor 21.45 ms, 7,552 tokens/s per node
  context  32,768:   10.74 GB per sequence, 40 fit, step floor 21.25 ms, 1,882 tokens/s per node
  context 131,072:   42.95 GB per sequence, 10 fit, step floor 21.25 ms, 471 tokens/s per node
llama-3.1-405b: 516,096 B per token (504.0 KiB), weights 810.0 GB
  context   8,192:    4.23 GB per sequence, weights exceed node memory
  context  32,768:   16.91 GB per sequence, weights exceed node memory
  context 131,072:   67.65 GB per sequence, weights exceed node memory
deepseek-v2: 69,120 B per token (67.5 KiB), weights None GB
  context   8,192:    0.57 GB per sequence
  context  32,768:    2.26 GB per sequence
  context 131,072:    9.06 GB per sequence
llama-3.1-70b-mha-counterfactual: 2,621,440 B per token (2560.0 KiB), weights 140.0 GB
  context   8,192:   21.47 GB per sequence, 20 fit, step floor 21.25 ms, 941 tokens/s per node
  context  32,768:   85.90 GB per sequence, 5 fit, step floor 21.25 ms, 235 tokens/s per node
  context 131,072:  343.60 GB per sequence, 1 fit, step floor 18.04 ms, 55 tokens/s per node
```

## Appendix A fragment, Chapter 10 (Numerical formats, quantisation and sparsity)

### A.10.1 Batch-1 decode ceiling: the long version

Reproduces Table 10.3 of Chapter 10 and the context cases quoted in its text. Inputs are vendor peak bandwidths and capacities (decimal units); every input is cited in the chapter or marked there as an assumption. The checks at the end fail if the chapter's figures drift.

```python
"""Batch-1 decode ceiling for Llama 3.1 70B (Chapter 10). Ceiling, not a prediction."""

MODEL = dict(params=70e9, layers=80, kv_heads=8, head_dim=128)   # Llama 3.1 70B
GPUS = {"H100": (80, 3.35), "H200": (141, 4.8), "B200": (180, 8.0)}  # GB, TB/s (B200 derived)
FORMATS = {"BF16": 16.0, "FP8": 8.0, "INT4 g128": 4 + 16 / 128,
           "MXFP4": 4 + 8 / 32, "NVFP4": 4 + 8 / 16}               # effective bits per element
NATIVE_4BIT = {"MXFP4": {"B200"}, "NVFP4": {"B200"}}                # others: storage only


def kv_bytes_per_token(layers, kv_heads, head_dim, kv_bits):
    return 2 * layers * kv_heads * head_dim * kv_bits / 8


def ceiling(weight_bits, bandwidth_tbs, capacity_gb, context=0, kv_bits=16, **m):
    weight_gb = m["params"] * weight_bits / 8 / 1e9
    kv_gb = kv_bytes_per_token(m["layers"], m["kv_heads"], m["head_dim"], kv_bits) * context / 1e9
    read_gb = weight_gb + kv_gb
    if read_gb > capacity_gb:
        return None
    return {"weight_gb": weight_gb, "kv_gb": kv_gb, "spare_gb": capacity_gb - read_gb,
            "tok_s": bandwidth_tbs * 1e3 / read_gb}


def table_10_3():
    rows = []
    for fmt, bits in FORMATS.items():
        cells = []
        for gpu, (cap, bw) in GPUS.items():
            if fmt in NATIVE_4BIT and gpu not in NATIVE_4BIT[fmt]:
                cells.append("not native")
                continue
            r = ceiling(bits, bw, cap, **MODEL)
            cells.append("does not fit" if r is None else f"{r['tok_s']:.1f} ({r['spare_gb']:.1f})")
        rows.append((fmt, bits, MODEL["params"] * bits / 8 / 1e9, cells))
    return rows


def context_cases():
    cap, bw = GPUS["H200"]
    rows = []
    for ctx in (8192, 32768, 131072):
        row = [ctx]
        for kv_bits in (16, 8):
            r = ceiling(8.0, bw, cap, context=ctx, kv_bits=kv_bits, **MODEL)
            row += [round(r["kv_gb"], 1), round(r["tok_s"], 1)]
        rows.append(row)
    return rows


def measured_fraction(measured_tok_s=198, weights_gib=8.5, bandwidth_tbs=3.35):
    """Llama 3.1 8B, FP8, one H100, batch 1 (source 1090); SXM bandwidth assumed."""
    ceiling_tok_s = bandwidth_tbs * 1e12 / (weights_gib * 1024 ** 3)
    return ceiling_tok_s, measured_tok_s / ceiling_tok_s


if __name__ == "__main__":
    for row in table_10_3():
        print(row)
    for row in context_cases():
        print(row)
    c, f = measured_fraction()
    print(f"8B FP8 ceiling {c:.0f} tok/s, measured fraction {f:.2f}")
    assert round(ceiling(8, 3.35, 80, **MODEL)["tok_s"], 1) == 47.9
    assert round(ceiling(4.5, 8.0, 180, **MODEL)["tok_s"], 1) == 203.2
    assert context_cases()[2] == [131072, 42.9, 42.5, 21.5, 52.5]
    assert round(f, 2) == 0.54
```

### A.10.2 Precision record: the long version

A complete `precision-record` with the fields the short version in the chapter leaves out: per-slice sizes, the decision rule, the sampling settings, the sign-off and the declaration reference. Values are illustrative; identifiers follow the book's reserved formats. The keys for sign-off are the same in every record of the chapter: `owner`, `validator`, `agreed_by` (tolerance) and `signed_by` (decision).

```yaml
precision_record:
  ledger_entry: "TKL-<NR|HM>-10SS"   # token-ledger target; the placeholder is filled per organisation
  as_of: 2026-12-04
  owner: model-owner
  validator: validation-function
  model:
    name: "<model and version>"
    source_hash: "<hash of the reference checkpoint>"
    reference_precision: bf16
    reference_evaluated_by: provider
  hardware:
    accelerator: "<product and memory size>"
    count_per_replica: 1
    driver_runtime: "<versions>"
    inference_engine: "<name and version>"
    kernels: "<names and versions, including any 2:4 kernel>"
  formats:
    weights:     {format: fp8_e4m3, scale: per_channel, effective_bits: 8.0}
    activations: {format: fp8_e4m3, scale: dynamic_per_token, effective_bits: 8.0, scale_upper_bound: "<stated if used>"}
    kv_cache:    {format: fp8_e4m3, effective_bits: 8.0}
    average_bits_all_parameters: "<model bytes x 8 / parameters>"
    kept_higher: [embeddings, output_head, attention_scores, normalisation]
    sparsity: {pattern: none, peak_convention: dense}
  calibration:
    data: "<set name and hash>"
    method: "<named method and version>"
    excluded_from_test: true
  tests:
    workload_set: {name: "<held-out set>", items: 1000, sha256: "<hash>", source: "<traffic or tasks>"}
    slices:                      # items counted per slice; slices may overlap
      - {name: language_primary, items: 250}
      - {name: language_secondary, items: 250}
      - {name: long_context_max, items: 250, context_tokens: "<longest served>"}
      - {name: hard_task_class, items: 250}
      - {name: declared_accuracy_metric, items: 250}
    measures: [score_per_slice, flip_rate, score_spread_over_repeats, reward_distribution_check]
    sampling: {temperature: "<as deployed>", top_p: "<as deployed>"}
    repeats: 3
  tolerance:
    fixed_on: "<date, before the first run>"
    rule: "observed_delta + z * sqrt(flip_rate / items) <= max"
    z_headline: 1.645
    z_slice: 2.33
    assumed_flip_rate: 0.05
    score_delta_max: 0.02
    slice_score_delta_max: 0.05
    flip_rate_max: 0.05          # compared as observed
    agreed_by: service-owner
  results_ref: "<path in version control>"
  retest_on: [driver, kernel, inference_engine, model, calibration, precision, hardware_generation]
  retest_interval_months: 6
  decision: {status: pending, date: null, signed_by: [validation-function, model-owner]}
  declared_in_instructions_for_use: {applies_if: high_risk, article: "15(3)", metrics_ref: "<where the declared metrics are>"}
```

### A.10.3 The decision rule of the practical guide

The rule of step 5: a score passes if the observed delta plus z times the square root of the flip rate over the items is within the tolerance. The standard-error term is the binomial approximation for a paired score difference when flips run in both directions, an assumption of the book. The checks reproduce the figures in the chapter.

```python
from math import sqrt

def bound(z, flip_rate, items):
    return z * sqrt(flip_rate / items)

def min_items(z, flip_rate, tolerance):
    return z * z * flip_rate / tolerance ** 2          # no observed delta; the default is twice this

assert round(bound(1.645, 0.05, 1000), 3) == 0.012     # template headline, 1.2 points
assert round(bound(2.33, 0.05, 250), 3) == 0.033       # template slice, 3.3 points
assert round(bound(2.33, 0.05, 400), 3) == 0.026       # Nordvik slice against 0.04
assert round(bound(2.33, 0.03, 800), 3) == 0.014       # Hansa slice against 0.02
assert round(bound(2.33, 0.05, 200), 3) == 0.037       # a 200-item slice: 3.7 points
assert round(min_items(2.33, 0.05, 0.05)) == 109 and round(2 * min_items(2.33, 0.05, 0.05)) == 217   # 108.58 and 217.2
assert round(min_items(2.33, 0.03, 0.02)) == 407 and round(2 * min_items(2.33, 0.03, 0.02)) == 814   # Hansa
```

### A.10.4 Inputs behind the ratios of Table 10.2

Peak specifications from the cited vendor pages, as recorded in the ledger (`research/claims_10.md`). Units as printed. The ratios of the table are the quotients of these figures; the Trainium3 per-NeuronCore ratio is AWS's statement.

| Chip | Figures used | Ledger rows |
|---|---|---|
| A100 | BF16 312, INT8 624, INT4 1,248 (dense) | C10-B04 |
| H100, H200 | With sparsity: FP8 3,958, BF16 1,979 TFLOPS; dense is half, derived | C10-B07 |
| HGX B200, B300 | Eight-GPU baseboards, as printed (sparse unless marked; dense is half): B200 FP4 144 sparse and 72 dense, FP8/FP6 72 sparse and 36 dense (derived), FP16/BF16 36 sparse and 18 dense (derived) PFLOPS; B300 FP4 dense 108, with FP8/FP6 and FP16/BF16 as B200. Ratios: FP8 : BF16 = 72/36 = 36/18 = 2.0 on either convention; FP4 dense : FP8 dense = 72/36 = 2.0 (B200) and 108/36 = 3.0 (B300) | C10-B11, C10-B15 |
| Vera Rubin | Per GPU (page 1041 and the HGX NVL8 page 1027): FP8/FP6 training 17.5, FP16/BF16 4, NVFP4 training 35 (dense) and NVFP4 inference 50 (sparse) PFLOPS, INT8 250 TOPS (1027 only); HGX NVL8 system 400 and 270 PFLOPS, so 270/8 = 33.75, not 35 | C10-B16, C10-F02, C10-G01, C10-G02 |
| MI355X | FP8 5.0332, BF16 2.5166, FP4 10.0663 PFLOPS (dense) | C10-B24 |
| TPU v5p, v6e, Ironwood | v5p 459 and v6e 918 TFLOPS, FP8 row equal to BF16; Ironwood FP8 4,614, BF16 2,307 TFLOPS | C10-B27, C10-B28 |
| Trainium2 | FP8 1,299, BF16 667, sparse 2,563 TFLOPS | C10-B30 |
| Trainium3 | Chip: MX 2,517, BF16 671 TFLOPS; per NeuronCore 315 and 79; sparse row 2,517 for three formats | C10-B31, C10-A66, C10-F03 |
| Gaudi 3 | FP8 and BF16 both 1,678 TFLOPS | C10-B33 |

## Appendix A fragment: Chapter 11, Interconnect

### A.11.1 Collective-cost model (long version)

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

### A.11.2 Fabric acceptance test (long version)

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

### Appendix A: Chapter 12, portability test manifest (full version)

The manifest below is the long version of the artefact in Chapter 12. Identifiers are illustrative (Nordvik Region), in the book's form HWD-NR-NNSS and TKL-NR-NNSS with NN the chapter number; they are issued for this example only. Every threshold, budget and interval is a default to adapt to the workload, the contract and the organisation's risk appetite, and none comes from a source. Keep the file in version control next to the AI Decision Record that cites it, and rerun it at the retest interval. The `rented` variant measures what a cloud tenant can meter; the `owned` variant adds the wall-power, rack and multi-node terms.

```yaml
# portability-test.yaml, full version (Chapter 12). Illustrative values; defaults to adapt.
version: 1
as_of: 2026-12-04
variant: rented                          # rented | owned
owner_role: platform architect
inputs:
  hardware_demand_profile: HWD-NR-2501   # illustrative identifier
  token_ledger_target: TKL-NR-2501       # illustrative identifier
platforms:
  incumbent:   {name: platform-a, role: baseline,              scope: instance}
  candidate:   {name: platform-b, role: portability candidate, scope: instance}
  exit_target: {name: platform-c, role: exit rehearsal,        scope: instance}
pinned:                                  # recorded per platform at run time
  model: open-weight-model-m
  model_hash: to-be-recorded
  precision: fp8
  context_tokens: 8192                   # input plus output tokens of every workload must fit
  software:
    engine: {name: to-be-recorded, version: to-be-recorded}
    framework: {name: to-be-recorded, version: to-be-recorded}
    kernel_library: {name: to-be-recorded, version: to-be-recorded}
    collectives: {name: to-be-recorded, version: to-be-recorded}
    driver: {version: to-be-recorded}
    os: {version: to-be-recorded}
workloads:
  - {id: w2-prefill, class: W2, input_tokens: 8000, output_tokens: 1, concurrency: [1, 8, 32], latency: {p95_time_to_first_token_ms: 1500}}
  - {id: w3-decode, class: W3, input_tokens: 1024, output_tokens: 512, concurrency: [1, 8, 32, 128], latency: {p95_inter_token_ms: 50}}
  - {id: w4-embed, class: W4, input_tokens: 512, output_tokens: 0, concurrency: [32, 128], latency: {p95_request_ms: 200}}
  - {id: w1-finetune-small, class: W1, steps: 200, optional: true}
measure:
  data: buyer-own                        # open benchmarks use random inputs and no prefix caching
  prefix_caching: as-in-production
  repetitions: 3
  warm_up_excluded: true
  multi_node_job: {largest_in_contract: true, collectives_test: true, applies_to_variant: owned}
  ledger_terms:
    tokens_per_second_per_user: {required: true}
    tokens_per_second_per_accelerator: {required: true}
    tokens_per_second_per_rack: {only_where_scope_allows: true, applies_in_this_example: false}  # all platforms are instance scope
    joules_per_token_at_wall: {report_only: true, applies_to_variant: owned, boundary: node_at_wall, cooling_inside: false}
    euro_per_million_tokens: {source: cost model of Chapter 21, rented_basis: contract price}
porting:
  budget_engineer_days: 10
  record: [lines_changed, kernels_replaced, libraries_without_equivalent, upstream_patches, translation_tools_used]
  over_budget_outcome: not-portable-at-this-budget
correctness:
  evaluation_set: held-out
  checked_before_speed: true
thresholds:                              # candidate against incumbent, at each workload's latency target
  quality: {metric: held_out_task_score, max_relative_drop: 0.01}
  throughput: {term: tokens_per_second_per_accelerator, viable: 0.70, equivalent: 0.90}
  cost: {term: euro_per_million_tokens, ratio: candidate_over_incumbent, max: 1.25}
  latency_target_met: required
exit:
  rehearsal_max_hours: 48
  rehearsal_metric: hours_to_first_correct_token
  retest_interval_months: 6
  next_test_date: 2027-06-04             # as_of plus retest_interval_months
  retest_also_when: [engine_major_release, new_hardware_generation, contract_renewal]
licence_checklist:                       # given to legal counsel; no legal reading is made here
  components: [driver, toolkit, kernel_library, collectives, serving_engine, container_images]
  questions:
    - clauses_on_translation_or_redistribution_of_generated_output
    - closed_binary_kernels_inside_open_engines
    - redistribution_and_audit_rights
    - termination_and_export_terms
evidence:
  run_by_buyer_with_stated_method: E1
  run_by_vendor: E4
  measurer: {independent_of_vendors: true}
  record_for_each_result: [grade, date, software_versions, boundary]
fail_if:
  - quality_drop_above_max
  - throughput_below_viable
  - cost_ratio_above_max
  - latency_target_not_met
  - porting_budget_exceeded
  - exit_rehearsal_over_max_hours
report:
  contents: [ledger_terms_both_platforms, porting_record, correctness, exit_time, licence_list, pass_fail_per_threshold, grades, next_test_date]
  signed_by: [platform architect, workload owner, independent measurer]
```

### Chapter 13: Training hardware: longer artefacts

Revised 2026-12-04 (round 1). Five scripts and one record back the worked numbers of Chapter 13. Each prints its results, which are reproduced below it, and each states the grade of its inputs. All results are E5 (estimates or the book's own arithmetic) unless a line says otherwise. They need only the Python standard library, except `notification_check.py`, which needs PyYAML to read a run record, and `epoch_count.py`, which reads Epoch's CSV files. Keep them under version control next to the run records they check. The integrators copy this section into `docs/28_appendix_a_code_examples.md` as section A.13; the chapter points to sections A.13.1 to A.13.6.

#### A.13.1 Sizing of a dense run (`training_sizing.py`)

Compute from 6ND, model state at 16 bytes per parameter, accelerator-hours at an assumed MFU, and the pipeline bubble. The bubble is the source's ratio of bubble time to ideal compute time, (p - 1)/m; the idle share of the step is (p - 1)/(m + p - 1). Sources: 1301, 1302, 1303, 1305, 1368.

```python
"""Sizing of a dense training run: compute, memory, time, pipeline bubble.
Grades: formulas E2 (1301, 1302, 1303, 1305); H100 peak E2 as used by the Commission
guidelines (1368); MFU is an ASSUMPTION; every result is E5."""
import math

def compute_flop(params, tokens):            # 6ND (1301, 1302), dense model
    return 6 * params * tokens

def model_state_bytes(params, bytes_per_param=16):   # 2 + 2 + 12 bytes (1303); a recipe, not a law
    return bytes_per_param * params

def accelerator_hours(flop, peak_flops, mfu):
    return flop / (peak_flops * mfu) / 3600

def bubble(stages, microbatches):
    """Non-interleaved schedule, equal stage times (1305, section 2.2). Returns
    (bubble time as a fraction of ideal compute time, idle share of the step)."""
    ratio = (stages - 1) / microbatches                       # t_pb / t_id
    return ratio, (stages - 1) / (microbatches + stages - 1)  # idle / (idle + ideal)

if __name__ == "__main__":
    N, D = 70e9, 1.4e12                      # Chinchilla-shaped dense model (1302)
    PEAK = 989e12                            # H100 dense BF16, FLOP/s (1368)
    C = compute_flop(N, D)
    print(f"tokens per parameter      : {D / N:.0f}")
    print(f"training compute          : {C:.3g} FLOP")
    print(f"model state (16 B/param)  : {model_state_bytes(N) / 1e12:.2f} TB")
    print(f"min 80 GB devices for state: {math.ceil(model_state_bytes(N) / 80e9)} (no headroom)")
    for mfu in (0.3, 0.4, 0.5):
        h = accelerator_hours(C, PEAK, mfu)
        print(f"MFU {mfu:.1f}: {h:,.0f} H100-hours; "
              f"1,024 GPUs {h / 1024 / 24:.1f} days; 4,096 GPUs {h / 4096 / 24:.1f} days")
    for m in (64, 128, 256):                 # ASSUMPTION: micro-batches per step
        r, idle = bubble(16, m)
        print(f"pipeline p=16, m={m}: bubble {r:.1%} of ideal time; idle share of step {idle:.1%}")
```

Output:

```text
tokens per parameter      : 20
training compute          : 5.88e+23 FLOP
model state (16 B/param)  : 1.12 TB
min 80 GB devices for state: 14 (no headroom)
MFU 0.3: 550,500 H100-hours; 1,024 GPUs 22.4 days; 4,096 GPUs 5.6 days
MFU 0.4: 412,875 H100-hours; 1,024 GPUs 16.8 days; 4,096 GPUs 4.2 days
MFU 0.5: 330,300 H100-hours; 1,024 GPUs 13.4 days; 4,096 GPUs 3.4 days
pipeline p=16, m=64: bubble 23.4% of ideal time; idle share of step 19.0%
pipeline p=16, m=128: bubble 11.7% of ideal time; idle share of step 10.5%
pipeline p=16, m=256: bubble 5.9% of ideal time; idle share of step 5.5%
```

#### A.13.2 Checkpoint size and overhead (`checkpoint_model.py`)

Checkpoint size for 12, 14 and 16 bytes per parameter, write time at three bandwidths, the Llama 3 interruption rate, the Meta cluster failure rate, and the first-order and exact interval models with a 5-minute restart (assumption). Sources: 1303, 1312, 1322.

```python
"""Checkpoint size and checkpoint overhead for a large dense run.
Inputs: 1303 (bytes per parameter), 1312 (failure counts, 54-day window, 16,384 GPUs),
1322 (node failure rate, MTTF projection). The interval rule is the first-order rule that
1322 attributes to Young and Daly; the primary papers were not read. The exact model assumes
exponentially distributed failures, a restart R after each failure and a write of delta
after each interval tau: effective = tau / (M e^(R/M) (e^((tau + delta)/M) - 1)). E5."""
import math

def checkpoint_tb(params, bytes_per_param):
    return params * bytes_per_param / 1e12

def first_order(delta, mttf, restart):
    tau = math.sqrt(2 * delta * mttf)                    # first-order best interval
    return tau, 1 - (delta / tau + tau / (2 * mttf)) - restart / mttf

def exact(tau, delta, mttf, restart):
    return tau / (mttf * math.exp(restart / mttf) * (math.exp((tau + delta) / mttf) - 1))

if __name__ == "__main__":
    P, GPUS = 405e9, 16384
    for b in (12, 14, 16):
        tb = checkpoint_tb(P, b)
        print(f"{b} B/param: {tb:.2f} TB; {tb * 1e6 / GPUS:.0f} MB per GPU if sharded evenly")
    for bw in (2e12, 100e9, 10e9):                      # whole fabric, 100 GB/s, 10 GB/s
        print(f"write at {bw / 1e9:,.0f} GB/s: {checkpoint_tb(P, 12) * 1e12 / bw:.1f} s (12 B/param)")
    per_day = 419 / 54                                  # unexpected interruptions per day (1312)
    m_llama = 24 / per_day * 3600
    print(f"Llama 3 window: {per_day:.1f} per day, one per {24 / per_day:.1f} h, "
          f"one per {GPUS * 54 * 24 / 419:,.0f} GPU-hours")
    node_rate = 6.50 / 1000 * (GPUS / 8)               # RSC-1 node failures per day (1322)
    print(f"RSC-1 rate at {GPUS} GPUs: {node_rate:.1f} per day, MTTF {24 / node_rate:.1f} h")
    print(f"writing 4.86 TB in 30 s needs {4.86e12 / 30 / 1e9:.0f} GB/s, "
          f"{4.86e12 / 30 / 2e12:.0%} of 2 TB/s")
    cases = [("M=1.8 h, write 300 s", 300, 1.8 * 3600), ("M=2.5 h, write 10 s", 10, 2.5 * 3600),
             ("M=3.1 h, write 300 s", 300, m_llama), ("M=3.1 h, write 60 s", 60, m_llama),
             ("M=3.1 h, write 30 s", 30, m_llama), ("M=3.1 h, write 10 s", 10, m_llama)]
    for name, d, m in cases:
        tau, eff1 = first_order(d, m, 300)              # ASSUMPTION: 5-minute restart
        best = max(range(10, 20000, 5), key=lambda t: exact(t, d, m, 300))
        print(f"{name}: first order {tau / 60:.0f} min, {eff1:.2f}; "
              f"exact best {best / 60:.0f} min, {exact(best, d, m, 300):.2f}")
```

Output:

```text
12 B/param: 4.86 TB; 297 MB per GPU if sharded evenly
14 B/param: 5.67 TB; 346 MB per GPU if sharded evenly
16 B/param: 6.48 TB; 396 MB per GPU if sharded evenly
write at 2,000 GB/s: 2.4 s (12 B/param)
write at 100 GB/s: 48.6 s (12 B/param)
write at 10 GB/s: 486.0 s (12 B/param)
Llama 3 window: 7.8 per day, one per 3.1 h, one per 50,677 GPU-hours
RSC-1 rate at 16384 GPUs: 13.3 per day, MTTF 1.8 h
writing 4.86 TB in 30 s needs 162 GB/s, 8% of 2 TB/s
M=1.8 h, write 300 s: first order 33 min, 0.65; exact best 30 min, 0.69
M=2.5 h, write 10 s: first order 7 min, 0.92; exact best 7 min, 0.92
M=3.1 h, write 300 s: first order 43 min, 0.74; exact best 40 min, 0.76
M=3.1 h, write 60 s: first order 19 min, 0.87; exact best 19 min, 0.88
M=3.1 h, write 30 s: first order 14 min, 0.90; exact best 13 min, 0.90
M=3.1 h, write 10 s: first order 8 min, 0.93; exact best 8 min, 0.93
```

#### A.13.3 Energy at stated boundaries and the ledger pre-view (`energy_full.py`)

The MLPerf Training Llama 3.1 405B rows at 512 accelerators (E1, vendor-run), the time ratios and the software factor, the energy of the slice at stated boundaries (E3 inputs, E5 results, including the v5.1 GB200 row of 1,208 kWh), the full-run bracket and a pre-view of the training ledger terms for Llama 3.1 405B from Meta's model card (E4 inputs; Chapter 15 owns the record), and the Patterson cross-check with its PUE basis. Sources: 1312, 1323, 1335, 1342, 1356, 1359, 1392.

```python
"""Appendix A, Chapter 13: MLPerf Training Llama 3.1 405B at 512 accelerators, time and
energy at stated boundaries, and a pre-view of the training ledger terms (Chapter 15 owns
the record). Time derived from E1 (source 1335, retrieved 2026-12-04); power E3 (1356,
1359, 1392) and one E1 measurement of another run (1335, v4.0 GPT-3); full-run inputs E4
(1312, 1342). Everything computed here is E5. Energy is before facility overhead."""

N = 512
RUNS = [  # (round, accelerator, submitter, minutes)
    ("v5.0", "H100", "NVIDIA", 269.12), ("v5.1", "H200", "Nebius", 237.61),
    ("v5.0", "GB200", "NVIDIA", 121.76), ("v5.0", "GB200", "CoreWeave", 121.09),
    ("v5.1", "GB200", "NVIDIA", 84.94), ("v5.1", "GB300", "NVIDIA", 64.61),
    ("v6.0", "GB300", "NVIDIA", 58.34)]
t = {(r, a, w): m for r, a, w, m in RUNS}
print("minutes to target, 512 accelerators (E1, vendor-run)")
for rnd, acc, who, m in RUNS:
    print(f"  {rnd} {acc:6s} {who:10s} {m:7.2f} min = {N * m / 60:7.0f} accelerator-hours")
h100, gb, gb51 = t[("v5.0", "H100", "NVIDIA")], t[("v5.0", "GB200", "NVIDIA")], t[("v5.1", "GB200", "NVIDIA")]
sw = 1 - gb51 / gb
print(f"time ratio H100 / GB200, v5.0 (two NeMo releases): {h100 / gb:.2f}")
print(f"GB200 v5.0 -> v5.1, software only: {sw:.1%} less time, factor {1 / (1 - sw):.2f}")
print(f"silicon-only ratio if the same software factor applied: {h100 / gb * (1 - sw):.2f}")
print(f"H200 / GB200 v5.1 {t[('v5.1','H200','Nebius')] / gb51:.2f}; "
      f"H200 / GB300 v5.1 {t[('v5.1','H200','Nebius')] / t[('v5.1','GB300','NVIDIA')]:.2f}; "
      f"H100 v5.0 / GB300 v6.0 {h100 / t[('v6.0','GB300','NVIDIA')]:.2f} (mixes silicon, software, precision)")

KW = {"H100 node maximum": 10.2 / 8, "H100 measured, other run": 0.973, "H100 board TDP": 0.700,
      "GB200 rack provisioned": 125 / 72, "GB200 rack nominal": 120 / 72, "GB200 rack limited": 90 / 72}
MIN = {"H100": h100, "GB200 v5.0": gb, "GB200 v5.1": gb51}
def kwh(label, run):
    return N * KW[label] * MIN[run] / 60
print("energy of the 512-accelerator slice, kWh (E5)")
for label in KW:
    run = "H100" if label.startswith("H100") else "GB200 v5.0"
    print(f"  {label:26s} {KW[label]:6.3f} kW/acc {N * KW[label]:7.1f} kW {kwh(label, run):6.0f} kWh")
print(f"  GB200 v5.1 rack nominal (newer software) {kwh('GB200 rack nominal', 'GB200 v5.1'):.0f} kWh")
for a, b in [("H100 node maximum", "GB200 rack provisioned"), ("H100 measured, other run", "GB200 rack nominal")]:
    print(f"  ratio {a} / {b}: {kwh(a, 'H100') / kwh(b, 'GB200 v5.0'):.2f}")

# full run, Meta model card (1342) and paper (1312): a pre-view of the training ledger terms
GPU_HOURS, TOKENS, FLOP = 30.84e6, 15.6e12, 3.8e25
print("full Llama 3.1 405B run, before facility overhead; boundary beside each figure")
for label, kw, boundary in [("GPU board power", 0.700, "accelerator only"),
                            ("measured H100 anchor", 0.973, "AC system, GPT-3 512-GPU run extrapolated, no scale-out network"),
                            ("DGX H100 node max", 1.275, "node ceiling")]:
    gwh = GPU_HOURS * kw / 1e6
    print(f"  {label:22s} {gwh:5.1f} GWh {gwh * 3.6e12 / TOKENS:5.2f} J per trained token [{boundary}]")
print(f"  trained tokens per second per GPU: {TOKENS / (GPU_HOURS * 3600):.0f} (all card GPU-hours assumed)")
print(f"  average FLOP/s per GPU: {FLOP / (GPU_HOURS * 3600) / 1e12:.0f} TFLOP/s = "
      f"{FLOP / (GPU_HOURS * 3600) / 989e12:.1%} of 989")
print(f"  slice share of full-run GPU hours: {N * h100 / 60 / GPU_HOURS:.4%}")
print(f"  16,384 GPUs at node maximum: {16384 * 1.275 / 1000:.1f} MW")
p = 1287e3 * (3.8e25 / 3.14e23)  # Patterson GPT-3 kWh scaled by FLOP ratio, includes PUE 1.10
for tf in (400, 342):
    eff = (tf / 700) / (24.6 / 330)
    print(f"  Patterson cross-check at {tf} TFLOP/s: efficiency ratio {eff:.1f} -> {p / eff / 1e6:.1f} GWh with PUE 1.10")
```

Output:

```text
minutes to target, 512 accelerators (E1, vendor-run)
  v5.0 H100   NVIDIA      269.12 min =    2296 accelerator-hours
  v5.1 H200   Nebius      237.61 min =    2028 accelerator-hours
  v5.0 GB200  NVIDIA      121.76 min =    1039 accelerator-hours
  v5.0 GB200  CoreWeave   121.09 min =    1033 accelerator-hours
  v5.1 GB200  NVIDIA       84.94 min =     725 accelerator-hours
  v5.1 GB300  NVIDIA       64.61 min =     551 accelerator-hours
  v6.0 GB300  NVIDIA       58.34 min =     498 accelerator-hours
time ratio H100 / GB200, v5.0 (two NeMo releases): 2.21
GB200 v5.0 -> v5.1, software only: 30.2% less time, factor 1.43
silicon-only ratio if the same software factor applied: 1.54
H200 / GB200 v5.1 2.80; H200 / GB300 v5.1 3.68; H100 v5.0 / GB300 v6.0 4.61 (mixes silicon, software, precision)
energy of the 512-accelerator slice, kWh (E5)
  H100 node maximum           1.275 kW/acc   652.8 kW   2928 kWh
  H100 measured, other run    0.973 kW/acc   498.2 kW   2234 kWh
  H100 board TDP              0.700 kW/acc   358.4 kW   1608 kWh
  GB200 rack provisioned      1.736 kW/acc   888.9 kW   1804 kWh
  GB200 rack nominal          1.667 kW/acc   853.3 kW   1732 kWh
  GB200 rack limited          1.250 kW/acc   640.0 kW   1299 kWh
  GB200 v5.1 rack nominal (newer software) 1208 kWh
  ratio H100 node maximum / GB200 rack provisioned: 1.62
  ratio H100 measured, other run / GB200 rack nominal: 1.29
full Llama 3.1 405B run, before facility overhead; boundary beside each figure
  GPU board power         21.6 GWh  4.98 J per trained token [accelerator only]
  measured H100 anchor    30.0 GWh  6.92 J per trained token [AC system, GPT-3 512-GPU run extrapolated, no scale-out network]
  DGX H100 node max       39.3 GWh  9.07 J per trained token [node ceiling]
  trained tokens per second per GPU: 141 (all card GPU-hours assumed)
  average FLOP/s per GPU: 342 TFLOP/s = 34.6% of 989
  slice share of full-run GPU hours: 0.0074%
  16,384 GPUs at node maximum: 20.9 MW
  Patterson cross-check at 400 TFLOP/s: efficiency ratio 7.7 -> 20.3 GWh with PUE 1.10
  Patterson cross-check at 342 TFLOP/s: efficiency ratio 6.6 -> 23.8 GWh with PUE 1.10
```

#### A.13.4 Compute plan and notification check (`notification_check.py`)

Recomputes the architecture-based and hardware-based estimates of a run record, applies the thresholds of Article 51(2) and the Commission's guidelines (indicative criterion, 30% margin, modification fraction) and names the allocation mode. The guidelines state 6PD for dense models with P the total number of parameters (paragraph 129) and contain no treatment of a mixture of experts, so a sparse model is computed on both readings (activated and total parameters). A planning aid, not legal advice; the role question (provider of a general-purpose AI model) stays with the compliance lead. Sources: 1367, 1368, 1380 to 1382, 1387, 1389. Run it as `python3 -I notification_check.py HWD-NR-1301.yaml`.

```python
"""Check a planned run against the AI Act compute thresholds and size the allocation.
Reads a run record (YAML as in Chapter 13) or uses the built-in cases. Sources: AI Act
Article 51(2) (1367); Commission guidelines C(2025) 7719, paragraphs 30-31, 59-61, 116-130
(1368); AI Factories access modes (1380 to 1382). A planning aid, not legal advice. E5.
The guidelines state 6PD for dense models with P the total number of parameters (paragraph
129) and say nothing on sparse models, so a mixture of experts is computed on both readings."""
import sys
import yaml

PEAK = {"A100": 312e12, "H100": 989e12, "GH200": 990e12}   # dense BF16 FLOP/s (1387, 1368, 1389)
INDICATIVE, PRESUMPTION, MARGIN = 1e23, 1e25, 0.30

def architecture_based(params, tokens, active_params=None):
    """6PD. For a mixture of experts pass the activated parameters too: returns both readings."""
    total = 6 * params * tokens
    return total if active_params is None else (6 * active_params * tokens, total)

def hardware_based(gpu_hours, chip, mfu):
    return gpu_hours * 3600 * PEAK[chip] * mfu

def classify(flop, modification_of=None):
    """modification_of: None, or the original model's compute (0 if unknown)."""
    if modification_of is not None:
        limit = (modification_of or INDICATIVE) / 3          # unknown original: one third of 1e23
        return ("modification above one third of original" if flop > limit
                else "modification below one third of original", limit)
    if flop > PRESUMPTION:
        return "above the Article 51(2) presumption: notify within two weeks", PRESUMPTION
    if flop >= PRESUMPTION / (1 + MARGIN):
        return "within the 30% band below 1e25: treat as potentially above", PRESUMPTION / (1 + MARGIN)
    if flop > INDICATIVE:
        return "above the indicative general-purpose criterion (1e23)", INDICATIVE
    return "below the indicative general-purpose criterion (1e23)", INDICATIVE

def allocation(gpu_hours):
    if gpu_hours > 50_000:
        return "Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)"
    return "Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity"

def evaluate(name, params, tokens, chip, gpu_hours, mfu, modification_of=None, active=None):
    a = architecture_based(params, tokens, active)
    h = hardware_based(gpu_hours, chip, mfu)
    readings = a if isinstance(a, tuple) else (a,)
    base = readings[0]
    agree = abs(h - base) / base <= MARGIN                   # divided by the architecture value
    verdict, limit = classify(max(max(readings), h), modification_of)
    print(f"{name}: arch {' / '.join(f'{x:.2e}' for x in readings)}, hardware {h:.2e}, "
          f"methods agree within 30%: {agree} ({abs(h - base) / base:.3f})")
    print(f"  {verdict} (limit {limit:.2e}); allocation: {allocation(gpu_hours)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        r = yaml.safe_load(open(sys.argv[1]))["run"]
        evaluate(r["purpose"], r["parameters"], r["tokens"], "H100", r["gpu_hours_planned"], r["mfu_planned"], 0)
    evaluate("fine-tune 7B on 2B tokens", 7e9, 2e9, "H100", 64, 0.4, modification_of=0)
    evaluate("Chinchilla-shaped 70B on 1.4T", 70e9, 1.4e12, "H100", 4.2e5, 0.4)
    evaluate("Llama 3 405B shaped", 405e9, 15.6e12, "H100", 30.84e6, 0.35)
    evaluate("planned near 8e24 (in the band)", 100e9, 13.3e12, "H100", 5.7e6, 0.4)
    evaluate("DeepSeek-V3 shaped, 37B of 671B active, H100 peak as stand-in", 671e9, 14.8e12, "H100", 2.664e6, 0.4, active=37e9)
```

Output with the record `HWD-NR-1301` of Chapter 13 as the argument:

```text
fine-tune an existing small dense language model (W1 Train, small): arch 8.40e+19, hardware 9.11e+19, methods agree within 30%: True (0.085)
  modification below one third of original (limit 3.33e+22); allocation: Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity
fine-tune 7B on 2B tokens: arch 8.40e+19, hardware 9.11e+19, methods agree within 30%: True (0.085)
  modification below one third of original (limit 3.33e+22); allocation: Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity
Chinchilla-shaped 70B on 1.4T: arch 5.88e+23, hardware 5.98e+23, methods agree within 30%: True (0.017)
  above the indicative general-purpose criterion (1e23) (limit 1.00e+23); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
Llama 3 405B shaped: arch 3.79e+25, hardware 3.84e+25, methods agree within 30%: True (0.014)
  above the Article 51(2) presumption: notify within two weeks (limit 1.00e+25); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
planned near 8e24 (in the band): arch 7.98e+24, hardware 8.12e+24, methods agree within 30%: True (0.017)
  within the 30% band below 1e25: treat as potentially above (limit 7.69e+24); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
DeepSeek-V3 shaped, 37B of 671B active, H100 peak as stand-in: arch 3.29e+24 / 5.96e+25, hardware 3.79e+24, methods agree within 30%: True (0.155)
  above the Article 51(2) presumption: notify within two weeks (limit 1.00e+25); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
```

#### A.13.5 Run record (`HWD-NR-1301.yaml`)

The record of the chapter, illustrative; run figures are assumptions of the book, thresholds are cited.

```yaml
# HWD-NR-1301: planned training run, compute plan and notification check.
# ILLUSTRATIVE (Nordvik Region). Run figures are assumptions; thresholds are cited.
id: HWD-NR-1301
status: illustrative
run:
  purpose: fine-tune an existing small dense language model (W1 Train, small)
  parameters: 7.0e+9          # assumption; dense, so total and activated parameters coincide
  tokens: 2.0e+9              # assumption
  accelerator: H100-80GB
  gpu_hours_planned: 64      # assumption: 8 GPUs for 8 hours; the compute implies 59
  mfu_planned: 0.40          # assumption; Llama 3 reports 0.38 to 0.43 (1312)
estimates:                   # FLOP, cumulative training compute
  architecture_based: 8.4e+19   # 6 x parameters x tokens (1368, paragraphs 127 to 129)
  hardware_based: 9.1e+19       # GPU hours x 3600 x 9.89e14 x 0.40 (1368, paragraphs 123 to 126)
  margin_accepted: 0.30        # guidelines: overall error margin of 30% (1368)
  methods_agree: true          # |9.1e+19 - 8.4e+19| / 8.4e+19 = 0.08, divided by the architecture value
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (1368); indicative, not a duty threshold
  systemic_risk_presumption: 1.0e+25           # AI Act Article 51(2) (1367)
  action_band_lower: 7.7e+24                   # book default: 1e25 / 1.3
  modification_fraction_of_original: 0.3333   # guidelines (1368)
  modification_fallback_if_original_unknown: 3.3e+22
result:
  ratio_to_indicative_criterion: 0.0008       # 8.4e+19 / 1e23
  ratio_to_modification_fallback: 0.0025      # 8.4e+19 / 3.3e+22
  notification_needed: false
  basis: compute far below every threshold; roles and duties go to Chapter 22
allocation:
  mode: local_or_fast_lane      # 64 GPU hours is far below the Fast Lane limit of 50,000
  note: local or rented GPUs; no Large Scale allocation needed
review:
  owner: AI Act compliance lead      # role, not a person
  re_estimate_when: [parameters change, tokens change, gpu_hours_planned grows by 25%]
  next_review: 2027-03-31
```

#### A.13.6 Epoch model count (`epoch_count.py`)

The filter behind the counts of models at or above 10^25 FLOP in the chapter (source 1361).

```python
"""Count models in Epoch AI's published CSV files at or above a training compute (FLOP).
Files downloaded 2026-12-04 from https://epoch.ai/data/<name>.csv (source 1361). Filter:
column "Training compute (FLOP)" parsed as a number, empty values excluded, no other column
used, flagged rows not treated separately. The "Frontier AI models" file also carries a
status flag ("Estimated over 1e25 FLOP": 23 rows on 2026-12-04) that is a different filter
and gives a different count. The counts are the book's, not a figure Epoch publishes. E5."""
import csv
import sys

FILES = ["large_scale_ai_models", "notable_ai_models", "all_ai_models"]
for name in FILES:
    rows = list(csv.DictReader(open(f"{name}.csv", encoding="utf-8")))
    def flop(row):
        try:
            return float(row["Training compute (FLOP)"])
        except (ValueError, KeyError):
            return None
    n25 = sum(1 for r in rows if flop(r) and flop(r) >= 1e25)
    n26 = sum(1 for r in rows if flop(r) and flop(r) >= 1e26)
    print(f"{name}: {len(rows)} rows, {n25} at or above 1e25, {n26} at or above 1e26")
```

Output (files downloaded 2026-12-04):

```text
large_scale_ai_models: 539 rows, 25 at or above 1e25, 4 at or above 1e26
notable_ai_models: 1103 rows, 26 at or above 1e25, 4 at or above 1e26
all_ai_models: 3734 rows, 28 at or above 1e25, 4 at or above 1e26
```

### Chapter 15: cost model for euro per million tokens (long version)

The artefacts of the worked example in Chapter 15 are kept in version control in `charts/cost_model_15.yaml` and `charts/cost_model_15.py`, which the chapter prints in full. `charts/build_chart_data.py` regenerates the derived datasets of Figures 15.2 to 15.5 from the researchers' datasets. This section adds the printed output of the model and the sweep over the capex step. Derived estimates (E5): no figure here is a price or a cost reported by a source.

#### Assumptions file

```yaml
# Cost per million output tokens: assumptions (Chapter 15). Derived estimate, not a price.
# Each value is cited [source number] or marked ASSUMPTION.
workload: MLPerf Inference Llama 2 70B 99.9%, Server scenario (TTFT 2000 ms, TPOT 200 ms), closed, Available; output tokens only, inputs and outputs up to 1,024 tokens
fx_usd_per_eur: 1.0801            # ECB euro reference rate, 2026-12-04, read from the ECB XML file [799]
utilisation_base: 0.5             # ASSUMPTION: share of MLPerf Server capacity actually served, equal for both chips
utilisation_sweep: [1.0, 0.75, 0.5, 0.3, 0.1]
pue: 1.3                          # ASSUMPTION; Google reports 1.09 for its own fleet [50]
electricity_eur_per_kwh:          # Eurostat nrg_pc_205, band IG, 2026-S1, excl. VAT [803]
  SE: 0.0881
  DE: 0.1267
depreciation_years: 6             # Alphabet Form 10-K 2025 [141]; Amazon 5 to 6 [1147]
capex_eur_per_accelerator: null   # no purchase price in the ledger: supply a quote (whole 8-GPU system / 8); the text's EUR 10,000 is a unit step, not a price
sweep_bases: [aws_stockholm_on_demand, nebius_on_demand]
accelerators:
  h100_sxm:
    label: H100 SXM 80GB, 8x, FP8 weights
    tokens_per_s: 3888.3          # v5.0 best 8x Server, 31,106.3 / 8 [776]
    price_usd_per_hour:           # per accelerator-hour, list prices, USD
      aws_stockholm_on_demand: 7.3616   # p5.48xlarge 58.8928 / 8, eu-north-1 [797]
      nebius_on_demand: 4.50            # [798]
      aws_capacity_block: 5.9696        # p5.48xlarge 47.757 / 8 [234]
      aws_reserved_3y_no_upfront: 3.1802  # p5.48xlarge 25.44169 / 8, 3-year standard [797]
  b200_sxm:
    label: B200 SXM 180GB, 8x, FP4 weights
    tokens_per_s: 12400.5         # v5.1 Lenovo Server run, 99,203.9 / 8 [786]
    wall_w_per_accelerator: 1304.3  # same run, 10,434.7 W / 8, AC at the wall [786]
    price_usd_per_hour:
      aws_stockholm_on_demand: 17.9053  # p6-b200.48xlarge 143.24201 / 8 [797]
      nebius_on_demand: 8.50            # [798]
      aws_capacity_block: 14.2083       # p6-b200.48xlarge 113.666 / 8 [234]
```

#### Model

```python
"""Cost per million output tokens from the assumptions file (Chapter 15). Derived estimate."""
import sys
import yaml

a = yaml.safe_load(open(sys.argv[1] if len(sys.argv) > 1 else "cost_model_15.yaml"))
fx, pue, life, u0 = a["fx_usd_per_eur"], a["pue"], a["depreciation_years"], a["utilisation_base"]
HOURS_PER_YEAR = 8760
H100, B200 = a["accelerators"]["h100_sxm"], a["accelerators"]["b200_sxm"]


def tokens_per_hour(acc, u):
    """Tokens served per accelerator-hour at utilisation u (share of the MLPerf Server rate)."""
    return acc["tokens_per_s"] * 3600 * u


def rented_eur_per_mtok(acc, basis, u):
    """List price per accelerator-hour (USD) / tokens per hour, in EUR per million tokens."""
    return acc["price_usd_per_hour"][basis] / fx / tokens_per_hour(acc, u) * 1e6


def power_eur_per_hour(acc, country, pue_=None):
    """Electricity at the wall of the system under test per accelerator-hour, constant draw."""
    return acc["wall_w_per_accelerator"] / 1000 * (pue_ or pue) * a["electricity_eur_per_kwh"][country]


def breakeven_capex(acc, country):
    """System capex per accelerator at which straight-line capital per hour equals electricity per hour."""
    return power_eur_per_hour(acc, country) * life * HOURS_PER_YEAR


def owned_eur_per_mtok(acc, country, u):
    """Straight-line capex plus electricity; needs a quote in capex_eur_per_accelerator."""
    capex_h = a["capex_eur_per_accelerator"] / (life * HOURS_PER_YEAR)
    return (capex_h + power_eur_per_hour(acc, country)) / tokens_per_hour(acc, u) * 1e6


if __name__ == "__main__":
    for u in a["utilisation_sweep"]:
        row = [f"{u:4.0%}"]
        for name, acc in a["accelerators"].items():
            row += [f"{name}/{b}: {rented_eur_per_mtok(acc, b, u):.3f}" for b in a["sweep_bases"]]
        print("  ".join(row))
    print("B200 cost against H100 cost, equal utilisation (rows: H100 basis, columns: B200 basis)")
    for hb in H100["price_usd_per_hour"]:
        print(f"{hb:28s}", *[f"{bb}: {rented_eur_per_mtok(B200, bb, u0) / rented_eur_per_mtok(H100, hb, u0):.2f}" for bb in B200["price_usd_per_hour"]])
    for c in a["electricity_eur_per_kwh"]:
        print(f"{c}: electricity per accelerator-hour {power_eur_per_hour(B200, c):.4f} EUR; at PUE 1.0 and 1.6: "
              f"{power_eur_per_hour(B200, c, 1.0):.4f}, {power_eur_per_hour(B200, c, 1.6):.4f}; break-even capex {breakeven_capex(B200, c):,.0f} EUR")
    if a["capex_eur_per_accelerator"]:
        print("owned B200 SE:", round(owned_eur_per_mtok(B200, "SE", u0), 4))
```

#### Printed output (rented cost, EUR per million output tokens, by utilisation)

```text
100%  h100_sxm/aws_stockholm_on_demand: 0.487  h100_sxm/nebius_on_demand: 0.298  b200_sxm/aws_stockholm_on_demand: 0.371  b200_sxm/nebius_on_demand: 0.176
 75%  h100_sxm/aws_stockholm_on_demand: 0.649  h100_sxm/nebius_on_demand: 0.397  b200_sxm/aws_stockholm_on_demand: 0.495  b200_sxm/nebius_on_demand: 0.235
 50%  h100_sxm/aws_stockholm_on_demand: 0.974  h100_sxm/nebius_on_demand: 0.595  b200_sxm/aws_stockholm_on_demand: 0.743  b200_sxm/nebius_on_demand: 0.353
 30%  h100_sxm/aws_stockholm_on_demand: 1.623  h100_sxm/nebius_on_demand: 0.992  b200_sxm/aws_stockholm_on_demand: 1.238  b200_sxm/nebius_on_demand: 0.588
 10%  h100_sxm/aws_stockholm_on_demand: 4.869  h100_sxm/nebius_on_demand: 2.976  b200_sxm/aws_stockholm_on_demand: 3.713  b200_sxm/nebius_on_demand: 1.763
B200 cost against H100 cost, equal utilisation (rows: H100 basis, columns: B200 basis)
aws_stockholm_on_demand      aws_stockholm_on_demand: 0.76 nebius_on_demand: 0.36 aws_capacity_block: 0.61
nebius_on_demand             aws_stockholm_on_demand: 1.25 nebius_on_demand: 0.59 aws_capacity_block: 0.99
aws_capacity_block           aws_stockholm_on_demand: 0.94 nebius_on_demand: 0.45 aws_capacity_block: 0.75
aws_reserved_3y_no_upfront   aws_stockholm_on_demand: 1.77 nebius_on_demand: 0.84 aws_capacity_block: 1.40
SE: electricity per accelerator-hour 0.1494 EUR; at PUE 1.0 and 1.6: 0.1149, 0.1839; break-even capex 7,851 EUR
DE: electricity per accelerator-hour 0.2148 EUR; at PUE 1.0 and 1.6: 0.1653, 0.2644; break-even capex 11,292 EUR
```

#### Sweep over the capex step (owner's case, Sweden, B200)

The capex values are parameters of the sweep, not prices; the ledger holds no purchase price. Straight-line over six years (the Alphabet filing), electricity at the wall at a PUE of 1.3 (assumption), constant draw whatever the utilisation. Staff, network, building, financing, maintenance and margin are not modelled (Chapter 21).

```python
"""Capex sweep and component split for the owner's case (Chapter 15, Appendix A material). Run: python3 sweep.py charts/cost_model_15.py charts/cost_model_15.yaml"""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1]); cm = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], sys.argv[2]]; spec.loader.exec_module(cm)
b200 = cm.a["accelerators"]["b200_sxm"]
power_h = b200["wall_w_per_accelerator"] / 1000 * cm.pue * cm.a["electricity_eur_per_kwh"]["SE"]
print(f"electricity per accelerator-hour, SE: {power_h:.4f} EUR")
for capex in (10000, 20000, 40000):
    capex_h = capex / (cm.life * cm.HOURS_PER_YEAR)
    for u in (0.5, 0.3):
        c = (capex_h + power_h) / cm.tokens_per_hour(b200, u) * 1e6
        print(f"capex {capex:>6} EUR  u={u:.1f}  capex/h {capex_h:.3f}  EUR per Mtok {c:.4f}  electricity share {power_h/(capex_h+power_h):.0%}")
```

```text
electricity per accelerator-hour, SE: 0.1494 EUR
capex  10000 EUR  u=0.5  capex/h 0.190  EUR per Mtok 0.0152  electricity share 44%
capex  10000 EUR  u=0.3  capex/h 0.190  EUR per Mtok 0.0254  electricity share 44%
capex  20000 EUR  u=0.5  capex/h 0.381  EUR per Mtok 0.0237  electricity share 28%
capex  20000 EUR  u=0.3  capex/h 0.381  EUR per Mtok 0.0396  electricity share 28%
capex  40000 EUR  u=0.5  capex/h 0.761  EUR per Mtok 0.0408  electricity share 16%
capex  40000 EUR  u=0.3  capex/h 0.761  EUR per Mtok 0.0680  electricity share 16%
```

### Appendix A, Chapter 18: power-supply plan (long versions)

Illustrative. Every input is cited or marked as an assumption. Source numbers refer to the bibliography of Chapter 18 (1801 to 1899); ledger identifiers refer to `research/claims_18_a.md` to `claims_18_d.md`. The short record is in Chapter 18; this is the long version, with the routes, the claim, the reporting duties, the ride-through data and the evidence list.

#### A.18.1 Power-supply record for Hansa Mutual (YAML)

```yaml
record: SRD-HM-1801
title: Power-supply section of a site readiness record (illustrative)
as_of: 2026-12-04
status: illustrative                # every figure below is an assumption or a cited value
owner_role: engineering lead
reviewers: [procurement, third_party_risk_manager, legal_counsel]
subject:
  site: colocation hall, Germany
  connection_holder: colocation provider
  hall_connection_mw: 20            # assumption, at the meter
  hansa_contracted_mw: 2            # assumption
  grid_level: distribution          # assumption; the TSO maturity procedure applies at transmission level
boundary: meter                     # cooling and power conversion inside
assumptions:
  hours_per_year: 8760
  load_factor:
    low: 0.34                       # EirGrid, about 34% of contracted capacity (C18-A27); fleet average of all data centres
    central: 0.44                   # Ember, 44% of nominal rating, Europe 2024 (C18-A27); fleet average of all data centres
    high: 0.70                      # assumption, steady inference estate
    ceiling: 1.0                    # the rating
  intensity_g_per_kwh:              # Ember 2025, lifecycle, generation-based (C18-B44)
    sweden: 35.6
    germany: 334.1
  joules_per_token_at_meter: 5      # assumption, no anchor; one generated token of an unstated model, precision, context and latency
derived:
  hall_energy_gwh: {low: 59.6, central: 77.1, high: 122.6, ceiling: 175.2}
  share_of_german_data_centre_use_central_pct: 0.37
  hansa_energy_gwh_central: 7.7
  hall_tco2e_central: {germany: 25800, sweden: 2700}
  tokens_per_year_central: 5.55e13
  tokens_per_second_central_millions: 1.76
  tokens_per_year_central_at_2_and_10_j: [1.39e14, 2.78e13]
routes:
  - route: grid
    holder: colocation provider
    rule_that_allocates: unknown     # order of arrival, readiness cycle or supply condition
    reservation: {status: unknown, evidence: written confirmation from the provider}
    energisation: {status: unknown, evidence: the provider's dated programme}
    time_to_power: {low_months: null, high_months: null, label: unknown}
  - route: contracted_supply
    form: virtual_ppa                # financial settlement; physical delivery stays with the grid
    profile: as_produced             # volume and profile risk with the offtaker
    term_years: null
    status: announced                # no contract yet
  - route: on_site_generation
    status: not_used
    note: reported lead times of about three years for heavy-duty turbines and up to four for transformers are United States figures
  - route: flexibility
    declared_flexible_share: 0       # counted only when measured
    contractual_obligation: none
claim:
  method: market_based
  matching: annual                   # annual or hourly
  additionality: none_required       # no EU rule for data centres; stated so that it is not assumed
  guarantees_of_origin: to_be_agreed_in_the_contract
  location_based_reported_alongside: true
reporting:
  directive_2023_1791_article_12_and_delegated_regulation_2024_1364: {applies_at_kw: 500, reporter: colocation provider, data_requested_by_hansa: true}
  enefg_11_5: {addressee: data_centre_operator, tenant_status: question_for_chapter_22}
ride_through:
  data_to_obtain: [ups_transfer_logic, disturbances_before_transfer, ramp_rate_mw_per_min, protection_settings]
  reference_ranges:                  # ENTSO-E position paper, recommendations only (C18-D22)
    post_fault_recovery_s: [0.5, 5]
    post_fault_active_power_share: [0.8, 1.0]
    oscillation_limit_hz: [0.01, 50]
evidence:
  - {ledger: C18-B01, source: 1821, grade: E2, note: Swedish queue 8200 MW on 2026-11-01}
  - {ledger: C18-A27, source: 1817, grade: E5, note: use is 30 to 44 percent of rating}
  - {ledger: C18-B44, source: 1839, grade: E5, note: grid intensity by country, 2025}
  - {ledger: C18-B39, source: 1831, grade: E2, note: renewable energy factor, annual volume basis}
review:
  interval_days: 90
  triggers: [rule_change, queue_status_change, contract_change, ride_through_requirement_published]
  next_review: 2027-03-04
sign_off: {accountable: engineering_lead}
```

#### A.18.2 Power-supply record for Nordvik Region (YAML)

```yaml
record: SRD-NR-1801
title: Power-supply section for the Nordvik candidate site (illustrative)
as_of: 2026-12-04
status: illustrative
subject: {site: candidate site, connection_holder: Nordvik Region, electricity_area: not_stated_in_profile}
grid_path:
  counterparty: regional_grid_company        # applies in turn to Svenska kraftnät
  rule_that_allocates: order_of_arrival_with_maturity_requirement   # current process; proposals of 2026-04-29 are not rules
  reservation: {status: unknown}
owner: architecture_board
note: The transmission-grid queue of Svenska kraftnät is not Nordvik's; the grid level of the site decides which queue applies. Load, area, distance to the district-heating network and temperature are set in Chapter 25.
```

#### A.18.3 Worked-example calculation (Python)

Recomputes every derived value of the worked example in Chapter 18. The load factors of 0.34 and 0.44, the intensities and the queue figures are cited values; the hall size, Hansa's share, the load factor of 0.70 and the joules per token are assumptions.

```python
"""Recompute the derived values of the Chapter 18 worked example (illustrative inputs)."""
HOURS = 8760
hall_mw = 20.0                       # assumption, at the meter
hansa_mw = 2.0                       # assumption
load_factor = {"low": 0.34, "central": 0.44, "high": 0.70, "ceiling": 1.0}   # EirGrid, Ember, assumption, rating
intensity = {"sweden": 35.579, "germany": 334.117}             # gCO2e/kWh, Ember 2025
joules_per_token = (2.0, 5.0, 10.0)  # assumptions, no anchor; one generated token of an unstated model
de_use_twh = 21.0                    # German data centres 2025 (Borderstep, federal strategy)

energy_gwh = {k: hall_mw * HOURS * v / 1000 for k, v in load_factor.items()}
print("hall energy GWh:", {k: round(v, 1) for k, v in energy_gwh.items()})
print("Hansa share GWh (central):", round(hansa_mw * HOURS * load_factor["central"] / 1000, 1))
print("share of German data-centre use, central %:", round(energy_gwh["central"] / (de_use_twh * 1000) * 100, 2))
kwh = energy_gwh["central"] * 1e6
print("tCO2e at central, Sweden / Germany:", round(kwh * intensity["sweden"] / 1e6), round(kwh * intensity["germany"] / 1e6),
      "| ratio:", round(intensity["germany"] / intensity["sweden"], 1))
joules = energy_gwh["central"] * 1e9 * 3600
print("energy J at central: %.4g" % joules)
for e in joules_per_token:
    tokens = joules / e
    print("J per token", e, "| tokens per year: %.3g" % tokens,
          "| average tokens per second (millions):", round(tokens / (HOURS * 3600) / 1e6, 2))
print("Svenska kraftnät queue: data centres of use queue %:", round(8200 / 26700 * 100, 1),
      "| SE3 of data-centre queue %:", round(6000 / 8200 * 100, 1), "| rise since Nov 2025 %:", round((8200 - 5500) / 5500 * 100, 1),
      "| of national peak %:", round(8200 / 22500 * 100, 1))
print("German first cycle: offers as % of power applied for:", round(23.4 / 156 * 100, 1), "| storage share Q3 2025 %:", round(211 / 270 * 100, 1))
```

### Appendix A, Chapter 19: heat-reuse assessment (long versions)

Illustrative. Every input is cited or marked as an assumption. Source numbers refer to the bibliography of Chapter 19 (1901 to 1988). The short record is in Chapter 19; this is the long version, with the seasonal table and the metrics under both boundary choices.

#### A.19.1 Heat-reuse assessment record (YAML)

```yaml
record: heat-reuse-assessment
id: example-hra-01              # example identifier, not one of the book's reserved ranges
status: illustrative
as_of: 2026-12-04
owner_role: facility owner
facility:
  it_load_mw: 20.0              # assumption: annual average
  hours_per_year: 8760
  pue_design: 1.2               # assumption; German limit for new data centres, EnEfG 11(2), source 1976
  facility_input_mw: 24.0       # derived: it_load_mw * pue_design
  boundary_note: "heat pump outside the data-centre boundary; sensitivity with it inside"
  liquid_capture_share: 0.80    # assumption; Lenovo middle tier 0.80-0.85 without rear-door exchanger (supply 27-32 C), source 1940
  loop_return_c: 40             # assumption, above the 27-32 C supply of that tier; no verified return temperature
heat_pump:
  supply_c: 70                  # Danish average supply, source 1949
  cop: 4.5                      # assumption; catalogue 4.52 at 70 C from a 30-20 C source, source 1947
  cop_sensitivity: [3.0, 3.7, 4.5]   # 3.0 Stockholm design (1922); 3.7 Finnish annual implied (1945)
  capex_meur_per_mw_heat: 1.14  # 0.95 heat pump plus 0.19 piping, source 1947; excludes connection and exchangers
  life_years: 25                # source 1947
network:
  demand_gwh_per_year: [300, 100]    # assumptions
  acceptance_cap_share: [0.50, 0.30] # assumption: share of period-average demand the network will take
  periods:
    - {name: winter,   days: 151, hours: 3624, demand_share: 0.60}   # November to March
    - {name: shoulder, days: 122, hours: 2928, demand_share: 0.28}   # April, May, September, October
    - {name: summer,   days: 92,  hours: 2208, demand_share: 0.12}   # June to August
  profile_basis: "assumption; no source gives a monthly profile (open issue)"
prices:
  heat_eur_per_mwh: [14.3, 24, 29, 50]   # 24: source 1921 EUR 190,000 per MW at an assumed 8,000 h; 29: same payment at the example's 6,541 equivalent hours; 14.3 and 50: Espoo buy-in range, source 1945
  electricity_eur_per_mwh: [50, 161]   # 2019 and 2022 values of the Finnish model, source 1945
results_300_gwh_cap_50:
  heat_delivered_mw: 20.57
  heat_deliverable_gwh: 180.2
  heat_taken_gwh: 134.6
  share_of_deliverable: 0.747
  heat_pump_electricity_gwh: 29.9
  connection_added_mw: 4.57       # about 19 % of the 24 MW facility input, at winter peak
  source_heat_taken_gwh: 104.7
  facility_electricity_gwh: 210.2   # held by assumption; a cooling-side saving would lower it
  metrics_pump_outside: {pue: 1.20, erf: 0.50, ere: 0.60}
  metrics_pump_inside:  {pue: 1.37, erf: 0.56, ere: 0.60}
  revenue_meur: 3.23
  margin_meur: {at_50: 1.73, at_161: -1.58}
  breakeven_electricity_eur_per_mwh: 108   # at heat price 24; 131 at 29; 64 at 14.3; 225 at 50
  equivalent_hours: 6541
  margin_meur_heat_29: {at_50: 2.41, at_161: -0.91}
  capex_meur: 23.5
  simple_payback_years_at_50: {heat_24: 13.5, heat_29: 9.7}
  overhead_gwh_at_pue_1_2: 35.0     # 4 MW non-IT; pump electricity is 85 % of it
sensitivities:
  summer_share_8_pct_heat_taken_gwh: 128.6
  summer_share_16_pct_heat_taken_gwh: 140.6
  cap_30_pct_heat_taken_gwh: 90.0
  cop_3_7: {electricity_share: 0.27, breakeven_eur_per_mwh: 89}
  margin_meur_at_electricity_50: {heat_14_3: 0.43, heat_24: 1.73, heat_50: 5.23}
results_100_gwh_cap_50:
  heat_taken_gwh: 50.0
  share_of_deliverable: 0.277
  margin_meur_at_50: 0.64
reporting:
  articles: ["Directive (EU) 2023/1791 Article 12", "Delegated Regulation (EU) 2024/1364 Annex II and III"]
  national: ["Lag (2025:570) 3 §, if the facility is in Sweden and at least 500 kW IT"]
  pump_boundary_stated_in_report: true
checks:
  - "ERF and PUE reported with the heat pump boundary stated"
  - "Article 26(7)(d) analysis covers seasonal variation, heat pumps and district heating connection"
  - "Contract term compared with the refresh cycle of the racks (T3)"
  - "Network buying terms obtained in writing (price formula, share accepted, term, connection finance)"
review_trigger:
  - "electricity or heat price moves so that the break-even electricity price is crossed"
  - "rack generation changes loop return temperature by more than 5 K"
  - "network demand profile or acceptance cap changes"
  - "reporting boundary of the heat pump changes"
```

#### A.19.2 Script reproducing the worked example (Python)

```python
# Heat-reuse worked example for Chapter 19. Illustrative; all inputs as in A.19.1.
IT, PUE, CAPTURE, COP, HOURS = 20.0, 1.2, 0.80, 4.5, 8760
PERIODS = {"winter": (151, 0.60), "shoulder": (122, 0.28), "summer": (92, 0.12)}
HEAT_EUR, ELEC_EUR, CAPEX_PER_MW = 24.0, (50.0, 161.0), 1.14

fac_mw = IT * PUE                                  # 24.0 MW
fac_gwh, it_gwh = fac_mw * HOURS / 1e3, IT * HOURS / 1e3
src_mw = IT * CAPTURE                              # 16 MW source heat
q_mw = src_mw * COP / (COP - 1)                    # 20.57 MW delivered at 70 C
deliverable_gwh = q_mw * HOURS / 1e3               # 180.2 GWh


def heat_taken(demand_gwh, cap):
    total = 0.0
    for days, share in PERIODS.values():
        h = days * 24
        avg_mw = demand_gwh * share * 1e3 / h
        total += min(q_mw, cap * avg_mw) * h / 1e3
    return total


def heat_taken_shares(demand_gwh, cap, shares):
    return sum(min(q_mw, cap * demand_gwh * sh * 1e3 / (d * 24)) * d * 24 / 1e3
               for (d, _), sh in zip(PERIODS.values(), shares))


for demand, cap in ((300, 0.5), (100, 0.5), (300, 0.3)):
    t = heat_taken(demand, cap)
    w = t / COP
    print(f"demand {demand} GWh cap {cap}: taken {t:.1f} GWh "
          f"({t / deliverable_gwh:.1%}), pump electricity {w:.1f} GWh")
t = heat_taken(300, 0.5)
w, s = t / COP, t - t / COP
print("outside: PUE %.2f ERF %.2f ERE %.2f" % (fac_gwh / it_gwh, s / fac_gwh, (fac_gwh - s) / it_gwh))
e = fac_gwh + w
print("inside:  PUE %.2f ERF %.2f ERE %.2f" % (e / it_gwh, t / e, (e - t) / it_gwh))
for p in ELEC_EUR:
    print(f"electricity {p:.0f}: margin {(t * HEAT_EUR - w * p) / 1e3:.2f} MEUR")
print("break-even electricity", HEAT_EUR * COP, "EUR/MWh; capex", round(CAPEX_PER_MW * q_mw, 1), "MEUR")
print("pump electricity MW", round(q_mw / COP, 2), "share of facility input", round(q_mw / COP / fac_mw, 3))
for shares in ((0.64, 0.28, 0.08), (0.56, 0.28, 0.16)):
    print("shares", shares, "taken", round(heat_taken_shares(300, 0.5, shares), 1), "GWh")
hours = t / q_mw * 1e3
print("equivalent hours", round(hours), "price at 190,000 per MW:", round(190000 / hours, 1), "overhead GWh", round((fac_mw - IT) * HOURS / 1e3, 1), "pump share of overhead", round(w / ((fac_mw - IT) * HOURS / 1e3), 2))
for price in (14.3, 24.0, 29.0, 50.0):
    print(f"heat price {price}: break-even {price * COP:.1f}, margin at 50 {(t * price - w * 50) / 1e3:.2f}, at 161 {(t * price - w * 161) / 1e3:.2f} MEUR, payback at 50 {CAPEX_PER_MW * q_mw / ((t * price - w * 50) / 1e3):.1f} y")
```

## Appendix A: cost-per-token model (Chapter 21)

*Working draft of the appendix for Chapter 21. Illustrative: every number depends on stated assumptions (A) and on ledger inputs at the as-of date 2026-12-04. The model is the book's own worked example, not a quotation or a forecast. FX of 1.15 USD per EUR is illustrative and is not an ECB reference rate.*

### A.1 Purpose and definitions

The model gives euro per million output tokens for a stated model, precision, context and latency limit, as a function of capital, facility, electricity, operations, utilisation and sourcing form (own-and-colocate, committed rent, pay-per-use rent). The throughput anchor is the MLPerf Inference Server-scenario result of one system at the benchmark's TTFT/TPOT limits (a saturated, latency-bounded figure). Utilisation u is defined as billable output tokens divided by the product of the anchor tokens per second and the paid seconds. It is not MFU and not driver-level GPU utilisation.

**Model.** For a system class h (8-GPU server or NVL72 rack):

- capital per hour = capex_h / FX x CRF(life, WACC) / 8,760, with CRF(n, r) = r / (1 - (1 + r)^-n)
- facility per hour = provisioned kW x [(facility capex x CRF(14, WACC) + non-energy opex) / FX] / 8,760
- energy per hour = kW at load x PUE x price per kWh (load power in every hour, conservative: idle draw is lower)
- own cost per hour F = (capital + facility + energy) x (1 + ops uplift), paid whether or not the system is used
- tokens per hour at the anchor, M = Server tokens/s x 3,600
- **u** = billable output tokens / (anchor tokens per second x paid seconds). It is one measured ratio, on paid hours, and it is the same quantity for the owner and for a renter who pays for every hour. It folds together idle hours, partial load, latency headroom and workload mismatch. It is not MFU (a training measure of FLOP/s against peak, 21H-01, 21H-03) and not driver-level "GPU utilisation" (21H-07). The anchor is the saturation throughput at the benchmark's latency limits (21K-11, 21K-12); a service that keeps headroom runs below it even in busy hours.
- decomposition (for the break-even only): u = a x b, where a is occupancy (share of paid hours with load) and b is headroom (load in those hours as a share of the anchor, A: 0.7 to 0.8).
- own cost per million tokens = F / (u x M / 10^6)
- committed rent per million tokens = (GPUs x rent per GPU-hour / FX) / (u x M / 10^6): the customer pays for every hour, used or not, and divides by the same u as the owner. The ratio committed rent / own cost is therefore the ratio of two hourly prices and does not depend on u or on the anchor.
- pay-per-use rent per million tokens = (GPUs x rent per GPU-hour / FX) / (b x M / 10^6): the customer pays only for hours with load and releases the instance otherwise (an upper bound of flexibility: instances must be released at no cost and found again when needed). Owning is cheaper when occupancy a > a* = F / (GPUs x rent per hour). The break-even occupancy a* does not depend on b. In saturation terms u* = b x a*, so a* (equal to u* only at b = 1) is the upper bound of u*, and u* at b = 0.7 to 0.8 is 17% to 20% for the H200 and B200 against the Nebius list.
- u* and a* are ratios of a modelled hourly cost to a list price per hour. They do not depend on the throughput anchor, the model served or the precision, which is why they are the same for all anchors of one hardware class.

### A.2 Inputs

| Input | Value in the base case | Ledger ID or label | Note |
|---|---|---|---|
| MLPerf Server tokens/s, Llama 2 70B, 8x H200 fp8 (v5.1, Nebius) | 34,029.4 | 21K-03 (src 2181) | E1, per system, TTFT/TPOT 2000/200 ms (21K-12) = at most 5 tokens/s per user |
| same, 8x B200 fp4 (v5.1, NVIDIA row) | 99,123.0 | 21K-04 | E1; MIXED SUBMITTERS: throughput is NVIDIA's row, power is a Lenovo run at 99,203.9 tokens/s (21K-14); v6.1 CoreWeave 102,398 (21K-05) |
| Llama 3.1 405B Server, 8x H200 fp8 / 8x B200 fp4 | 295.36 / 1,240.42 | 21K-08 | 6000/175 ms; B200 is fp4, H200 fp8 |
| DeepSeek-R1 Server, 8x B200 fp4, v5.1 (NVIDIA) / v6.1 (CoreWeave) | 18,592.2 / 56,121.3 | 21K-09 | 2000/80 ms = 12.5 tokens/s per user; counts reasoning tokens as output; same hardware class, different submitters and stacks, so the 3.02x is not isolated to software |
| gpt-oss-120b Server, 8x B200 fp4 (v6.1) | 90,204.7 | 21K-10 | MoE; 3000/80 ms |
| DeepSeek-R1 Server, GB200 NVL72 (72 GPUs, v6.1) | 395,940 | 21K-09 | rack-scale anchor |
| Server power at load, 8x B200 | 10.437 kW (wall) | 21K-14 | derived mean of the Lenovo PTD log (E1 derived); 21K-15 gives 9.56 kW on the 405B run |
| Server power, 8x H200 | 7.0 kW | ASSUMPTION: 8 x 700 W TDP (21K-16) x 1.25 | no H100 or H200 power log in the ledger (21K Not verified) |
| Provisioned kW per loaded kW | 14.3 / 10.437 = 1.370 | 21K-17 / 21K-14 | DGX B200 maximum over measured mean; applied to H200 as ASSUMPTION |
| GB200 NVL72 rack power | 120 kW (load and provisioned) | 21K-18 | "approximately", nominal; OEM figures higher |
| Server capital, H100/H200-class 8-GPU server | USD 250,000 | 21H-18 (E5, H100, hyperscaler volume) | ASSUMPTION that H200 costs the same; no H200 price in any ledger |
| Server capital, B200 8-GPU server | USD 400,000 | ASSUMPTION: 1.6 x USD 250,000 | ratio from the all-in GB200 NVL72 to H100 per GPU, 1.6 to 1.7 stated, 1.73 by arithmetic (21H-18); no HGX B200 price in any ledger |
| Rack capital, GB200 NVL72 | USD 3.9 million all-in | 21H-18 (E5) | USD 54,167 per GPU |
| Facility capex | USD 11,433 per kW of IT | 21H-10 (E5) | cross-check Stockholm USD 12.3 per W (21H-28, E5) |
| Facility non-energy opex | USD 309 per kW-year | 21H-11 (E5): 143 + 120 + 40 + 6 | US taxes included; Europe not available |
| Facility life | 14 years | 21H-12 | |
| Colocation alternative | EUR 145 per kW per month | 21H-29 (E5), ASSUMPTION that it is monthly | CBRE does not state the period; ceiling for new 20 MW+ capacity; may exclude power |
| Server life | 5 years base; 3, 4, 6 in the sensitivity | ASSUMPTION; accounting lives 5 to 6 years (21F-01, 21F-11, 21F-17, 21F-25, 21F-45), Nebius 4 then 5 (21F-35, 21F-36); frontier-use median 2.7 to 3.9 years (21F-44) | accounting life is a policy, not an economic life (21F Notes) |
| Cost of capital | 8% base; 12% and 15% variants (4% to 15% in the tornado) | ASSUMPTION; ledger borrowing: CoreWeave recourse DDTL effective rates 9% to 15%, non-recourse 7% (21I-02) | Epoch's CRFs imply 6.4% (5 y) and 9.2% (14 y), see Ledger issues; 8% is a hyperscaler-type rate, a leveraged neocloud pays more |
| PUE | 1.3 (1.14 and 1.54 in the sensitivity) | ASSUMPTION within 21H-13 (1.14) and 21H-24 (1.54; 1.44 at 20 MW+; 1.3 or better for 15%) | |
| Electricity, Sweden, band IF, 2025-S2 | EUR 0.0728 excl. taxes; 0.0917 incl. | 21H-26 (E2) | band IF is 70 to 150 GWh a year, 8 to 17 MW continuous (21H-26) |
| Electricity, Germany, band IF, 2025-S2 | EUR 0.1283 excl.; 0.1869 incl. | 21H-26 (E2) | |
| Headroom b (break-even only) | 0.75 in the short model; 1.0, 0.8, 0.7 in table 12 | ASSUMPTION | serving at 70% to 80% of benchmark saturation to meet latency in busy hours |
| Operations uplift | 10% of capital + facility + energy | ASSUMPTION | staff, support, software; Epoch labour is only about USD 40 per kW-year (21H-11) |
| FX | 1.15 USD per EUR | ILLUSTRATIVE, not an ECB reference rate | the ledgers hold no ECB rate; EUR rows (OVHcloud, Scaleway, Eurostat) are not converted |
| Rent, H200, on-demand / market | USD 5.40 / 3.76 per GPU-hour | 21G-22 (Nebius list, E3) / 21G-25 (Silicon Data index, E5) | other offers in table 4 |
| Rent, B200, on-demand / market | USD 8.50 / 7.64 | 21G-22 / 21G-25 | |
| Rent, GB200 NVL72 | USD 13.77 on-demand (CoreWeave) / 11.90 3-year (Azure, 47.59 / 4) | 21G-18 / 21G-14 | |
| Hosted gpt-oss-120b output price | USD 0.60 (Together, Fireworks), 0.17 (DeepInfra) per million | 21K-25 (E3) | price, not cost |


### A.3 The short artefact (printed in the chapter)

```python
# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [21x-nn] = ledger row; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
FX, WACC, LIFE, PUE, OPS, B = 1.15, 0.08, 5, 1.3, 0.10, 0.75  # all A: USD/EUR, cost of capital, life (y), PUE, ops uplift, headroom
KWH = 0.0728                  # EUR/kWh, Sweden band IF excl. taxes, H2 2025 [21H-26]; Germany incl. taxes 0.1869
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)          # capital recovery factor
FAC = 11433 * crf(14) + 309   # USD per kW-year: facility capex [21H-10], 14 y [21H-12], opex ex energy [21H-11]
PROV = 14.3 / 10.437          # provisioned kW per loaded kW: DGX B200 max [21K-17] / measured wall [21K-14]
HW = {"H200": (250e3, 7.0), "B200": (400e3, 10.437)}   # USD per 8-GPU server, kW at load
# H200: A = H100 server [21H-18]; kW = 8 x 700 W [21K-16] x 1.25 (A). B200: A = 1.6 x H100 [21H-18]; kW [21K-14]
RENT = {"H200": (5.40, 3.76), "B200": (8.50, 7.64)}    # USD per GPU-h: on-demand [21G-22], market index [21G-25]
ANCHORS = [("Llama2-70B  H200 fp8 Nebius", "H200", 34029.4),  # MLPerf Server tokens/s per 8-GPU system [21K-03]
           ("Llama2-70B  B200 fp4 NVIDIA", "B200", 99123.0),  # [21K-04]; power is a Lenovo run [21K-14]
           ("Llama3.1-405B B200 NVIDIA", "B200", 1240.42),    # [21K-08]
           ("gpt-oss-120b B200 CoreWeave", "B200", 90204.7)]  # [21K-10]

def own_hour(hw):             # EUR per server-hour, paid whether used or not
    capex, kw = HW[hw]
    cap = capex / FX * crf(LIFE) / 8760
    fac = kw * PROV * FAC / FX / 8760
    return (cap + fac + kw * PUE * KWH) * (1 + OPS)

print("EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds), same basis for own and rent.")
print("a* = own/h over on-demand rent/h (share of hours with load); u* = B x a* in saturation terms (B = headroom, A)")
print(f"{'anchor':28}{'own/h':>6}{'a*':>5}{'u*':>5} | own u=30/60/90 | committed rent | pay-per-use rent")
for name, hw, tps in ANCHORS:
    mt, h = tps * 3.6e-3, own_hour(hw)            # million tokens per hour at u = 1
    od = 8 * RENT[hw][0] / FX / mt                # pay per use: only hours with load, at full saturation
    res = [8 * RENT[hw][1] / FX / (u * mt) for u in (.3, .6, .9)]   # committed: paid every hour, same u as own
    own = [h / (u * mt) for u in (.3, .6, .9)]
    a = h / (8 * RENT[hw][0] / FX)
    print(f"{name:28}{h:6.2f}{a:5.0%}{B * a:5.0%} | " + "/".join(f"{x:.3g}" for x in own)
          + " | " + "/".join(f"{x:.3g}" for x in res) + f" | {od:.3g}")
print("Committed rent / own cost = %.1f (B200), %.1f (H200) at any u; a* does not depend on the anchor." % tuple(
    8 * RENT[k][1] / FX / own_hour(k) for k in ("B200", "H200")))
```

Output:

```
EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds), same basis for own and rent.
a* = own/h over on-demand rent/h (share of hours with load); u* = B x a* in saturation terms (B = headroom, A)
anchor                       own/h   a*   u* | own u=30/60/90 | committed rent | pay-per-use rent
Llama2-70B  H200 fp8 Nebius   9.34  25%  19% | 0.254/0.127/0.0847 | 0.712/0.356/0.237 | 0.307
Llama2-70B  B200 fp4 NVIDIA  14.67  25%  19% | 0.137/0.0685/0.0457 | 0.496/0.248/0.165 | 0.166
Llama3.1-405B B200 NVIDIA    14.67  25%  19% | 11/5.48/3.65 | 39.7/19.8/13.2 | 13.2
gpt-oss-120b B200 CoreWeave  14.67  25%  19% | 0.151/0.0753/0.0502 | 0.546/0.273/0.182 | 0.182
Committed rent / own cost = 3.6 (B200), 2.8 (H200) at any u; a* does not depend on the anchor.
```

### A.4 The full model

```python
#!/usr/bin/env python3
"""Chapter 21, full cost-per-token model (Book 17, AI Hardware). Run: python3 -I full_model.py

Money is computed in EUR. Every input is a ledger value (ledger ID in a comment) or a labelled
ASSUMPTION ("A"). All figures are ILLUSTRATIVE: the model shows structure and sensitivity,
it is not a price quotation. USD figures in the ledgers are converted at FX, an illustrative
rate (USD per EUR) that is NOT an ECB reference rate (none is in the ledgers).

Definition of utilisation u (used throughout, not MFU):
    u = billable output tokens in a period / (anchor tokens per second x paid seconds in the period)
The anchor is the MLPerf Inference Server-scenario throughput of one system at the stated model,
precision and TTFT/TPOT limits (a saturated, latency-bounded benchmark figure, 21K-11, 21K-12).
u therefore folds together idle hours, partial load, headroom kept for latency and any mismatch
between the customer's workload and the benchmark. It is measured on hours that are paid for.
"""
import copy
import math

# ---------------------------------------------------------------- inputs
BASE = dict(
    fx=1.15,          # A: USD per EUR, illustrative, not an ECB rate
    wacc=0.08,        # A: cost of capital; Epoch's CRFs 0.24 (5 y) and 0.13 (14 y) imply 6.3% and 9.4% [21H-12]
    life=5,           # A: years over which server capex is recovered (accounting lives 5 to 6 y [21F]; economic life: see appendix)
    fac_life=14,      # facility life, Epoch [21H-12]
    pue=1.3,          # A: scenario between Epoch 1.14 [21H-13] and Uptime 1.54, 1.44 for 20 MW+ [21H-24]
    kwh=0.0728,       # EUR/kWh, Sweden band IF, excl. taxes and levies, 2025-S2 [21H-26]
    ops=0.10,         # A: uplift for staff, support and software on own hardware (not in the ledgers)
    fac_capex=11433,  # USD per kW of IT, Epoch 1 GW model [21H-10] (cross-check: Turner & Townsend Stockholm 12.3 USD/W [21H-28])
    fac_opex=309,     # USD per kW-year, Epoch opex without energy: taxes 143 + maintenance 120 + labour 40 + water 6 [21H-11]
    fac_override_eur=None,  # EUR per kW-year; if set replaces the two lines above (colocation case)
    capex_mult=1.0, kw_mult=1.0, tps_mult=1.0, fac_mult=1.0,
)
COLO_EUR_KW_YEAR = 145 * 12   # A: CBRE EUR 145/kW as a MONTHLY rent [21H-29]; period not stated by CBRE, a ceiling, power may be excluded

# hardware classes: usd capex per system, kW at load (wall), provisioning factor, GPUs, rent USD per GPU-hour (on-demand, committed/market)
HW = {
    # H200: A = H100 server all-in 250k [21H-18] (H200 price not in the ledgers); kW = 8 x 700 W TDP [21K-16] x 1.25 (A, no H200 power log, 21K Not verified)
    # rent: Nebius on-demand 5.40 [21G-22]; Silicon Data H200 index 3.76 [21G-25]
    "H200": dict(gpus=8, capex=250e3, kw=7.0, prov=14.3 / 10.437, rent=(5.40, 3.76)),
    # B200: A = 1.6 x H100 server (all-in per-GPU ratio GB200 NVL72 to H100 is 1.6 to 1.7 [21H-18]; no HGX B200 price in the ledgers)
    # kW = 10,437 W mean wall power, Lenovo 8x B200 Llama 2 70B Server [21K-14]; provisioning = DGX B200 max 14.3 kW [21K-17] / 10.437
    # rent: Nebius on-demand 8.50 [21G-22]; Silicon Data B200 index 7.64 [21G-25]
    "B200": dict(gpus=8, capex=400e3, kw=10.437, prov=14.3 / 10.437, rent=(8.50, 7.64)),
    # GB200 NVL72: rack all-in 3.9 M USD [21H-18]; rack power ~120 kW [21K-18] (nominal, taken as load and provisioning)
    # rent: CoreWeave on-demand 13.77 per GPU [21G-18]; Azure ND GB200 v6 3-year reservation 47.59 per hour / 4 GPUs = 11.90 [21G-14]
    "GB200": dict(gpus=72, capex=3.9e6, kw=120.0, prov=1.0, rent=(13.77, 11.90)),
}
# anchors: (label, hw, MLPerf Server tokens/s per system, ledger, precision, TTFT/TPOT limit, submitter, TPOT limit in ms)
ANCH = [
    ("Llama 2 70B  H200 (v5.1)", "H200", 34029.4, "21K-03", "fp8", "2000/200 ms", "Nebius", 200),
    ("Llama 2 70B  B200 (v5.1)", "B200", 99123.0, "21K-04", "fp4", "2000/200 ms", "NVIDIA (power: Lenovo run, 21K-14)", 200),
    ("Llama 2 70B  B200 (v6.1)", "B200", 102398.0, "21K-05", "fp4", "2000/200 ms", "CoreWeave", 200),
    ("Llama 3.1 405B H200 (v5.1)", "H200", 295.36, "21K-08", "fp8", "6000/175 ms", "Nebius", 175),
    ("Llama 3.1 405B B200 (v5.1)", "B200", 1240.42, "21K-08", "fp4", "6000/175 ms", "NVIDIA", 175),
    ("DeepSeek-R1  B200 (v5.1)", "B200", 18592.2, "21K-09", "fp4", "2000/80 ms", "NVIDIA", 80),
    ("DeepSeek-R1  B200 (v6.1)", "B200", 56121.3, "21K-09", "fp4", "2000/80 ms", "CoreWeave (different submitter from v5.1)", 80),
    ("gpt-oss-120b B200 (v6.1)", "B200", 90204.7, "21K-10", "fp4", "3000/80 ms", "CoreWeave", 80),
    ("DeepSeek-R1  GB200 NVL72 (v6.1)", "GB200", 395940.0, "21K-09", "fp4", "2000/80 ms", "NVIDIA", 80),
]
HOSTED_USD_PER_M_OUT = {"Together AI": 0.60, "Fireworks AI": 0.60, "DeepInfra": 0.17}  # gpt-oss-120b output [21K-25]
EPOCH_CRF = {"5y server 0.24": (5, 0.24), "14y facility 0.13": (14, 0.13)}              # [21H-12]


def crf(n, r):
    return r / (1 - (1 + r) ** -n)


def implied_rate(n, c):
    lo, hi = 1e-4, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if crf(n, mid) < c else (lo, mid)
    return mid


def fac_eur_kw_year(p):
    if p["fac_override_eur"] is not None:
        return p["fac_override_eur"] * p["fac_mult"]
    return (p["fac_capex"] * crf(p["fac_life"], p["wacc"]) + p["fac_opex"]) / p["fx"] * p["fac_mult"]


def server_hour(hw, p):
    """EUR per system-hour, paid whether the system is used or not, split by component."""
    h = HW[hw]
    kw = h["kw"] * p["kw_mult"]
    cap = h["capex"] * p["capex_mult"] / p["fx"] * crf(p["life"], p["wacc"]) / 8760
    fac = kw * h["prov"] * fac_eur_kw_year(p) / 8760
    ene = kw * p["pue"] * p["kwh"]               # at load power in every hour (conservative: idle power is lower)
    ops = (cap + fac + ene) * p["ops"]
    return dict(capital=cap, facility=fac, energy=ene, ops=ops, total=cap + fac + ene + ops)


def mtok_hour(tps, p):
    return tps * p["tps_mult"] * 3600 / 1e6      # million output tokens per hour at u = 1


def own(a, u, p):
    return server_hour(a[1], p)["total"] / (u * mtok_hour(a[2], p))


def rent_hour(hw, which, p, price_usd=None, eur=False):
    h = HW[hw]
    price = h["rent"][which] if price_usd is None else price_usd
    return h["gpus"] * price / (1.0 if eur else p["fx"])


def rent_committed(a, u, p):                      # pays all hours, used or not
    return rent_hour(a[1], 1, p) / (u * mtok_hour(a[2], p))


def rent_ondemand(a, p):                          # pays only hours used (instances released when idle), u-independent
    return rent_hour(a[1], 0, p) / mtok_hour(a[2], p)


def breakeven_u(hw, p, which=0):                  # own cheaper than pay-per-use rent when u > u*
    return server_hour(hw, p)["total"] / rent_hour(hw, which, p)


def fmt(x):
    return f"{x:.3g}" if x < 10 else f"{x:,.1f}" if x < 1000 else f"{x:,.0f}"


def table(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "|".join("---" for _ in head) + "|")
    for r in rows:
        print("| " + " | ".join(str(c) for c in r) + " |")
    print()


def main():
    p = BASE
    fx = p["fx"]
    print("## 1. Base inputs and derived hourly costs (EUR per system-hour)\n")
    print("Facility cost: %.0f EUR per kW-year (Epoch-derived, WACC %.0f%%, 14 y); colocation case: %d EUR per kW-year (CBRE as monthly, A)\n"
          % (fac_eur_kw_year(p), p["wacc"] * 100, COLO_EUR_KW_YEAR))
    rows = []
    for hw in HW:
        s = server_hour(hw, p)
        g = HW[hw]["gpus"]
        rows.append([hw, g, f"{HW[hw]['capex']:,.0f}", HW[hw]["kw"], fmt(s["capital"]), fmt(s["facility"]), fmt(s["energy"]),
                     fmt(s["ops"]), fmt(s["total"]), fmt(s["total"] / g), f"{s['capital'] / s['total']:.0%}", f"{s['facility'] / s['total']:.0%}",
                     f"{s['energy'] / s['total']:.1%}"])
    table(["System", "GPUs", "Capex USD (A/21H-18)", "kW load", "Capital", "Facility", "Energy", "Ops uplift", "Total EUR/h", "EUR per GPU-h",
           "Capital share", "Facility share", "Energy share"], rows)
    print("Check of the capital recovery factors against Epoch (21H-12):\n")
    table(["Case", "CRF at WACC 8%", "Epoch CRF", "WACC implied by Epoch CRF"],
          [[k, f"{crf(n, p['wacc']):.4f}", c, f"{implied_rate(n, c):.3f}"] for k, (n, c) in EPOCH_CRF.items()])

    print("## 2. Own and rent per anchor at u = 30, 60, 90% (EUR per million output tokens)\n")
    rows = []
    for a in ANCH:
        mt = mtok_hour(a[2], p)
        rows.append([a[0], a[4], a[5], f"{1000 / a[7]:.1f}", a[6], a[3], f"{a[2]:,.1f}", fmt(mt)] + [fmt(own(a, u, p)) for u in (.3, .6, .9)]
                    + [fmt(rent_committed(a, u, p)) for u in (.3, .6, .9)] + [fmt(rent_ondemand(a, p))])
    table(["Anchor", "Prec.", "TTFT/TPOT", "Min tokens/s per user at the limit", "Submitter", "Ledger", "Tokens/s", "M tok/h", "Own 30%", "Own 60%", "Own 90%", "Committed 30%",
           "Committed 60%", "Committed 90%", "On-demand (any u)"], rows)

    print("## 3. Break-even utilisation u* (own equals pay-per-use rent; own is cheaper above u*)\n")
    rows = []
    for hw in HW:
        s = server_hour(hw, p)["total"]
        rows.append([hw, fmt(s / HW[hw]["gpus"]), fmt(rent_hour(hw, 0, p) / HW[hw]["gpus"]), f"{s / rent_hour(hw, 0, p):.1%}",
                     fmt(rent_hour(hw, 1, p) / HW[hw]["gpus"]), f"{s / rent_hour(hw, 1, p):.2f}"])
    table(["System", "Own EUR per GPU-h", "On-demand EUR per GPU-h", "u* vs on-demand", "Committed EUR per GPU-h", "Own / committed (cost ratio, any u)"], rows)
    print("Against committed rent the ratio does not depend on u: both pay for every hour, so the ratio is own per GPU-hour / rent per GPU-hour.\n")

    print("Capex multiple of the base server price at which own cost equals rent (base capex is an estimate, 21H-18, hyperscaler volume pricing):\n")
    rows = []
    for hw in HW:
        s0 = server_hour(hw, p)
        cp = s0["capital"] * (1 + p["ops"])
        oth = s0["total"] - cp
        rows.append([hw] + [f"{(u * rent_hour(hw, 0, p) - oth) / cp:.2f}" for u in (.3, .6, .9)] + [f"{(rent_hour(hw, 1, p) - oth) / cp:.2f}"])
    table(["System", "Own = on-demand at u 30%", "at u 60%", "at u 90%", "Own = committed rent (any u)"], rows)

    print("## 4. Break-even against ledger rental prices (own cost per GPU-hour / rent per GPU-hour)\n")
    # (label, hw, price per GPU-h, currency, type, ledger)
    RENTS = [
        ("Nebius on-demand H200", "H200", 5.40, "USD", "pay per use", "21G-22"),
        ("Silicon Data H200 index", "H200", 3.76, "USD", "market (contract-adjusted)", "21G-25"),
        ("OVHcloud h200-1920 (EUR 42.00 / 8)", "H200", 5.25, "EUR", "pay per use", "21G-23"),
        ("AWS p5en us-east-1 on-demand", "H200", 7.912, "USD", "pay per use", "21G-03"),
        ("AWS p5en EU (Stockholm) on-demand", "H200", 8.4658, "USD", "pay per use", "21G-05"),
        ("AWS Capacity Block p5e (8 x H200)", "H200", 6.866, "USD", "fixed period, paid in full", "21G-08"),
        ("Azure ND H200 v5 Sweden Central on-demand", "H200", 13.784, "USD", "pay per use", "21G-13"),
        ("Azure ND H200 v5 Sweden Central 1-year reserved", "H200", 60.50 / 8, "USD", "committed", "21G-13"),
        ("Azure ND H200 v5 Sweden Central 3-year reserved", "H200", 54.90 / 8, "USD", "committed", "21G-13"),
        ("Google a3-ultragpu-8g 3-year CUD (region presumed)", "H200", 37.208420822 / 8, "USD", "committed", "21G-16"),
        ("Nebius on-demand B200", "B200", 8.50, "USD", "pay per use", "21G-22"),
        ("Silicon Data B200 index", "B200", 7.64, "USD", "market (contract-adjusted)", "21G-25"),
        ("Lambda HGX B200 8-GPU on-demand", "B200", 7.69, "USD", "pay per use", "21G-20"),
        ("CoreWeave HGX B200 on-demand", "B200", 14.38, "USD", "pay per use", "21G-18"),
        ("AWS p6-b200 us-east-1 on-demand", "B200", 14.2416, "USD", "pay per use", "21G-04"),
        ("AWS p6-b200 EU (Stockholm) on-demand", "B200", 17.9053, "USD", "pay per use", "21G-05"),
        ("AWS Capacity Block p6-b200 (Stockholm)", "B200", 14.208, "USD", "fixed period, paid in full", "21G-08"),
        ("Google a4-highgpu-8g 3-year CUD (region presumed)", "B200", 7.09, "USD", "committed", "21G-16"),
        ("CoreWeave GB200 NVL72 on-demand (per GPU)", "GB200", 13.77, "USD", "pay per use", "21G-18"),
        ("Azure ND GB200 v6 3-year reserved (per GPU)", "GB200", 11.90, "USD", "committed", "21G-14"),
    ]
    rows = []
    for lab, hw, pr, cur, typ, led in RENTS:
        r_eur = pr if cur == "EUR" else pr / fx
        own_g = server_hour(hw, p)["total"] / HW[hw]["gpus"]
        rows.append([lab, hw, f"{pr:.2f} {cur}", f"{r_eur:.2f}", typ, led, fmt(own_g), f"{own_g / r_eur:.2f}"])
    table(["Rental offer", "Own class", "Price per GPU-h", "EUR per GPU-h", "Form", "Ledger", "Own EUR per GPU-h", "Own / rent = u* (pay per use) or cost ratio (committed)"], rows)

    print("## 5. Sensitivity to utilisation, 10% to 90% (EUR per million output tokens, own / committed rent)\n")
    us = [.1, .2, .3, .4, .5, .6, .7, .8, .9]
    rows = []
    for a in ANCH:
        rows.append([a[0] + " own"] + [fmt(own(a, u, p)) for u in us])
        rows.append([a[0] + " committed"] + [fmt(rent_committed(a, u, p)) for u in us])
    table(["Anchor"] + [f"{int(u * 100)}%" for u in us], rows)

    print("## 6. Sensitivity to life (3 to 6 years) and cost of capital, own, u = 60% (EUR per million output tokens)\n")
    sel = [ANCH[0], ANCH[1], ANCH[4], ANCH[7]]
    rows = []
    for L in (3, 4, 5, 6):
        for w in (0.04, 0.08, 0.12):
            q = dict(p, life=L, wacc=w)
            rows.append([L, f"{w:.0%}"] + [fmt(own(a, .6, q)) for a in sel] + [f"{server_hour('B200', q)['capital'] / server_hour('B200', q)['total']:.0%}"])
    table(["Life (y)", "WACC"] + [a[0] for a in sel] + ["B200 capital share of total"], rows)
    print("Life against utilisation, Llama 2 70B B200 (v5.1), own, EUR per million output tokens:\n")
    rows = []
    for L in (3, 4, 5, 6):
        rows.append([L] + [fmt(own(ANCH[1], u, dict(p, life=L))) for u in (.1, .3, .6, .9)])
    table(["Life (y)", "u 10%", "u 30%", "u 60%", "u 90%"], rows)

    print("## 7. Electricity: Sweden against Germany, band IF, 2025-S2 (21H-26); u = 60%; own, EUR per million output tokens\n")
    PR = {"SE excl. taxes 0.0728": 0.0728, "SE incl. taxes 0.0917": 0.0917, "DE excl. taxes 0.1283": 0.1283, "DE incl. taxes 0.1869": 0.1869}
    rows = []
    for k, v in PR.items():
        for pue in (1.14, 1.3, 1.54):
            q = dict(p, kwh=v, pue=pue)
            s = server_hour("B200", q)
            rows.append([k, pue, fmt(s["energy"]), f"{s['energy'] / s['total']:.1%}", fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[4], .6, q)),
                         fmt(own(ANCH[0], .6, q))])
    table(["Price EUR/kWh", "PUE", "B200 energy EUR/h", "Energy share of own cost", "Llama 2 70B B200", "405B B200", "Llama 2 70B H200"], rows)
    print("Energy per million output tokens at the wall (kWh, before PUE), u = 100%, measured power over tokens per hour (21K-14, 21K-15 arithmetic):\n")
    rows = []
    for lab, kw, tps in (("Llama 2 70B B200 (21K-14)", 10.437, 99203.92), ("Llama 3.1 405B B200 (21K-15)", 9.560, 1249.04)):
        jt = kw * 1000 / tps
        kwh = jt * 1e6 / 3.6e6
        rows.append([lab, f"{jt:.3f}", f"{kwh:.4g} kWh ({kwh * 1000:.4g} Wh)"])
    table(["Run", "J per output token", "Per million output tokens (server, at wall)"], rows)

    print("## 8. Facility cost basis (own, u = 60%, EUR per million output tokens)\n")
    rows = []
    for lab, q in (("Epoch-derived (base)", p), ("Epoch-derived x 0.5", dict(p, fac_mult=0.5)),
                   ("Colocation: CBRE 145 EUR per kW as monthly (A)", dict(p, fac_override_eur=COLO_EUR_KW_YEAR))):
        rows.append([lab, fmt(fac_eur_kw_year(q)), fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[0], .6, q)),
                     f"{server_hour('B200', q)['facility'] / server_hour('B200', q)['total']:.1%}"])
    table(["Facility basis", "EUR per kW-year", "Llama 2 70B B200", "Llama 2 70B H200", "B200 facility share"], rows)

    print("## 9. Tornado: swing in EUR per million output tokens (own, u = 60% unless the row varies u)\n")
    VAR = [  # name, (low label, low dict), (high label, high dict)
        ("Utilisation u (1% / 90%, observed span)", ("90%", dict(u=.9)), ("1%", dict(u=.01))),
        ("Life (years)", ("6", dict(life=6)), ("3", dict(life=3))),
        ("Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02)", ("4%", dict(wacc=.04)), ("15%", dict(wacc=.15))),
        ("Server capex (A: -25% / +25%)", ("-25%", dict(capex_mult=.75)), ("+25%", dict(capex_mult=1.25))),
        ("Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22)", ("1.0x", dict(tps_mult=1.0)), ("0.15x", dict(tps_mult=.15))),
        ("Facility cost (x0.5 / colocation CBRE A)", ("x0.5", dict(fac_mult=.5)), ("colo", dict(fac_override_eur=COLO_EUR_KW_YEAR))),
        ("Ops uplift (0% / 20%)", ("0%", dict(ops=0)), ("20%", dict(ops=.2))),
        ("Electricity price (SE excl. / DE incl.)", ("SE excl.", dict(kwh=.0728)), ("DE incl.", dict(kwh=.1869))),
        ("PUE (1.14 / 1.54)", ("1.14", dict(pue=1.14)), ("1.54", dict(pue=1.54))),
        ("FX USD per EUR (1.05 / 1.25)", ("1.25", dict(fx=1.25)), ("1.05", dict(fx=1.05))),
    ]
    for a in (ANCH[1], ANCH[0]):
        base = own(a, .6, p)
        rows = []
        for name, (ll, ld), (hl, hd) in VAR:
            def ev(d):
                d = dict(d)
                u = d.pop("u", .6)
                return own(a, u, dict(p, **d))
            lo, hi = ev(ld), ev(hd)
            rows.append((hi - lo, [name, f"{ll}: {fmt(lo)}", f"{hl}: {fmt(hi)}", fmt(hi - lo), f"{(hi - lo) / base:.0%}"]))
        rows.sort(key=lambda r: -r[0])
        print(f"{a[0]}, base {fmt(base)} EUR per million tokens (u = 60%)\n")
        table(["Rank", "Input", "Low case", "High case", "Swing EUR/Mtok", "Swing / base"], [[i + 1] + r[1] for i, r in enumerate(rows)])
        print("Without the two ranges that are proportional to 1/u by construction, the order is: " + ", ".join(r[1][0] for r in rows if not r[1][0].startswith(("Utilisation", "Tokens/s"))) + ".\n")
    print("Elasticity of own cost per token with respect to each input (percentage change of cost for +1% of the input, central difference), Llama 2 70B B200, u = 60%:\n")
    a = ANCH[1]
    rows = []
    for key in ("capex_mult", "tps_mult", "wacc", "kwh", "pue", "fac_mult", "ops", "fx"):
        up, dn = own(a, .6, dict(p, **{key: p[key] * 1.01})), own(a, .6, dict(p, **{key: p[key] * 0.99}))
        rows.append(((up - dn) / own(a, .6, p) / 0.02, key))
    uu = (own(a, .606, p) - own(a, .594, p)) / own(a, .6, p) / 0.02
    lf = (own(a, .6, dict(p, life=5.05)) - own(a, .6, dict(p, life=4.95))) / own(a, .6, p) / (0.1 / 5)
    rows += [(uu, "u"), (lf, "life")]
    rows.sort(key=lambda r: -abs(r[0]))
    table(["Input", "Elasticity"], [[k, f"{e:+.2f}"] for e, k in rows])

    print("## 10. Price is not cost: gpt-oss-120b (MoE) on B200, own cost against hosted list price (USD per million OUTPUT tokens)\n")
    a = ANCH[7]
    rows = []
    for u in (.3, .6, .9):
        rows.append([f"{u:.0%}", fmt(own(a, u, p) * fx), fmt(rent_committed(a, u, p) * fx), fmt(rent_ondemand(a, p) * fx)])
    table(["u", "Own USD/Mtok", "Committed rent USD/Mtok", "On-demand rent USD/Mtok"], rows)
    print("Hosted list output prices (21K-25): " + "; ".join(f"{k} USD {v:.2f}" for k, v in HOSTED_USD_PER_M_OUT.items()) + ". "
          "Input tokens are priced separately (USD 0.037 to 0.15 per million); the modelled cost is per output token and includes the prefill work of the benchmark mix.\n")
    print("Utilisation at which own cost per output token equals each hosted output price (B200, gpt-oss-120b):\n")
    rows = []
    for k, v in HOSTED_USD_PER_M_OUT.items():
        ustar = server_hour("B200", p)["total"] / (mtok_hour(a[2], p) * v / fx)
        rows.append([k, f"{v:.2f}", f"{ustar:.1%}"])
    table(["Hosted price list", "USD per M output", "u at which own = price"], rows)
    print("Reasoning tokens are billed as output tokens (21K-26, 21K-27). If a request emits r reasoning tokens per visible answer token, the cost of one visible token is (1 + r) times the cost per output token (ILLUSTRATIVE r):\n")
    a = ANCH[6]
    rows = [[r, f"{1 + r}x", fmt(own(a, .6, p) * (1 + r)), fmt(own(a, .6, p) * (1 + r) * fx)] for r in (0, 2, 5, 10)]
    table(["r (A)", "Multiplier", "DeepSeek-R1 B200 v6.1 own u=60% EUR per M visible tokens", "USD"], rows)

    print("## 11. Software maturity and hardware anchors (own, u = 60%, EUR per million output tokens)\n")
    rows = []
    for a in ANCH:
        rows.append([a[0], a[4], f"{a[2]:,.1f}", f"{a[2] / HW[a[1]]['gpus']:,.1f}", fmt(own(a, .6, p)), fmt(own(a, 1.0, p))])
    table(["Anchor", "Prec.", "Tokens/s per system", "Tokens/s per GPU (derived)", "Own u=60%", "Own u=100%"], rows)
    print("DeepSeek-R1 B200, v5.1 to v6.1: throughput x%.2f, cost per token x%.2f (same hardware, 21K-09).\n"
          % (56121.3 / 18592.2, own(ANCH[6], .6, p) / own(ANCH[5], .6, p)))
    print("Cross-check against an external modelled point (not an input): InferenceX v2 gives about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s/user (21K-22, E1/E5). "
          "Model, own, DeepSeek-R1 B200 v6.1 at u = 100%%: EUR %s = USD %s per million output tokens; MLPerf Server TPOT limit is 80 ms (12.5 tokens/s/user), so the interactivity differs and the figures are not like for like.\n"
          % (fmt(own(ANCH[6], 1.0, p)), fmt(own(ANCH[6], 1.0, p) * fx)))
    print("Cross-check of own cost per GPU-hour against SemiAnalysis USD 1.42 per GPU-hour excluding rental margin (21H-19; GPU, life and inputs not stated, so not an input): "
          "model B200 EUR %s = USD %s, H200 EUR %s = USD %s per GPU-hour.\n"
          % (fmt(server_hour("B200", p)["total"] / 8), fmt(server_hour("B200", p)["total"] / 8 * fx),
             fmt(server_hour("H200", p)["total"] / 8), fmt(server_hour("H200", p)["total"] / 8 * fx)))


def gpuh(hw, p):
    return server_hour(hw, p)["total"] / HW[hw]["gpus"]


def main2():
    """Sections 12 to 19, added after round 1 of the review."""
    p = BASE
    fx = p["fx"]
    print("## 12. Break-even with and without a headroom factor b\n")
    print("Definitions. Occupancy a = share of paid hours in which the system serves load. Headroom b = load level in those hours as a share of the benchmark "
          "saturation throughput (b below 1 keeps latency within the TTFT/TPOT limits). u = a x b for the owner, who pays for every hour. "
          "A pay-per-use renter pays R per hour for the hours with load only, and needs the same headroom b. Own cost per token F / (a b M); rent per token R / (b M). "
          "Own is cheaper when a > F / R: the break-even OCCUPANCY a* = F / R does not depend on b. In saturation terms u* = b F / R, which falls as b falls. "
          "The 25% of round 1 is a*, and it equals u* only at b = 1 (the upper bound of u*). "
          "If the renter instead holds instances in hours it does not use (occupancy a_r), rent per token is R / (a_r b M) and the owner's break-even occupancy falls to a_r F / R. "
          "With a_r = 1 (instances held and always used) the comparison is own per hour against rent per hour, no break-even exists, and the ratio F / R applies at every u.\n")
    rows = []
    for hw in HW:
        F, R = server_hour(hw, p)["total"], rent_hour(hw, 0, p)
        rows.append([hw, f"{F / R:.1%}"] + [f"{b * F / R:.1%}" for b in (1.0, 0.8, 0.7)] + [f"{a_r * F / R:.1%}" for a_r in (0.8, 0.6)])
    table(["System (vs on-demand list, table 3)", "a* = F/R (any common b)", "u* at b = 1.0", "u* at b = 0.8", "u* at b = 0.7",
           "a* if renter holds at a_r = 0.8", "a* if renter holds at a_r = 0.6"], rows)
    print("u* is a ratio of a modelled hourly cost to a list price per hour. It does not depend on the throughput anchor, the model served, the precision or the token, "
          "which is why it is the same for all anchors of one hardware class. The anchor enters only the cost per token.\n")

    print("## 13. Is the H200 and B200 agreement an artefact of the 1.6x B200 capex assumption?\n")
    print("Nebius on-demand B200 / H200 = %.3f; assumed B200 / H200 capex = 1.6. Variants of B200 capex (multiple of the USD 250,000 H100 server, A):\n" % (8.50 / 5.40))
    rows = []
    c0 = HW["B200"]["capex"]
    for m in (1.3, 1.6, 2.0):
        HW["B200"]["capex"] = 250e3 * m
        F, R = server_hour("B200", p)["total"], rent_hour("B200", 0, p)
        rows.append([f"{m:.1f}x = USD {250e3 * m:,.0f}", fmt(F / 8), f"{F / R:.1%}", f"{F / rent_hour('B200', 1, p):.2f}", f"{rent_hour('B200', 1, p) / F:.2f}",
                     fmt(own(ANCH[1], .6, p)), fmt(own(ANCH[1], .3, p))])
    HW["B200"]["capex"] = c0
    table(["B200 server capex", "Own EUR per GPU-h", "u* vs Nebius on-demand 8.50", "Own / committed (Silicon 7.64)", "Committed / own", "Llama 2 70B own u=60%", "own u=30%"], rows)
    print("H200 capex variants (multiple of the H100 server, A; the H200 may cost more than the H100):\n")
    rows = []
    c0 = HW["H200"]["capex"]
    for m in (1.0, 1.2, 1.4):
        HW["H200"]["capex"] = c0 * m
        F, R = server_hour("H200", p)["total"], rent_hour("H200", 0, p)
        rows.append([f"{m:.1f}x = USD {c0 * m:,.0f}", fmt(F / 8), f"{F / R:.1%}", f"{rent_hour('H200', 1, p) / F:.2f}", fmt(own(ANCH[0], .6, p))])
    HW["H200"]["capex"] = c0
    table(["H200 server capex", "Own EUR per GPU-h", "u* vs Nebius on-demand 5.40", "Committed (3.76) / own", "Llama 2 70B own u=60%"], rows)
    print("The u* values 24.9% (H200) and 24.8% (B200) agree because the assumed capex ratio (1.6 x) is close to the rent ratio 8.50 / 5.40 = 1.57 and the H200 price is assumed equal to the H100 price; "
          "they are not two confirmations. The spread of u* over the lists of table 4 (10% to 30%) is the honest range.\n")

    print("## 14. Cost of capital and the committed-rent to own-cost ratio\n")
    print("Ledger: CoreWeave's recourse DDTL facilities carry effective rates of 9% to 15%, the non-recourse DDTL 4.0 about 7% (21I-02). A hyperscaler borrows for less; a leveraged neocloud for more.\n")
    rows = []
    for w in (0.08, 0.12, 0.15):
        q = dict(p, wacc=w)
        rows.append([f"{w:.0%}", fmt(gpuh("H200", q)), fmt(gpuh("B200", q)), f"{server_hour('H200', q)['total'] / rent_hour('H200', 0, q):.1%}",
                     f"{server_hour('B200', q)['total'] / rent_hour('B200', 0, q):.1%}", f"{rent_hour('H200', 1, q) / server_hour('H200', q)['total']:.2f}",
                     f"{rent_hour('B200', 1, q) / server_hour('B200', q)['total']:.2f}", fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[0], .6, q))])
    table(["WACC", "H200 own EUR/GPU-h", "B200 own EUR/GPU-h", "H200 u*", "B200 u*", "H200 committed / own", "B200 committed / own",
           "Llama 2 70B B200 own u=60%", "H200 own u=60%"], rows)
    print("Committed rent is 2.8 (H200) to 3.6 (B200) times the modelled own cost. What would have to be true: the model omits or understates lead time, software licences, "
          "staff beyond a 10% uplift, network and storage beyond the server price, failures and spares, and financing at observed rates; or the rent contains a scarcity premium in 2026 "
          "(21F-30, 21G-27); or the owner's server price is above the estimate (single-factor reading below). A cumulative stress of the B200 own cost:\n")
    steps = [("Base", {}), ("+ cost of capital 15%", dict(wacc=.15)), ("+ life 3 years", dict(life=3)), ("+ capex x1.5", dict(capex_mult=1.5)),
             ("+ operations uplift 30%", dict(ops=.3)), ("+ German price incl. taxes and PUE 1.54", dict(kwh=.1869, pue=1.54)),
             ("+ colocation facility (CBRE as monthly, A)", dict(fac_override_eur=COLO_EUR_KW_YEAR))]
    q, rows = dict(p), []
    for lab, d in steps:
        q = dict(q, **d)
        F = server_hour("B200", q)["total"]
        rows.append([lab, fmt(F / 8), f"{rent_hour('B200', 1, q) / F:.2f}", f"{F / rent_hour('B200', 0, q):.1%}"])
    table(["Step (cumulative)", "B200 own EUR per GPU-h", "Committed (7.64) / own", "u* vs Nebius on-demand"], rows)

    def capmult(hw):
        s0 = server_hour(hw, p)
        cp = s0["capital"] * (1 + p["ops"])
        return (rent_hour(hw, 1, p) - (s0["total"] - cp)) / cp
    print("Single-factor reading: own capex would have to be %.2f times the base (B200) or %.2f times (H200) for own to equal committed rent.\n" % (capmult("B200"), capmult("H200")))

    print("## 15. Electricity share of own cost: Sweden excl. taxes against Germany incl. taxes\n")
    rows = []
    for lab, kwh_ in (("Sweden band IF excl. taxes, EUR 0.0728", .0728), ("Germany band IF incl. taxes, EUR 0.1869", .1869)):
        for pue in (1.14, 1.3, 1.54):
            q = dict(p, kwh=kwh_, pue=pue)
            rows.append([lab, pue] + [f"{server_hour(h, q)['energy'] / server_hour(h, q)['total']:.1%}" for h in ("H200", "B200", "GB200")])
    table(["Price", "PUE", "H200 energy share", "B200 energy share", "GB200 NVL72 energy share"], rows)

    print("## 16. Worked organisations, German power price for Hansa (illustrative, A)\n")
    a = ANCH[6]  # DeepSeek-R1 B200 v6.1 (CoreWeave)
    mt = mtok_hour(a[2], p)
    claims, tok_claim, n_srv = 4e6, 200e3, 2
    demand_mtok = claims * tok_claim / 1e6
    cap_mtok = n_srv * mt * 8760
    u_h = demand_mtok / cap_mtok
    print(f"Hansa: {n_srv} x 8x B200, DeepSeek-R1 anchor {a[2]:,.1f} tokens/s ({a[6]}), {mt:.1f} M tokens per hour per server; capacity {cap_mtok / 1e3:,.1f} bn tokens a year; "
          f"demand {demand_mtok / 1e3:,.0f} bn; u = {u_h:.1%}. On-demand rent (Nebius 8.50 USD per GPU-hour): EUR {rent_ondemand(a, p):.3f} per M tokens, "
          f"EUR {rent_ondemand(a, p) * tok_claim / 1e6:.4f} per claim; committed rent at the same u: EUR {rent_committed(a, u_h, p):.3f} per M tokens.\n")
    rows = []
    for lab, q in (("Sweden, excl. taxes 0.0728, Epoch-derived facility (round 1)", p),
                   ("Germany, excl. taxes 0.1283, Epoch-derived facility", dict(p, kwh=.1283)),
                   ("Germany, incl. taxes 0.1869, Epoch-derived facility", dict(p, kwh=.1869)),
                   ("Germany, excl. taxes 0.1283, colocation EUR 145 per kW-month (A)", dict(p, kwh=.1283, fac_override_eur=COLO_EUR_KW_YEAR)),
                   ("Germany, incl. taxes 0.1869, colocation EUR 145 per kW-month (A)", dict(p, kwh=.1869, fac_override_eur=COLO_EUR_KW_YEAR))):
        yr = n_srv * server_hour("B200", q)["total"] * 8760
        per_m = yr / demand_mtok
        per_claim = yr / claims
        rent_claim = rent_ondemand(a, q) * tok_claim / 1e6
        rows.append([lab, f"{yr:,.0f}", f"{per_m:.3f}", f"{per_claim:.4f}", f"{rent_claim:.4f}", f"{(per_claim - rent_claim) * claims:,.0f}",
                     f"{server_hour('B200', q)['total'] / rent_hour('B200', 0, q):.1%}"])
    table(["Case", "Own cost EUR per year", "EUR per M tokens", "EUR per claim", "On-demand rent EUR per claim", "Modelled gap vs pay-per-use rent EUR per year", "u* vs Nebius on-demand"], rows)
    print("The gap is a modelled cost difference against pay-per-use rent. On-demand rent does not buy residency, exit control or committed capacity, so the gap is not a price of control. "
          "A two-server estate would not buy power at the band IF price (8 to 17 MW); the German price is the closest published indication, not a tariff for this estate.\n")
    a = ANCH[7]
    mt = mtok_hour(a[2], p)
    cap_m = mt * 730
    print(f"Nordvik: one 8x B200 at the gpt-oss-120b anchor ({a[2]:,.1f} tokens/s, {a[6]}): {mt:.1f} M tokens per hour, {cap_m / 1e3:,.1f} bn a month; "
          f"demand 2 bn a month gives u = {2000 / cap_m:.2%}; own cost EUR {server_hour('B200', p)['total'] * 730:,.0f} a month = EUR {server_hour('B200', p)['total'] * 730 / 2000:.2f} per M tokens; "
          f"hosted list USD 0.60 = EUR {0.60 / fx:.3f} per M, about EUR {0.60 / fx * 2000:,.0f} a month before input tokens; own = hosted at u = "
          f"{server_hour('B200', p)['total'] / (mt * 0.60 / fx):.1%}.\n")

    print("## 17. Small buyer (a few servers in a colocation hall): break-even with colocation rent and German power incl. taxes\n")
    rows = []
    for lab, q in (("Base (Epoch-derived, SE excl.)", p), ("Colocation, SE excl.", dict(p, fac_override_eur=COLO_EUR_KW_YEAR)),
                   ("Colocation, DE incl., PUE 1.54", dict(p, fac_override_eur=COLO_EUR_KW_YEAR, kwh=.1869, pue=1.54))):
        for hw in ("H200", "B200"):
            rows.append([lab, hw, fmt(gpuh(hw, q)), f"{server_hour(hw, q)['total'] / rent_hour(hw, 0, q):.1%}", f"{rent_hour(hw, 1, q) / server_hour(hw, q)['total']:.2f}"])
    table(["Case", "System", "Own EUR per GPU-h", "u* vs Nebius on-demand", "Committed / own"], rows)
    print("The break-even is a per-server ratio: the facility basis moves it by a few points and no scale threshold appears in the model. "
          "What a small buyer lacks (volume prices on the server, load to reach u, lead time) enters through the capex multiple and u, not through u*.\n")

    print("## 18. Explicit external cross-checks\n")
    rows = []
    for lab, q in (("Base (8%, 5 y)", p), ("12%, 5 y", dict(p, wacc=.12)), ("8%, 6 y", dict(p, life=6)), ("12%, 3 y", dict(p, wacc=.12, life=3))):
        rows.append([lab, f"{gpuh('H200', q) * fx:.2f}", f"{gpuh('B200', q) * fx:.2f}"])
    table(["Case", "H200 own USD per GPU-h", "B200 own USD per GPU-h"], rows)
    print("SemiAnalysis: USD 1.42 per GPU-hour excluding any rental margin (21H-19); the GPU, life, cost of capital and power price are not stated, so it is a cross-check of the order of magnitude, not an input. "
          "The model's own cost brackets it (H200 USD 1.34, B200 USD 2.11 at the base), but market committed rent (USD 3.76 and 7.64) is 2.6 to 5.4 times that figure.\n")
    a = ANCH[6]
    c100 = own(a, 1.0, p) * fx
    print(f"InferenceX v2 (21K-22): about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s per user, modelled by SemiAnalysis on an owned-hyperscaler basis. "
          f"Model at u = 100% on the MLPerf Server anchor (12.5 tokens/s per user at the 80 ms limit): USD {c100:.4f}. Ratio {0.56 / c100:.1f}. "
          f"A realised-throughput factor of {c100 / 0.56:.2f} on the anchor reproduces the InferenceX point: interactive products at 50 tokens/s per user run far below the MLPerf Server figure, "
          f"so the anchor is a floor on cost, and the throughput sensitivity should span 0.15 to 1.0.\n")

    print("## 19. Exact ratios quoted in the chapter\n")
    rows = [["Committed rent / own cost per GPU-hour, B200 (Silicon 7.64)", f"{rent_hour('B200', 1, p) / server_hour('B200', p)['total']:.3f}"],
            ["Committed rent / own cost per GPU-hour, H200 (Silicon 3.76)", f"{rent_hour('H200', 1, p) / server_hour('H200', p)['total']:.3f}"],
            ["Own / committed, B200", f"{server_hour('B200', p)['total'] / rent_hour('B200', 1, p):.3f}"],
            ["Own / committed, H200", f"{server_hour('H200', p)['total'] / rent_hour('H200', 1, p):.3f}"],
            ["Committed renter / owner cost per token, Llama 2 70B B200 (any u)", f"{rent_committed(ANCH[1], .3, p) / own(ANCH[1], .3, p):.3f}"],
            ["Committed renter / owner cost per token, Llama 2 70B H200 (any u)", f"{rent_committed(ANCH[0], .3, p) / own(ANCH[0], .3, p):.3f}"],
            ["Azure ND H100 v5 Sweden Central 15.977 / Nebius H100 4.50 (21G-11, 21G-22)", f"{127.816 / 8 / 4.50:.3f}"],
            ["Azure list 15.977 / Silicon Data index 3.19", f"{127.816 / 8 / 3.19:.3f}"],
            ["Nebius B200 / H200 on-demand", f"{8.50 / 5.40:.3f}"],
            ["Capex multiple for own = committed rent, H200 / B200", f"{capmult('H200'):.2f} / {capmult('B200'):.2f}"]]
    table(["Ratio", "Value"], rows)


if __name__ == "__main__":
    main()
    main2()
```

### A.5 Outputs and sensitivity tables

The outputs below are the unabridged output of `python3 -I research/model_21/full_model.py`. Sections 12 to 19 were added after round 1 (headroom and break-even, capex variants, cost of capital and the committed-rent ratio, electricity share, Hansa and Nordvik with the German price, small buyer, cross-checks, exact ratios).

#### 1. Base inputs and derived hourly costs (EUR per system-hour)

Facility cost: 1475 EUR per kW-year (Epoch-derived, WACC 8%, 14 y); colocation case: 1740 EUR per kW-year (CBRE as monthly, A)

| System | GPUs | Capex USD (A/21H-18) | kW load | Capital | Facility | Energy | Ops uplift | Total EUR/h | EUR per GPU-h | Capital share | Facility share | Energy share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H200 | 8 | 250,000 | 7.0 | 6.22 | 1.61 | 0.662 | 0.849 | 9.34 | 1.17 | 67% | 17% | 7.1% |
| B200 | 8 | 400,000 | 10.437 | 9.94 | 2.41 | 0.988 | 1.33 | 14.7 | 1.83 | 68% | 16% | 6.7% |
| GB200 | 72 | 3,900,000 | 120.0 | 97.0 | 20.2 | 11.4 | 12.9 | 141.4 | 1.96 | 69% | 14% | 8.0% |

Check of the capital recovery factors against Epoch (21H-12):

| Case | CRF at WACC 8% | Epoch CRF | WACC implied by Epoch CRF |
|---|---|---|---|
| 5y server 0.24 | 0.2505 | 0.24 | 0.064 |
| 14y facility 0.13 | 0.1213 | 0.13 | 0.092 |

#### 2. Own and rent per anchor at u = 30, 60, 90% (EUR per million output tokens)

| Anchor | Prec. | TTFT/TPOT | Min tokens/s per user at the limit | Submitter | Ledger | Tokens/s | M tok/h | Own 30% | Own 60% | Own 90% | Committed 30% | Committed 60% | Committed 90% | On-demand (any u) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) | fp8 | 2000/200 ms | 5.0 | Nebius | 21K-03 | 34,029.4 | 122.5 | 0.254 | 0.127 | 0.0847 | 0.712 | 0.356 | 0.237 | 0.307 |
| Llama 2 70B  B200 (v5.1) | fp4 | 2000/200 ms | 5.0 | NVIDIA (power: Lenovo run, 21K-14) | 21K-04 | 99,123.0 | 356.8 | 0.137 | 0.0685 | 0.0457 | 0.496 | 0.248 | 0.165 | 0.166 |
| Llama 2 70B  B200 (v6.1) | fp4 | 2000/200 ms | 5.0 | CoreWeave | 21K-05 | 102,398.0 | 368.6 | 0.133 | 0.0663 | 0.0442 | 0.481 | 0.24 | 0.16 | 0.16 |
| Llama 3.1 405B H200 (v5.1) | fp8 | 6000/175 ms | 5.7 | Nebius | 21K-08 | 295.4 | 1.06 | 29.3 | 14.6 | 9.76 | 82.0 | 41.0 | 27.3 | 35.3 |
| Llama 3.1 405B B200 (v5.1) | fp4 | 6000/175 ms | 5.7 | NVIDIA | 21K-08 | 1,240.4 | 4.47 | 11.0 | 5.48 | 3.65 | 39.7 | 19.8 | 13.2 | 13.2 |
| DeepSeek-R1  B200 (v5.1) | fp4 | 2000/80 ms | 12.5 | NVIDIA | 21K-09 | 18,592.2 | 66.9 | 0.731 | 0.365 | 0.244 | 2.65 | 1.32 | 0.882 | 0.883 |
| DeepSeek-R1  B200 (v6.1) | fp4 | 2000/80 ms | 12.5 | CoreWeave (different submitter from v5.1) | 21K-09 | 56,121.3 | 202.0 | 0.242 | 0.121 | 0.0807 | 0.877 | 0.438 | 0.292 | 0.293 |
| gpt-oss-120b B200 (v6.1) | fp4 | 3000/80 ms | 12.5 | CoreWeave | 21K-10 | 90,204.7 | 324.7 | 0.151 | 0.0753 | 0.0502 | 0.546 | 0.273 | 0.182 | 0.182 |
| DeepSeek-R1  GB200 NVL72 (v6.1) | fp4 | 2000/80 ms | 12.5 | NVIDIA | 21K-09 | 395,940.0 | 1,425 | 0.331 | 0.165 | 0.11 | 1.74 | 0.871 | 0.581 | 0.605 |

#### 3. Break-even utilisation u* (own equals pay-per-use rent; own is cheaper above u*)

| System | Own EUR per GPU-h | On-demand EUR per GPU-h | u* vs on-demand | Committed EUR per GPU-h | Own / committed (cost ratio, any u) |
|---|---|---|---|---|---|
| H200 | 1.17 | 4.7 | 24.9% | 3.27 | 0.36 |
| B200 | 1.83 | 7.39 | 24.8% | 6.64 | 0.28 |
| GB200 | 1.96 | 12.0 | 16.4% | 10.3 | 0.19 |

Against committed rent the ratio does not depend on u: both pay for every hour, so the ratio is own per GPU-hour / rent per GPU-hour.

Capex multiple of the base server price at which own cost equals rent (base capex is an estimate, 21H-18, hyperscaler volume pricing):

| System | Own = on-demand at u 30% | at u 60% | at u 90% | Own = committed rent (any u) |
|---|---|---|---|---|
| H200 | 1.28 | 2.93 | 4.58 | 3.46 |
| B200 | 1.28 | 2.90 | 4.52 | 4.52 |
| GB200 | 2.10 | 4.52 | 6.95 | 6.66 |

#### 4. Break-even against ledger rental prices (own cost per GPU-hour / rent per GPU-hour)

| Rental offer | Own class | Price per GPU-h | EUR per GPU-h | Form | Ledger | Own EUR per GPU-h | Own / rent = u* (pay per use) or cost ratio (committed) |
|---|---|---|---|---|---|---|---|
| Nebius on-demand H200 | H200 | 5.40 USD | 4.70 | pay per use | 21G-22 | 1.17 | 0.25 |
| Silicon Data H200 index | H200 | 3.76 USD | 3.27 | market (contract-adjusted) | 21G-25 | 1.17 | 0.36 |
| OVHcloud h200-1920 (EUR 42.00 / 8) | H200 | 5.25 EUR | 5.25 | pay per use | 21G-23 | 1.17 | 0.22 |
| AWS p5en us-east-1 on-demand | H200 | 7.91 USD | 6.88 | pay per use | 21G-03 | 1.17 | 0.17 |
| AWS p5en EU (Stockholm) on-demand | H200 | 8.47 USD | 7.36 | pay per use | 21G-05 | 1.17 | 0.16 |
| AWS Capacity Block p5e (8 x H200) | H200 | 6.87 USD | 5.97 | fixed period, paid in full | 21G-08 | 1.17 | 0.20 |
| Azure ND H200 v5 Sweden Central on-demand | H200 | 13.78 USD | 11.99 | pay per use | 21G-13 | 1.17 | 0.10 |
| Azure ND H200 v5 Sweden Central 1-year reserved | H200 | 7.56 USD | 6.58 | committed | 21G-13 | 1.17 | 0.18 |
| Azure ND H200 v5 Sweden Central 3-year reserved | H200 | 6.86 USD | 5.97 | committed | 21G-13 | 1.17 | 0.20 |
| Google a3-ultragpu-8g 3-year CUD (region presumed) | H200 | 4.65 USD | 4.04 | committed | 21G-16 | 1.17 | 0.29 |
| Nebius on-demand B200 | B200 | 8.50 USD | 7.39 | pay per use | 21G-22 | 1.83 | 0.25 |
| Silicon Data B200 index | B200 | 7.64 USD | 6.64 | market (contract-adjusted) | 21G-25 | 1.83 | 0.28 |
| Lambda HGX B200 8-GPU on-demand | B200 | 7.69 USD | 6.69 | pay per use | 21G-20 | 1.83 | 0.27 |
| CoreWeave HGX B200 on-demand | B200 | 14.38 USD | 12.50 | pay per use | 21G-18 | 1.83 | 0.15 |
| AWS p6-b200 us-east-1 on-demand | B200 | 14.24 USD | 12.38 | pay per use | 21G-04 | 1.83 | 0.15 |
| AWS p6-b200 EU (Stockholm) on-demand | B200 | 17.91 USD | 15.57 | pay per use | 21G-05 | 1.83 | 0.12 |
| AWS Capacity Block p6-b200 (Stockholm) | B200 | 14.21 USD | 12.35 | fixed period, paid in full | 21G-08 | 1.83 | 0.15 |
| Google a4-highgpu-8g 3-year CUD (region presumed) | B200 | 7.09 USD | 6.17 | committed | 21G-16 | 1.83 | 0.30 |
| CoreWeave GB200 NVL72 on-demand (per GPU) | GB200 | 13.77 USD | 11.97 | pay per use | 21G-18 | 1.96 | 0.16 |
| Azure ND GB200 v6 3-year reserved (per GPU) | GB200 | 11.90 USD | 10.35 | committed | 21G-14 | 1.96 | 0.19 |

#### 5. Sensitivity to utilisation, 10% to 90% (EUR per million output tokens, own / committed rent)

| Anchor | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% |
|---|---|---|---|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) own | 0.763 | 0.381 | 0.254 | 0.191 | 0.153 | 0.127 | 0.109 | 0.0953 | 0.0847 |
| Llama 2 70B  H200 (v5.1) committed | 2.14 | 1.07 | 0.712 | 0.534 | 0.427 | 0.356 | 0.305 | 0.267 | 0.237 |
| Llama 2 70B  B200 (v5.1) own | 0.411 | 0.206 | 0.137 | 0.103 | 0.0822 | 0.0685 | 0.0587 | 0.0514 | 0.0457 |
| Llama 2 70B  B200 (v5.1) committed | 1.49 | 0.745 | 0.496 | 0.372 | 0.298 | 0.248 | 0.213 | 0.186 | 0.165 |
| Llama 2 70B  B200 (v6.1) own | 0.398 | 0.199 | 0.133 | 0.0995 | 0.0796 | 0.0663 | 0.0569 | 0.0498 | 0.0442 |
| Llama 2 70B  B200 (v6.1) committed | 1.44 | 0.721 | 0.481 | 0.36 | 0.288 | 0.24 | 0.206 | 0.18 | 0.16 |
| Llama 3.1 405B H200 (v5.1) own | 87.9 | 43.9 | 29.3 | 22.0 | 17.6 | 14.6 | 12.6 | 11.0 | 9.76 |
| Llama 3.1 405B H200 (v5.1) committed | 246.0 | 123.0 | 82.0 | 61.5 | 49.2 | 41.0 | 35.1 | 30.7 | 27.3 |
| Llama 3.1 405B B200 (v5.1) own | 32.9 | 16.4 | 11.0 | 8.21 | 6.57 | 5.48 | 4.69 | 4.11 | 3.65 |
| Llama 3.1 405B B200 (v5.1) committed | 119.0 | 59.5 | 39.7 | 29.8 | 23.8 | 19.8 | 17.0 | 14.9 | 13.2 |
| DeepSeek-R1  B200 (v5.1) own | 2.19 | 1.1 | 0.731 | 0.548 | 0.438 | 0.365 | 0.313 | 0.274 | 0.244 |
| DeepSeek-R1  B200 (v5.1) committed | 7.94 | 3.97 | 2.65 | 1.99 | 1.59 | 1.32 | 1.13 | 0.993 | 0.882 |
| DeepSeek-R1  B200 (v6.1) own | 0.726 | 0.363 | 0.242 | 0.182 | 0.145 | 0.121 | 0.104 | 0.0908 | 0.0807 |
| DeepSeek-R1  B200 (v6.1) committed | 2.63 | 1.32 | 0.877 | 0.658 | 0.526 | 0.438 | 0.376 | 0.329 | 0.292 |
| gpt-oss-120b B200 (v6.1) own | 0.452 | 0.226 | 0.151 | 0.113 | 0.0904 | 0.0753 | 0.0646 | 0.0565 | 0.0502 |
| gpt-oss-120b B200 (v6.1) committed | 1.64 | 0.818 | 0.546 | 0.409 | 0.327 | 0.273 | 0.234 | 0.205 | 0.182 |
| DeepSeek-R1  GB200 NVL72 (v6.1) own | 0.992 | 0.496 | 0.331 | 0.248 | 0.198 | 0.165 | 0.142 | 0.124 | 0.11 |
| DeepSeek-R1  GB200 NVL72 (v6.1) committed | 5.23 | 2.61 | 1.74 | 1.31 | 1.05 | 0.871 | 0.747 | 0.653 | 0.581 |

#### 6. Sensitivity to life (3 to 6 years) and cost of capital, own, u = 60% (EUR per million output tokens)

| Life (y) | WACC | Llama 2 70B  H200 (v5.1) | Llama 2 70B  B200 (v5.1) | Llama 3.1 405B B200 (v5.1) | gpt-oss-120b B200 (v6.1) | B200 capital share of total |
|---|---|---|---|---|---|---|
| 3 | 4% | 0.164 | 0.0887 | 7.09 | 0.0975 | 75% |
| 3 | 8% | 0.178 | 0.0966 | 7.72 | 0.106 | 74% |
| 3 | 12% | 0.194 | 0.105 | 8.38 | 0.115 | 74% |
| 4 | 4% | 0.132 | 0.0714 | 5.71 | 0.0785 | 72% |
| 4 | 8% | 0.146 | 0.079 | 6.32 | 0.0868 | 71% |
| 4 | 12% | 0.161 | 0.0871 | 6.96 | 0.0957 | 70% |
| 5 | 4% | 0.113 | 0.061 | 4.88 | 0.0671 | 68% |
| 5 | 8% | 0.127 | 0.0685 | 5.48 | 0.0753 | 68% |
| 5 | 12% | 0.142 | 0.0765 | 6.11 | 0.0841 | 67% |
| 6 | 4% | 0.101 | 0.0541 | 4.33 | 0.0595 | 65% |
| 6 | 8% | 0.114 | 0.0616 | 4.92 | 0.0677 | 65% |
| 6 | 12% | 0.129 | 0.0695 | 5.56 | 0.0764 | 65% |

Life against utilisation, Llama 2 70B B200 (v5.1), own, EUR per million output tokens:

| Life (y) | u 10% | u 30% | u 60% | u 90% |
|---|---|---|---|---|
| 3 | 0.58 | 0.193 | 0.0966 | 0.0644 |
| 4 | 0.474 | 0.158 | 0.079 | 0.0527 |
| 5 | 0.411 | 0.137 | 0.0685 | 0.0457 |
| 6 | 0.369 | 0.123 | 0.0616 | 0.041 |

#### 7. Electricity: Sweden against Germany, band IF, 2025-S2 (21H-26); u = 60%; own, EUR per million output tokens

| Price EUR/kWh | PUE | B200 energy EUR/h | Energy share of own cost | Llama 2 70B B200 | 405B B200 | Llama 2 70B H200 |
|---|---|---|---|---|---|---|
| SE excl. taxes 0.0728 | 1.14 | 0.866 | 6.0% | 0.0679 | 5.43 | 0.126 |
| SE excl. taxes 0.0728 | 1.3 | 0.988 | 6.7% | 0.0685 | 5.48 | 0.127 |
| SE excl. taxes 0.0728 | 1.54 | 1.17 | 7.9% | 0.0695 | 5.55 | 0.129 |
| SE incl. taxes 0.0917 | 1.14 | 1.09 | 7.4% | 0.0691 | 5.52 | 0.128 |
| SE incl. taxes 0.0917 | 1.3 | 1.24 | 8.3% | 0.0699 | 5.58 | 0.13 |
| SE incl. taxes 0.0917 | 1.54 | 1.47 | 9.7% | 0.071 | 5.68 | 0.132 |
| DE excl. taxes 0.1283 | 1.14 | 1.53 | 10.0% | 0.0713 | 5.7 | 0.132 |
| DE excl. taxes 0.1283 | 1.3 | 1.74 | 11.2% | 0.0724 | 5.79 | 0.135 |
| DE excl. taxes 0.1283 | 1.54 | 2.06 | 13.0% | 0.0741 | 5.92 | 0.138 |
| DE incl. taxes 0.1869 | 1.14 | 2.22 | 13.9% | 0.0749 | 5.98 | 0.139 |
| DE incl. taxes 0.1869 | 1.3 | 2.54 | 15.5% | 0.0765 | 6.11 | 0.143 |
| DE incl. taxes 0.1869 | 1.54 | 3 | 17.8% | 0.0789 | 6.3 | 0.147 |

Energy per million output tokens at the wall (kWh, before PUE), u = 100%, measured power over tokens per hour (21K-14, 21K-15 arithmetic):

| Run | J per output token | Per million output tokens (server, at wall) |
|---|---|---|
| Llama 2 70B B200 (21K-14) | 0.105 | 0.02922 kWh (29.22 Wh) |
| Llama 3.1 405B B200 (21K-15) | 7.654 | 2.126 kWh (2126 Wh) |

#### 8. Facility cost basis (own, u = 60%, EUR per million output tokens)

| Facility basis | EUR per kW-year | Llama 2 70B B200 | Llama 2 70B H200 | B200 facility share |
|---|---|---|---|---|
| Epoch-derived (base) | 1,475 | 0.0685 | 0.127 | 16.4% |
| Epoch-derived x 0.5 | 737.3 | 0.0624 | 0.115 | 9.0% |
| Colocation: CBRE 145 EUR per kW as monthly (A) | 1,740 | 0.0708 | 0.131 | 18.7% |

#### 9. Tornado: swing in EUR per million output tokens (own, u = 60% unless the row varies u)

Llama 2 70B  B200 (v5.1), base 0.0685 EUR per million tokens (u = 60%)

| Rank | Input | Low case | High case | Swing EUR/Mtok | Swing / base |
|---|---|---|---|---|---|
| 1 | Utilisation u (1% / 90%, observed span) | 90%: 0.0457 | 1%: 4.11 | 4.07 | 5933% |
| 2 | Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22) | 1.0x: 0.0685 | 0.15x: 0.457 | 0.388 | 567% |
| 3 | Life (years) | 6: 0.0616 | 3: 0.0966 | 0.035 | 51% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.0558 | +25%: 0.0813 | 0.0255 | 37% |
| 5 | Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02) | 4%: 0.061 | 15%: 0.0827 | 0.0217 | 32% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.0623 | 20%: 0.0748 | 0.0125 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.0635 | 1.05: 0.0746 | 0.0111 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.0624 | colo: 0.0708 | 0.00841 | 12% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.0685 | DE incl.: 0.0765 | 0.00795 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.0679 | 1.54: 0.0695 | 0.00156 | 2% |

Without the two ranges that are proportional to 1/u by construction, the order is: Life (years), Server capex (A: -25% / +25%), Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02), Ops uplift (0% / 20%), FX USD per EUR (1.05 / 1.25), Facility cost (x0.5 / colocation CBRE A), Electricity price (SE excl. / DE incl.), PUE (1.14 / 1.54).

Llama 2 70B  H200 (v5.1), base 0.127 EUR per million tokens (u = 60%)

| Rank | Input | Low case | High case | Swing EUR/Mtok | Swing / base |
|---|---|---|---|---|---|
| 1 | Utilisation u (1% / 90%, observed span) | 90%: 0.0847 | 1%: 7.63 | 7.54 | 5933% |
| 2 | Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22) | 1.0x: 0.127 | 0.15x: 0.847 | 0.72 | 567% |
| 3 | Life (years) | 6: 0.114 | 3: 0.178 | 0.0638 | 50% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.104 | +25%: 0.15 | 0.0465 | 37% |
| 5 | Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02) | 4%: 0.113 | 15%: 0.154 | 0.0404 | 32% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.116 | 20%: 0.139 | 0.0231 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.118 | 1.05: 0.138 | 0.0205 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.115 | colo: 0.131 | 0.0164 | 13% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.127 | DE incl.: 0.143 | 0.0155 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.126 | 1.54: 0.129 | 0.00305 | 2% |

Without the two ranges that are proportional to 1/u by construction, the order is: Life (years), Server capex (A: -25% / +25%), Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02), Ops uplift (0% / 20%), FX USD per EUR (1.05 / 1.25), Facility cost (x0.5 / colocation CBRE A), Electricity price (SE excl. / DE incl.), PUE (1.14 / 1.54).

Elasticity of own cost per token with respect to each input (percentage change of cost for +1% of the input, central difference), Llama 2 70B B200, u = 60%:

| Input | Elasticity |
|---|---|
| u | -1.00 |
| tps_mult | -1.00 |
| fx | -0.93 |
| capex_mult | +0.75 |
| life | -0.61 |
| wacc | +0.23 |
| fac_mult | +0.18 |
| ops | +0.09 |
| kwh | +0.07 |
| pue | +0.07 |

#### 10. Price is not cost: gpt-oss-120b (MoE) on B200, own cost against hosted list price (USD per million OUTPUT tokens)

| u | Own USD/Mtok | Committed rent USD/Mtok | On-demand rent USD/Mtok |
|---|---|---|---|
| 30% | 0.173 | 0.627 | 0.209 |
| 60% | 0.0866 | 0.314 | 0.209 |
| 90% | 0.0577 | 0.209 | 0.209 |

Hosted list output prices (21K-25): Together AI USD 0.60; Fireworks AI USD 0.60; DeepInfra USD 0.17. Input tokens are priced separately (USD 0.037 to 0.15 per million); the modelled cost is per output token and includes the prefill work of the benchmark mix.

Utilisation at which own cost per output token equals each hosted output price (B200, gpt-oss-120b):

| Hosted price list | USD per M output | u at which own = price |
|---|---|---|
| Together AI | 0.60 | 8.7% |
| Fireworks AI | 0.60 | 8.7% |
| DeepInfra | 0.17 | 30.6% |

Reasoning tokens are billed as output tokens (21K-26, 21K-27). If a request emits r reasoning tokens per visible answer token, the cost of one visible token is (1 + r) times the cost per output token (ILLUSTRATIVE r):

| r (A) | Multiplier | DeepSeek-R1 B200 v6.1 own u=60% EUR per M visible tokens | USD |
|---|---|---|---|
| 0 | 1x | 0.121 | 0.139 |
| 2 | 3x | 0.363 | 0.418 |
| 5 | 6x | 0.726 | 0.835 |
| 10 | 11x | 1.33 | 1.53 |

#### 11. Software maturity and hardware anchors (own, u = 60%, EUR per million output tokens)

| Anchor | Prec. | Tokens/s per system | Tokens/s per GPU (derived) | Own u=60% | Own u=100% |
|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) | fp8 | 34,029.4 | 4,253.7 | 0.127 | 0.0763 |
| Llama 2 70B  B200 (v5.1) | fp4 | 99,123.0 | 12,390.4 | 0.0685 | 0.0411 |
| Llama 2 70B  B200 (v6.1) | fp4 | 102,398.0 | 12,799.8 | 0.0663 | 0.0398 |
| Llama 3.1 405B H200 (v5.1) | fp8 | 295.4 | 36.9 | 14.6 | 8.79 |
| Llama 3.1 405B B200 (v5.1) | fp4 | 1,240.4 | 155.1 | 5.48 | 3.29 |
| DeepSeek-R1  B200 (v5.1) | fp4 | 18,592.2 | 2,324.0 | 0.365 | 0.219 |
| DeepSeek-R1  B200 (v6.1) | fp4 | 56,121.3 | 7,015.2 | 0.121 | 0.0726 |
| gpt-oss-120b B200 (v6.1) | fp4 | 90,204.7 | 11,275.6 | 0.0753 | 0.0452 |
| DeepSeek-R1  GB200 NVL72 (v6.1) | fp4 | 395,940.0 | 5,499.2 | 0.165 | 0.0992 |

DeepSeek-R1 B200, v5.1 to v6.1: throughput x3.02, cost per token x0.33 (same hardware, 21K-09).

Cross-check against an external modelled point (not an input): InferenceX v2 gives about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s/user (21K-22, E1/E5). Model, own, DeepSeek-R1 B200 v6.1 at u = 100%: EUR 0.0726 = USD 0.0835 per million output tokens; MLPerf Server TPOT limit is 80 ms (12.5 tokens/s/user), so the interactivity differs and the figures are not like for like.

Cross-check of own cost per GPU-hour against SemiAnalysis USD 1.42 per GPU-hour excluding rental margin (21H-19; GPU, life and inputs not stated, so not an input): model B200 EUR 1.83 = USD 2.11, H200 EUR 1.17 = USD 1.34 per GPU-hour.

#### 12. Break-even with and without a headroom factor b

Definitions. Occupancy a = share of paid hours in which the system serves load. Headroom b = load level in those hours as a share of the benchmark saturation throughput (b below 1 keeps latency within the TTFT/TPOT limits). u = a x b for the owner, who pays for every hour. A pay-per-use renter pays R per hour for the hours with load only, and needs the same headroom b. Own cost per token F / (a b M); rent per token R / (b M). Own is cheaper when a > F / R: the break-even OCCUPANCY a* = F / R does not depend on b. In saturation terms u* = b F / R, which falls as b falls. The 25% of round 1 is a*, and it equals u* only at b = 1 (the upper bound of u*). If the renter instead holds instances in hours it does not use (occupancy a_r), rent per token is R / (a_r b M) and the owner's break-even occupancy falls to a_r F / R. With a_r = 1 (instances held and always used) the comparison is own per hour against rent per hour, no break-even exists, and the ratio F / R applies at every u.

| System (vs on-demand list, table 3) | a* = F/R (any common b) | u* at b = 1.0 | u* at b = 0.8 | u* at b = 0.7 | a* if renter holds at a_r = 0.8 | a* if renter holds at a_r = 0.6 |
|---|---|---|---|---|---|---|
| H200 | 24.9% | 24.9% | 19.9% | 17.4% | 19.9% | 14.9% |
| B200 | 24.8% | 24.8% | 19.9% | 17.4% | 19.9% | 14.9% |
| GB200 | 16.4% | 16.4% | 13.1% | 11.5% | 13.1% | 9.8% |

u* is a ratio of a modelled hourly cost to a list price per hour. It does not depend on the throughput anchor, the model served, the precision or the token, which is why it is the same for all anchors of one hardware class. The anchor enters only the cost per token.

#### 13. Is the H200 and B200 agreement an artefact of the 1.6x B200 capex assumption?

Nebius on-demand B200 / H200 = 1.574; assumed B200 / H200 capex = 1.6. Variants of B200 capex (multiple of the USD 250,000 H100 server, A):

| B200 server capex | Own EUR per GPU-h | u* vs Nebius on-demand 8.50 | Own / committed (Silicon 7.64) | Committed / own | Llama 2 70B own u=60% | own u=30% |
|---|---|---|---|---|---|---|
| 1.3x = USD 325,000 | 1.58 | 21.3% | 0.24 | 4.21 | 0.059 | 0.118 |
| 1.6x = USD 400,000 | 1.83 | 24.8% | 0.28 | 3.62 | 0.0685 | 0.137 |
| 2.0x = USD 500,000 | 2.18 | 29.4% | 0.33 | 3.05 | 0.0813 | 0.163 |

H200 capex variants (multiple of the H100 server, A; the H200 may cost more than the H100):

| H200 server capex | Own EUR per GPU-h | u* vs Nebius on-demand 5.40 | Committed (3.76) / own | Llama 2 70B own u=60% |
|---|---|---|---|---|
| 1.0x = USD 250,000 | 1.17 | 24.9% | 2.80 | 0.127 |
| 1.2x = USD 300,000 | 1.34 | 28.5% | 2.44 | 0.146 |
| 1.4x = USD 350,000 | 1.51 | 32.1% | 2.17 | 0.164 |

The u* values 24.9% (H200) and 24.8% (B200) agree because the assumed capex ratio (1.6 x) is close to the rent ratio 8.50 / 5.40 = 1.57 and the H200 price is assumed equal to the H100 price; they are not two confirmations. The spread of u* over the lists of table 4 (10% to 30%) is the honest range.

#### 14. Cost of capital and the committed-rent to own-cost ratio

Ledger: CoreWeave's recourse DDTL facilities carry effective rates of 9% to 15%, the non-recourse DDTL 4.0 about 7% (21I-02). A hyperscaler borrows for less; a leveraged neocloud for more.

| WACC | H200 own EUR/GPU-h | B200 own EUR/GPU-h | H200 u* | B200 u* | H200 committed / own | B200 committed / own | Llama 2 70B B200 own u=60% | H200 own u=60% |
|---|---|---|---|---|---|---|---|---|
| 8% | 1.17 | 1.83 | 24.9% | 24.8% | 2.80 | 3.62 | 0.0685 | 0.127 |
| 12% | 1.3 | 2.05 | 27.8% | 27.7% | 2.51 | 3.24 | 0.0765 | 0.142 |
| 15% | 1.41 | 2.21 | 30.0% | 30.0% | 2.32 | 3.00 | 0.0827 | 0.154 |

Committed rent is 2.8 (H200) to 3.6 (B200) times the modelled own cost. What would have to be true: the model omits or understates lead time, software licences, staff beyond a 10% uplift, network and storage beyond the server price, failures and spares, and financing at observed rates; or the rent contains a scarcity premium in 2026 (21F-30, 21G-27); or the owner's server price is above the estimate (single-factor reading below). A cumulative stress of the B200 own cost:

| Step (cumulative) | B200 own EUR per GPU-h | Committed (7.64) / own | u* vs Nebius on-demand |
|---|---|---|---|
| Base | 1.83 | 3.62 | 24.8% |
| + cost of capital 15% | 2.21 | 3.00 | 30.0% |
| + life 3 years | 2.98 | 2.23 | 40.3% |
| + capex x1.5 | 4.17 | 1.59 | 56.5% |
| + operations uplift 30% | 4.93 | 1.35 | 66.7% |
| + German price incl. taxes and PUE 1.54 | 5.26 | 1.26 | 71.2% |
| + colocation facility (CBRE as monthly, A) | 5.19 | 1.28 | 70.2% |

Single-factor reading: own capex would have to be 4.52 times the base (B200) or 3.46 times (H200) for own to equal committed rent.

#### 15. Electricity share of own cost: Sweden excl. taxes against Germany incl. taxes

| Price | PUE | H200 energy share | B200 energy share | GB200 NVL72 energy share |
|---|---|---|---|---|
| Sweden band IF excl. taxes, EUR 0.0728 | 1.14 | 6.3% | 6.0% | 7.1% |
| Sweden band IF excl. taxes, EUR 0.0728 | 1.3 | 7.1% | 6.7% | 8.0% |
| Sweden band IF excl. taxes, EUR 0.0728 | 1.54 | 8.3% | 7.9% | 9.4% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.14 | 14.5% | 13.9% | 16.3% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.3 | 16.2% | 15.5% | 18.1% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.54 | 18.6% | 17.8% | 20.7% |

#### 16. Worked organisations, German power price for Hansa (illustrative, A)

Hansa: 2 x 8x B200, DeepSeek-R1 anchor 56,121.3 tokens/s (CoreWeave (different submitter from v5.1)), 202.0 M tokens per hour per server; capacity 3,539.7 bn tokens a year; demand 800 bn; u = 22.6%. On-demand rent (Nebius 8.50 USD per GPU-hour): EUR 0.293 per M tokens, EUR 0.0585 per claim; committed rent at the same u: EUR 1.164 per M tokens.

| Case | Own cost EUR per year | EUR per M tokens | EUR per claim | On-demand rent EUR per claim | Modelled gap vs pay-per-use rent EUR per year | u* vs Nebius on-demand |
|---|---|---|---|---|---|---|
| Sweden, excl. taxes 0.0728, Epoch-derived facility (round 1) | 257,081 | 0.321 | 0.0643 | 0.0585 | 22,943 | 24.8% |
| Germany, excl. taxes 0.1283, Epoch-derived facility | 271,593 | 0.339 | 0.0679 | 0.0585 | 37,455 | 26.2% |
| Germany, incl. taxes 0.1869, Epoch-derived facility | 286,916 | 0.359 | 0.0717 | 0.0585 | 52,778 | 27.7% |
| Germany, excl. taxes 0.1283, colocation EUR 145 per kW-month (A) | 279,942 | 0.350 | 0.0700 | 0.0585 | 45,805 | 27.0% |
| Germany, incl. taxes 0.1869, colocation EUR 145 per kW-month (A) | 295,265 | 0.369 | 0.0738 | 0.0585 | 61,128 | 28.5% |

The gap is a modelled cost difference against pay-per-use rent. On-demand rent does not buy residency, exit control or committed capacity, so the gap is not a price of control. A two-server estate would not buy power at the band IF price (8 to 17 MW); the German price is the closest published indication, not a tariff for this estate.

Nordvik: one 8x B200 at the gpt-oss-120b anchor (90,204.7 tokens/s, CoreWeave): 324.7 M tokens per hour, 237.1 bn a month; demand 2 bn a month gives u = 0.84%; own cost EUR 10,712 a month = EUR 5.36 per M tokens; hosted list USD 0.60 = EUR 0.522 per M, about EUR 1,043 a month before input tokens; own = hosted at u = 8.7%.

#### 17. Small buyer (a few servers in a colocation hall): break-even with colocation rent and German power incl. taxes

| Case | System | Own EUR per GPU-h | u* vs Nebius on-demand | Committed / own |
|---|---|---|---|---|
| Base (Epoch-derived, SE excl.) | H200 | 1.17 | 24.9% | 2.80 |
| Base (Epoch-derived, SE excl.) | B200 | 1.83 | 24.8% | 3.62 |
| Colocation, SE excl. | H200 | 1.21 | 25.7% | 2.71 |
| Colocation, SE excl. | B200 | 1.89 | 25.6% | 3.51 |
| Colocation, DE incl., PUE 1.54 | H200 | 1.39 | 29.7% | 2.35 |
| Colocation, DE incl., PUE 1.54 | B200 | 2.17 | 29.4% | 3.06 |

The break-even is a per-server ratio: the facility basis moves it by a few points and no scale threshold appears in the model. What a small buyer lacks (volume prices on the server, load to reach u, lead time) enters through the capex multiple and u, not through u*.

#### 18. Explicit external cross-checks

| Case | H200 own USD per GPU-h | B200 own USD per GPU-h |
|---|---|---|
| Base (8%, 5 y) | 1.34 | 2.11 |
| 12%, 5 y | 1.50 | 2.35 |
| 8%, 6 y | 1.21 | 1.89 |
| 12%, 3 y | 2.04 | 3.23 |

SemiAnalysis: USD 1.42 per GPU-hour excluding any rental margin (21H-19); the GPU, life, cost of capital and power price are not stated, so it is a cross-check of the order of magnitude, not an input. The model's own cost brackets it (H200 USD 1.34, B200 USD 2.11 at the base), but market committed rent (USD 3.76 and 7.64) is 2.6 to 5.4 times that figure.

InferenceX v2 (21K-22): about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s per user, modelled by SemiAnalysis on an owned-hyperscaler basis. Model at u = 100% on the MLPerf Server anchor (12.5 tokens/s per user at the 80 ms limit): USD 0.0835. Ratio 6.7. A realised-throughput factor of 0.15 on the anchor reproduces the InferenceX point: interactive products at 50 tokens/s per user run far below the MLPerf Server figure, so the anchor is a floor on cost, and the throughput sensitivity should span 0.15 to 1.0.

#### 19. Exact ratios quoted in the chapter

| Ratio | Value |
|---|---|
| Committed rent / own cost per GPU-hour, B200 (Silicon 7.64) | 3.622 |
| Committed rent / own cost per GPU-hour, H200 (Silicon 3.76) | 2.800 |
| Own / committed, B200 | 0.276 |
| Own / committed, H200 | 0.357 |
| Committed renter / owner cost per token, Llama 2 70B B200 (any u) | 3.622 |
| Committed renter / owner cost per token, Llama 2 70B H200 (any u) | 2.800 |
| Azure ND H100 v5 Sweden Central 15.977 / Nebius H100 4.50 (21G-11, 21G-22) | 3.550 |
| Azure list 15.977 / Silicon Data index 3.19 | 5.008 |
| Nebius B200 / H200 on-demand | 1.574 |
| Capex multiple for own = committed rent, H200 / B200 | 3.46 / 4.52 |


### A.6 Limits of the model

- Costs not modelled: software licences (NVIDIA AI Enterprise or equivalents), data transfer, storage beyond the bundled capital, support contracts, procurement lead time, financing structure, residual value after the stated life (zero assumed), insurance, regulatory compliance cost, staff beyond the 10% uplift, and failed-hardware replacement (21H-02: 419 unexpected interruptions in 54 days at 16K GPUs).
- Idle power: energy uses load power for every hour, which overstates energy at low u (the measured minimum in the 405B run was 3,759 W, 21K-15). The effect is below the 6 to 8% energy share.
- Input tokens: the anchor counts output tokens only (21K-13). Long-input workloads (the InferenceX 8k/1k setting, 21K-22) load the prefill (W2) harder per output token and will have lower throughput than the MLPerf Llama 2 70B figure; the model has no separate input-token term. Use the tokens/s realisation row of the tornado.
- Interactivity: the Server limit of 200 ms TPOT for Llama 2 70B is 5 tokens/s per user; the 80 ms limit for DeepSeek-R1 and gpt-oss is 12.5 tokens/s per user. Interactive products with 50 tokens/s per user run at a lower throughput per system (the Interactive scenario rows in 21K-03 to 21K-06 are 34 to 69% of Server throughput).
- Hosted prices (21K-25) are list prices of providers whose utilisation, hardware, caching and margin are unknown; a hosted price below the modelled own cost does not show a subsidy, but it shows that the provider's u, throughput or cost differ from the model's.

### Appendix A, Chapter 22: the data-centre disclosure record (long version)

This is the long version of the record in the practical guide of Chapter 22. The format (`DCDR`) is the chapter's own illustration and no instrument defines it. Values marked as assumptions are a design case chosen to sit above the thresholds of Directive (EU) 2023/1791 Articles 12 and 26, not a sizing; Chapter 25 sets the values of the Nordvik Region site. The record in the chapter is an excerpt with the same keys. Every `null` is a figure to be measured or a reason to be written next to it.

```yaml
# DCDR (data-centre disclosure record): illustrative format of Chapter 22.
# The chapter block is an excerpt of this record; the keys are the same.
record: DCDR-NR-22-01
as_of: 2026-12-04
reporting_year: 2027                 # assumption: first full year of operation
status: design_case                      # planned | operating
owner_role: Head of the technical department
reviewer_role: Legal counsel
site:
  name: Candidate site, Nordvik Region
  type: enterprise                   # enterprise | colocation | co-hosting (Delegated Regulation 2024/1364)
  member_state: SE
  owner_or_manager: Nordvik Region   # Lag (2025:570) 3 §: whoever owns or manages
  municipality: null
  start_date: null
  floor_area_m2: null
scope:
  installed_it_kw: 1200              # assumption: a design case that crosses both thresholds, not a sizing; Chapter 25 sets site values
  rated_energy_input_mw: 1.8         # assumption: 1,200 kW x PUE 1.5; theoretical maximum at the electricity delivery boundary
  eed_art12_report: true             # installed IT power at least 500 kW
  eed_art26_cba: true                # rated energy input above 1 MW, newly planned
  waste_heat_duty_sweden: proposed   # 4 a § lagen (2014:268), Prop. 2026/27:20, before the Riksdag, undecided
  nis2_service_provider: unresolved  # depends on whether services are offered to others
  security_exemption_claimed: false  # Lag (2025:570) 4 §
eed_data:                            # Delegated Regulation 2024/1364, Annexes II and III
  period: {from: 2027-01-01, to: 2027-12-31}
  energy_mwh:
    e_dc: null                       # at the input, before the supply transfer switchgear
    e_it: null                       # at the UPS (EN 50600-4-2 category 1)
    e_reuse: null                    # only energy leaving the data-centre boundary
    e_res_tot: null                  # renewable energy
    e_res_guarantees_of_origin: null # guarantees of origin shown separately
  water_m3:
    w_in: null                       # total water input (W_IN); the 2026 act, once in force, uses freshwater input
  heat_c:
    waste_heat_temperature: null
    set_point_temperature: null
  utilisation:
    power_utilisation: null          # Annex VII indicator, as defined in the Regulation
  ict_capacity:
    servers_sert_sum: null           # SERT active-state performance (2019/424) or equivalent
    storage_raw_pb: null
    traffic_provisioned_gb_s: null   # removed once the 2026 act applies
    traffic_eb: {incoming: null, outgoing: null}   # removed once the 2026 act applies
  indicators:
    pue: e_dc / e_it
    wue_m3_per_mwh: w_in / e_it
    erf: e_reuse / e_dc
    ref: e_res_tot / e_dc
label_2026_act:                      # adopted by the Commission 2026-09-21, not shown to be in force on 2026-12-04
  applies_from: 2027-08-15           # expected, once the act is published
  pue_class: null                    # A (at most 1.15) to G (above 1.9)
  wue_class: null                    # A (at most 0.1) to G (above 1.0)
  waste_heat_reuse_ready: null
corporate_links:
  esrs_e1_7_total_energy_mwh: null   # revised ESRS, from financial years starting 2027
  esrs_scope2_location_and_market: null
  esrs_e3_4_water: {withdrawal_m3: null, discharge_m3: null, consumption_m3: null}
token_ledger:                        # voluntary: no instrument requires it
  # boundary mapping (the book's reading): it_at_ups = E_IT; facility_at_input = E_DC at the input; facility_at_meter = a named facility meter,
  # with the share of the building it serves stated (Chapter 23)
  energy_allocation:
    method: null                     # sub_metering | apportionment | dedicated_site
    basis: null                      # the meter, or the stated share and its reason
  blocks:                            # one block per workload class (W1 to W5, Chapter 2)
    - workload: W3
      model: null
      precision: null
      context_tokens: null
      latency_target_ms: null
      tokens_served: null
      tokens_per_s: {per_user: null, per_accelerator: null, per_rack: null}
      joules_per_token: {it_at_ups: null, facility_at_input: null, facility_at_meter: null}   # energy at the boundary x 3.6e9 J per MWh / tokens
      euro_per_million_tokens: null  # Chapter 21 model
  evidence_grade: null               # E1 to E5, for the weakest input
review:
  recomputed_by_second_person: false
  confidentiality_checked_by: null   # trade secrets removed before reporting
  reported_on: null                  # by 15 May of the following year
change_log:
  - {date: 2026-12-04, change: initial record, planned site}
```

The threshold check of the worked arithmetic (Article 51(2) of the AI Act and the guidelines' hardware-based estimate) as a small script. The inputs are the Commission's example inputs (989 × 10^12 FLOP/s, the dense BF16 peak of one H100 SXM, which is half of the 1,979 teraFLOPS that NVIDIA's page lists "with sparsity", and utilisation 0.5); the dense FP8 peak of 1,979 is the book's halving of the page's 3,958. The output is the book's own arithmetic (E5).

```python
"""Hardware-based estimate of cumulative training compute: C = N * L * H * U."""
PEAK_FLOPS = 989e12          # H100 SXM dense BF16 peak, as in the Commission's example (E3)
PEAK_FP8_DENSE = 1979e12     # book's halving of the page's 3,958 TFLOPS with sparsity (assumption)
UTILISATION = 0.5            # the Commission's example value
THRESHOLD = 1e25             # Article 51(2) presumption
INDICATIVE = 1e23            # indicative criterion for a general-purpose AI model

def compute_flop(gpu_hours: float, h=PEAK_FLOPS, u=UTILISATION) -> float:
    return gpu_hours * 3600 * h * u

def gpu_hours_for(flop: float, h=PEAK_FLOPS, u=UTILISATION) -> float:
    return flop / (3600 * h * u)

if __name__ == "__main__":
    print(f"to reach 1e25 FLOP: {gpu_hours_for(THRESHOLD):.2e} H100-hours")
    print(f"same at U=0.3: {gpu_hours_for(THRESHOLD, u=0.3):.2e} H100-hours")
    print(f"Commission example: {compute_flop(370_000):.2e} FLOP")
    print(f"512 accelerators, 90 days: {compute_flop(512 * 90 * 24):.2e} FLOP")
    print(f"same at dense FP8 peak, U=0.5: {gpu_hours_for(THRESHOLD, h=PEAK_FP8_DENSE):.2e} H100-hours")
    print(f"modification criterion (1/3 of 1e23): {gpu_hours_for(INDICATIVE / 3):.2e} H100-hours")
    print(f"fine-tune, 1,000 H100-hours: {compute_flop(1000):.2e} FLOP")
    print(f"10,000 H100 to 1e25, days: {gpu_hours_for(THRESHOLD) / 10_000 / 24:.1f}")
```

## Appendix A (Chapter 23): long versions of the artefacts

Illustrative formats of the book. Identifiers marked "illustrative" are this chapter's own and are not defined by any source. Every block parses as YAML.

### A.1 Metrics definition for the token ledger in operation (Chapter 23)

The chapter prints an excerpt of this block with the same keys. Boundary names `it_at_ups`, `facility_at_wall` and `facility_at_meter` are those of Chapter 22; `gpu` and `system` are device-level names of this chapter that sit inside `it_at_ups` and map to no Chapter 22 value. The optional keys `unit` and `note` appear only here.

```yaml
metrics_definition:
  version: "2026-12-04"
  owner: "platform operations lead"
  review: "quarterly, and at any driver, DCGM or OpenTelemetry version change"
  stated_with: [model, precision, context_tokens, latency_target_ms]
  boundaries: [gpu, system, it_at_ups, facility_at_wall, facility_at_meter]
  rules: ["one boundary per energy figure", "one goodput definition per figure", "metric name checked against the tool version"]
  terms:
    - term: tokens_counted_output
      metric: "gen_ai.client.inference.usage.output_tokens"
      unit: "{token}"
      note: "counter; includes reasoning tokens; do not sum token attributes over all spans"
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway; tokens as reported by software"
      maturity: "Development; names have changed"
    - term: tokens_counted_input
      metric: "gen_ai.client.inference.usage.input_tokens"
      unit: "{token}"
      note: "counter; includes cached tokens"
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway"
      maturity: "Development"
    - term: time_to_first_token
      metric: "histogram, seconds"
      defined_by: "OpenTelemetry GenAI conventions [2314]"
      boundary: "request"
      maturity: "Development"
    - term: time_per_output_token
      metric: "histogram, seconds; (request duration - time to first token) / output tokens after the first"
      defined_by: "OpenTelemetry GenAI conventions [2314]"
      boundary: "request, decode phase"
      maturity: "Development"
    - term: tokens_per_second_per_user
      metric: "tokens_counted_output per request / request duration"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the percentile and the latency target"
      maturity: "derived"
    - term: tokens_per_second_per_accelerator
      metric: "tokens_counted_output / window_seconds / accelerator_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the accelerator count and whether idle devices are counted"
      maturity: "derived"
    - term: tokens_per_second_per_rack
      metric: "tokens_counted_output / window_seconds / rack_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the rack definition"
      maturity: "derived"
    - term: gpu_board_power
      metric: "DCGM field 155 (BOARD_POWER_WATTS in current documentation)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU board; not wall power"
      maturity: "vendor documentation; names differ by DCGM release"
    - term: gpu_energy
      metric: "DCGM field 156, millijoules since the driver was loaded"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU board; resets at driver reload, so use deltas"
      maturity: "vendor documentation"
    - term: joules_per_token_gpu
      metric: "DCGM total energy (mJ) delta / tokens_counted_output delta"
      defined_by: "NVIDIA DCGM [2312], derived"
      boundary: "gpu: GPU board only; excludes host CPU, memory, network, conversion, cooling"
      maturity: "vendor documentation; derived"
    - term: joules_per_token_system
      metric: "system energy under the MLPerf Power method / tokens"
      defined_by: "MLPerf Power [2316]"
      boundary: "system: system as submitted; cooling excluded; switches estimated at 10,000-GPU scale"
      maturity: "published method"
    - term: joules_per_token_it_at_ups
      metric: "E_IT, energy at the UPS output, / tokens"
      defined_by: "Delegated Regulation (EU) 2024/1364 for E_IT [2226]"
      boundary: "it_at_ups: IT equipment energy at the UPS output; cooling and conversion before the UPS excluded"
      maturity: "defined for reporting; the token join is the book's"
    - term: joules_per_token_wall
      metric: "facility energy at the supply input / tokens"
      defined_by: "none; E_DC of Regulation 2024/1364 [2226] is the facility-side figure"
      boundary: "facility_at_wall: supply input before the transfer switchgear, whole building or a stated share"
      maturity: "no source gives a published fleet method"
    - term: joules_per_token_meter
      metric: "facility energy at a named meter / tokens"
      defined_by: "named meter; PUE categories in ISO/IEC 30134-2 [2324]"
      boundary: "facility_at_meter: state the meter, the PUE category and the share of the building it serves"
      maturity: "no source gives a published fleet method; edition in force unverified"
    - term: gpu_utilisation_driver
      metric: "DCGM field 203 (GPU_UTIL_RATIO in current documentation)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: share of time a kernel runs; not FLOPs achieved"
      maturity: "vendor documentation; a weak indicator [2303]"
    - term: tensor_pipe_activity
      metric: "DCGM profiling field 1004"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: cycles any tensor pipe is active over peak sustained elapsed cycles"
      maturity: "vendor documentation; name differs by version"
    - term: scheduler_allocation
      metric: "allocated GPU-hours / available GPU-hours"
      defined_by: "as in [2302]"
      boundary: "allocation, not use"
      maturity: "operator-defined"
    - term: goodput
      metric: "one of: Meta ETTR, ByteDance effective training time, Google ML Productivity Goodput"
      defined_by: "[2302], [2304], [2317]"
      boundary: "name the definition; state what counts as productive and as elapsed; never compare across definitions"
      maturity: "authors' definitions; not interchangeable"
    - term: model_flops_utilisation
      metric: "observed tokens per second / theoretical maximum at peak FLOPs, forward and backward only"
      defined_by: "PaLM [2318]"
      boundary: "peak depends on the precision and the published peak used"
      maturity: "authors' definition"
    - term: interruption_rate
      metric: "unexpected interruptions per day; MTTF by job size"
      defined_by: "[2301], [2302]"
      boundary: "one fleet and one health-check policy"
      maturity: "operator-defined"
    - term: sdc_suspects
      metric: "count of devices quarantined after a replay or screening mismatch"
      defined_by: "derived by the book from [2309], [2310]"
      boundary: "detected devices only; a lower bound"
      maturity: "derived"
    - term: device_error_counters
      metric: "DCGM XID (230), ECC single and double bit (310 to 313), retired pages (390 to 392), row remapping (393 to 396)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU-reported"
      maturity: "vendor documentation"
    - term: euro_per_million_tokens
      metric: "cost model of Chapter 21 / tokens_counted_output"
      defined_by: "Chapter 21"
      boundary: "cost basis stated there"
      maturity: "derived"
```

### A.2 Interruption log fields (Chapter 23)

```yaml
interruption_log_entry:
  id: "INT-0001"                      # illustrative
  job: "job-name"
  job_gpus: 1024
  class: unexpected                   # planned | unexpected
  cause_class: gpu                    # gpu | gpu_memory | software | network | host_maintenance | corruption_suspected | other
  detected_by: "health check"
  start: "2027-03-01T02:14:00Z"
  recovered: "2027-03-01T02:41:00Z"
  lost_work_minutes: 12
  manual_intervention: false
  device_quarantined: false
```

### A.3 Tenant register (Chapter 23)

```yaml
tenant_register:
  - tenant: "citizen-facing assistant"
    trust: "same organisation, public-facing, restricted data excluded"
    rung: "dedicated node"
    reason: "external users reach the application"
    residual_memory_clearing: true
    patch_policy: "critical 7 days, high 30 days"      # adjustable default
    confidential_computing: "not used; threat model is logical access, pilot considered"
  - tenant: "unit fine-tuning"
    trust: "same organisation, single data classification"
    rung: "MPS"
    reason: "one team, shared quota"
    residual_memory_clearing: true
    patch_policy: "critical 7 days, high 30 days"
    confidential_computing: "not used"
```

### A.4 Retirement record, long version (Chapter 23)

Illustrative format `RDR-HM-2301`; the example gives no instruction for performing any step. The chapter prints an excerpt with three of the five assets and the same keys.

```yaml
retirement_record:
  record: RDR-HM-2301
  ledger_target: TKL-HM-2301
  site: "German colocation, tranche 1"
  trigger: "planned refresh"
  decided_by: "head of security with third-party risk manager"
  contract:
    provider_register_entry: "updated"             # DORA Art 28(3)
    data_return_clause: "applied"                  # DORA Art 30(2)(d)
    exit_plan_checked: true                        # DORA Art 28(8)
  assets:
    - asset: ACC-BASEBOARD-0001
      kind: accelerator_baseboard
      persistent_state: "firmware, vendor to state"
      volatility_statement:
        requested: true
        received: false
        reference: ""
      method: "pending vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: ""
    - asset: BMC-0001
      kind: bmc
      persistent_state: "credentials, logs, firmware, keys"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "vendor reset and erase procedure"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "head of security delegate"
      evidence: "EVD-0002"
    - asset: NIC-DPU-0001
      kind: network_card_or_dpu
      persistent_state: "unknown; vendor to state"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "pending vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: ""
    - asset: SSD-0001
      kind: drive
      persistent_state: "model weights, prompts, caches"
      volatility_statement: {requested: true, received: true, reference: "VND-0003"}
      method: "purge by cryptographic erase"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "asset manager"
      evidence: "EVD-0004"
    - asset: HOST-FW-0001
      kind: host_firmware_and_tpm
      persistent_state: "BIOS settings, TPM keys"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "vendor secure erase"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "asset manager"
      evidence: "EVD-0005"
  export_check:
    destination: "inside the Union"
    re_export_considered: true                     # Regulation (EU) 2021/821 Art 2(2)
    annex_i_text_checked: "consolidated 21 September 2026 or later"
    classification_reviewed: true
    authorisation_needed: "not if the item stays inside the Union"
    reviewed_by: "legal counsel"
  weee:
    treatment_channel: "named in contract"
    producer_financing_checked: true               # Directive 2012/19/EU Art 13
  registers_updated:
    ict_asset_inventory: true                      # DORA Art 8(4), 8(6)
    change_record: "CHG-2027-0007"                 # DORA Art 9(4)(e)
    tenant_register: true
    ledger_target: true
  disposition: "resale to a reseller inside the Union"
  status: open
```

## Appendix A material, Chapter 24 (Choosing hardware)

Long versions of the two artefacts of Chapter 24. Illustrative; every value is an assumption unless a pointer says otherwise.

### A.24.1 AI Decision Record for a hardware choice (as in Chapter 24, with the scores added)

```yaml
# Illustrative AI Decision Record for a hardware choice. Values are assumptions.
record: AIDR-NNNN                 # assigned from the organisation's reserved range
status: proposed                  # proposed | accepted | superseded | withdrawn
as_of: 2026-12-04
title: Serving platform for a live assistant
depth: 3                          # 1 reversible in a quarter, 2 a term or a purchase, 3 a site, grid request or multi-year commitment; set by O2
deciders: [platform architect, workload owner, procurement lead, finance, counsel, independent reviewer]
inputs: {demand_profile: HWD-XX-NNSS, ledger_target: TKL-XX-NNSS, usage_modes: [Mode 1]}
options:
  - {id: O1, class: merchant GPU, sourcing: rented pay-per-use}
  - {id: O2, class: custom ASIC service, sourcing: rented committed}
  - {id: O3, class: merchant GPU, sourcing: colocation}
screens:                          # S1 to S3 pass | fail; S4, S5 open until step 5; S6 a condition
  O1: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O2: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O3: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "liquid-to-air class"}
scoring:
  weights: {ledger_cost: 0.30, latency_fit: 0.25, portability: 0.20, delivery: 0.15, obligations: 0.10}
  weights_fixed_before_scoring: true
  residual_basis: {latency_fit: above S2 threshold, portability: above S5 thresholds, delivery: above S3, obligations: above S6 conditions}
  scores: {O1: [3, 4, 4, 5, 4], O2: [2, 3, 2, 4, 4], O3: [5, 4, 3, 2, 3]}
  rank_first_share: {O1: 0.82, O3: 0.18, O2: 0.00}   # uniform prior; 0.69, 0.31, 0.00 near base; A=O1, B=O2, C=O3
decision: {option: O1, status: provisional, rationale: "first on base weights; S4 and S5 open; rank not robust against O3"}
dissent: [{by: finance, view: "O3 is already cheaper on the 25 per cent list; O1 holds on delivery and portability; trigger 2"}]
assumptions:
  - {id: A1, text: "billable utilisation 0.225, occupancy 0.30, headroom 0.75", grade: E5, owner: workload owner}
  - {id: A2, text: "accounting life 5 years", grade: E5, owner: finance}
  - {id: A3, text: "price of optionality entered as an assumption", grade: E5, owner: finance}
open_items: [time_to_capacity, staff_and_skills, financing_and_residual_value, power_contract, water_heat_retirement]
cost: {euro_per_million_tokens: to_be_measured, basis: contract_price_over_measured_tokens, currency_date: 2026-12-04}
site_power: {route: provider region, envelope_class: "not applicable to O1, liquid-to-air for O3", chip_binding_date: provider}
exit:
  portability_test: {ref: PTS-NN, viable_min: 0.70, equivalent_min: 0.90, cost_ratio_max: 1.25}
  rehearsal_max_hours: 48
  contract: [switching_notice_days, data_return, substitution_right, allocation_change_notice]
obligations_register: ref
review: {date: 2027-06-04, triggers: [new_generation_audited, u_drift_20pct, price_move_20pct, model_change, dated_rule, test_expired]}
```

### A.24.2 Scoring model with robustness check (full script)

```python
import random
CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]      # assumption: base weights, sum 1.0
OPTIONS = {                                   # assumption: ordinal 1 (poor) to 5 (good)
    "A rent merchant GPU": [3, 4, 4, 5, 4],
    "B rent custom ASIC":  [2, 3, 2, 4, 4],
    "C colocate own GPUs": [5, 4, 3, 2, 3],
}
def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))
def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))
def shifted(w, i, new):                       # set weight i, rescale the rest to sum 1
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]
def uniform_prior(rng):                       # prior 1: uniform over all weightings
    g = [rng.gammavariate(1.0, 1.0) for _ in WEIGHTS]
    return [x / sum(g) for x in g]
def near_base_prior(rng):                     # prior 2: each base weight times 0.5 to 2, rescaled
    g = [x * rng.uniform(0.5, 2.0) for x in WEIGHTS]
    return [x / sum(g) for x in g]
print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
for i, x in ((0, 0.34), (0, 0.35), (3, 0.15), (3, 0.10)):   # one weight moved, rest rescaled
    print(CRITERIA[i], x, "->", ranking(shifted(WEIGHTS, i, x))[0])
for name, prior in (("uniform", uniform_prior), ("near base", near_base_prior)):
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(prior(rng))[0]] += 1
    print(name, {k: round(v / n, 2) for k, v in wins.items()})
```

### Appendix A, Chapter 25: sourcing, site and heat arithmetic (illustrative)

The reduced script is in Chapter 25. This long version adds the sensitivities and the heat model; run with `python3`.

```python
import math
FX, WACC, LIFE, PUE, OPS, H = 1.15, 0.08, 5, 1.3, 0.10, 8760
crf = lambda n, r=WACC: r / (1 - (1 + r) ** -n)
FAC = 11433 * crf(14) + 309
KW_LOAD, KW_PROV, CAPEX = 10.437, 14.3, 400e3
GPTOSS, R1 = 90204.7, 56121.3
def own_hour(kwh, fx=FX):
    return (CAPEX / fx * crf(LIFE) / H + KW_PROV * FAC / fx / H + KW_LOAD * PUE * kwh) * (1 + OPS)
# Nordvik
cap_m = GPTOSS * 3600 * 730; u = 2.0e9 / cap_m
for fx in (1.15, 1.0801):
    hosted = (0.60 * 2000 + 0.15 * 30000) / fx
    us = own_hour(0.0728, fx) / (GPTOSS * 3.6e-3) / (hosted / 2000)
    print(f"fx {fx}: hosted all-in {hosted:,.0f}/month, u* {us:.2%}, x{us/u:.1f}, output-only u* {own_hour(0.0728,fx)/(GPTOSS*3.6e-3)/(0.60/fx):.2%}")
for months in (12, 24, 48):
    eur = (0.60 * 2000 + 0.15 * 30000) / FX * months
    print(months, f"EUR {eur:,.0f}", f"SEK {eur*11.236:,.0f}")
# Heat (Chapter 19 method), 1.2 MW IT, PUE 1.5
IT, COP, CAP = 1.2, 4.5, 0.80
Q = IT * CAP * COP / (COP - 1); W = Q / COP
hours = {"winter": 3624, "shoulder": 2928, "summer": 2208}; share = {"winter": .6, "shoulder": .28, "summer": .12}
taken = sum(min(Q, 0.5 * 120 * share[k] * 1000 / hours[k]) * hours[k] / 1000 for k in hours)
capex = 1.14 * Q
for ep in (50, 72.8, 161):
    for hp in (24, 29):
        print(ep, hp, round(taken * hp / 1000 - taken / COP * ep / 1000, 3))
print(Q, W, taken, taken / COP, capex, capex / (taken * 24 / 1000 - taken / COP * 72.8 / 1000))
```

Output (excerpt): hosted all-in 4,957 per month at 1.15 (u* 1.82%, 2.2x) and 5,277 at 1.0801 (u* 1.82%); 12 months EUR 59,478 (SEK 668,298), 24 months EUR 118,957, 48 months EUR 237,913; Q 1.234 MW, W 0.274 MW, 10.81 GWh taken, capex EUR 1.41 million, payback 16.6 years.

#### Round 2 sensitivities (Hansa, German price excluding taxes unless stated)

Hybrid base EUR 154,527; rent EUR 234,137; server price break-even 1.83 times (1.75 including taxes); rent-list factor 0.630 (0.666); reserved committed share 17.1% (15.5%) of EUR 465,575; facility charge doubled EUR 177,723; three-year life EUR 207,166; cost of capital 12% EUR 169,465. At a realised rate of 0.55: rent EUR 425,704 (EUR 0.1064 a claim), one server and cloud EUR 169,853, two servers and cloud EUR 305,649 (EUR 0.0764). At 0.15: four servers, EUR 543,186 owned, hybrid EUR 668,059 (EUR 0.167), rent EUR 0.390 a claim. Gross break-even utilisation 28.5% (30.1%) against a* 26.2% (27.7%) on own-served tokens.
