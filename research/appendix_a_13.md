## Chapter 13: Training hardware: longer artefacts

Four scripts back the worked numbers of Chapter 13. Each prints its results, which are reproduced below each script, and each states the grade of its inputs. All results are E5 (estimates or the book's own arithmetic) unless a line says otherwise. They need only the Python standard library, except `notification_check.py`, which needs PyYAML to read a run record (the record is the YAML block of Chapter 13, section "Planning a run in practice"). Keep them under version control next to the run records they check.

### A.13.1 Sizing of a dense run (`training_sizing.py`)

Compute from 6ND, model state at 16 bytes per parameter, accelerator-hours at an assumed MFU, and the pipeline idle fraction. Sources: 1301, 1302, 1303, 1305, 1368.

```python
"""Sizing of a dense training run: compute, memory, time, pipeline bubble.
Grades: formulas E2 (1301, 1302, 1303, 1305); H100 peak E2 as used by the Commission
guidelines (1368); MFU is an ASSUMPTION; every result is E5."""
import math

def compute_flop(params, tokens):            # 6ND (1301, 1302), dense model
    return 6 * params * tokens

def model_state_bytes(params, bytes_per_param=16):   # 2 + 2 + 12 (1303); a recipe, not a law
    return bytes_per_param * params

def accelerator_hours(flop, peak_flops, mfu):
    return flop / (peak_flops * mfu) / 3600

def bubble(stages, microbatches):            # (p - 1) / m (1305)
    return (stages - 1) / microbatches

if __name__ == "__main__":
    N, D = 70e9, 1.4e12                      # Chinchilla-shaped dense model (1302)
    PEAK = 989e12                            # H100 dense BF16, FLOP/s (1368)
    C = compute_flop(N, D)
    print(f"tokens per parameter      : {D / N:.0f}")
    print(f"training compute          : {C:.3g} FLOP")
    print(f"model state (16 B/param)  : {model_state_bytes(N) / 1e12:.2f} TB")
    print(f"min 80 GB devices for state: {math.ceil(model_state_bytes(N) / 80e9)}")
    for mfu in (0.3, 0.4, 0.5):
        h = accelerator_hours(C, PEAK, mfu)
        print(f"MFU {mfu:.1f}: {h:,.0f} H100-hours; "
              f"1,024 GPUs {h / 1024 / 24:.1f} days; 4,096 GPUs {h / 4096 / 24:.1f} days")
    for m in (64, 128, 256):                 # ASSUMPTION: micro-batches per step
        print(f"pipeline bubble p=16, m={m}: {bubble(16, m):.1%}")
```

Output:

```text
tokens per parameter      : 20
training compute          : 5.88e+23 FLOP
model state (16 B/param)  : 1.12 TB
min 80 GB devices for state: 14
MFU 0.3: 550,500 H100-hours; 1,024 GPUs 22.4 days; 4,096 GPUs 5.6 days
MFU 0.4: 412,875 H100-hours; 1,024 GPUs 16.8 days; 4,096 GPUs 4.2 days
MFU 0.5: 330,300 H100-hours; 1,024 GPUs 13.4 days; 4,096 GPUs 3.4 days
pipeline bubble p=16, m=64: 23.4%
pipeline bubble p=16, m=128: 11.7%
pipeline bubble p=16, m=256: 5.9%
```

### A.13.2 Checkpoint size and overhead (`checkpoint_model.py`)

Checkpoint size for 12, 14 and 16 bytes per parameter, write time at three bandwidths, the Llama 3 interruption rate, the Meta cluster failure rate, and the first-order interval model with a 5-minute restart (assumption). Sources: 1303, 1312, 1322.

```python
"""Checkpoint size and first-order checkpoint overhead for a large dense run.
Inputs: 1303 (bytes per parameter), 1312 (failure counts, 54-day window, 16,384 GPUs),
1322 (node failure rate, MTTF projection). The interval rule is the standard
first-order approximation that 1322 attributes to Young and Daly; its derivation was
not read from the primary papers. Assumes exponentially distributed failures. E5."""
import math

def checkpoint_tb(params, bytes_per_param):
    return params * bytes_per_param / 1e12

def overhead(delta_s, mttf_s, restart_s):
    tau = math.sqrt(2 * delta_s * mttf_s)               # optimal interval
    lost = delta_s / tau + tau / (2 * mttf_s)           # write cost + rework
    return tau / 60, lost, restart_s / mttf_s

if __name__ == "__main__":
    P, GPUS = 405e9, 16384
    for b in (12, 14, 16):
        tb = checkpoint_tb(P, b)
        print(f"{b} B/param: {tb:.2f} TB; {tb * 1e6 / GPUS:.0f} MB per GPU if sharded evenly")
    for bw in (2e12, 100e9, 10e9):                      # whole fabric, 100 GB/s, 10 GB/s
        print(f"write at {bw / 1e9:,.0f} GB/s: {checkpoint_tb(P, 12) * 1e12 / bw:.1f} s (12 B/param)")
    per_day = 419 / 54                                  # unexpected interruptions per day (1312)
    print(f"Llama 3 window: {per_day:.1f} per day, one per {24 / per_day:.1f} h, "
          f"one per {GPUS * 54 * 24 / 419:,.0f} GPU-hours")
    node_rate = 6.50 / 1000 * (GPUS / 8)               # RSC-1 node failures per day (1322)
    print(f"RSC-1 rate at {GPUS} GPUs: {node_rate:.1f} per day, MTTF {24 / node_rate:.1f} h")
    cases = {"M=1.8 h, write 300 s": (300, 1.8 * 3600), "M=2.5 h, write 10 s": (10, 2.5 * 3600),
             "M=3.1 h, write 300 s": (300, 24 / per_day * 3600),
             "M=3.1 h, write 60 s": (60, 24 / per_day * 3600),
             "M=3.1 h, write 10 s": (10, 24 / per_day * 3600)}
    for name, (d, m) in cases.items():
        tau, lost, rest = overhead(d, m, 300)           # ASSUMPTION: 5-minute restart
        print(f"{name}: interval {tau:.0f} min, lost {lost:.1%} + restart {rest:.1%}, "
              f"effective {1 - lost - rest:.2f}")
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
M=1.8 h, write 300 s: interval 33 min, lost 30.4% + restart 4.6%, effective 0.65
M=2.5 h, write 10 s: interval 7 min, lost 4.7% + restart 3.3%, effective 0.92
M=3.1 h, write 300 s: interval 43 min, lost 23.2% + restart 2.7%, effective 0.74
M=3.1 h, write 60 s: interval 19 min, lost 10.4% + restart 2.7%, effective 0.87
M=3.1 h, write 10 s: interval 8 min, lost 4.2% + restart 2.7%, effective 0.93
```

### A.13.3 Energy bracket and the training token ledger (`energy_full.py`)

The MLPerf Training Llama 3.1 405B rows at 512 accelerators (E1), the time ratios, the energy of the slice at stated boundaries (E3 inputs, E5 results), and the full-run bracket and token ledger for Llama 3.1 405B from Meta's model card (E4 inputs). Sources: 1312, 1335, 1342, 1355, 1356, 1359.

```python
"""Appendix A, Chapter 13: MLPerf Training Llama 3.1 405B at 512 accelerators, time and
energy brackets, and the training token ledger for the full Llama 3.1 405B run.
Time E1 (source 1335, retrieved 2026-12-04); power E3 (1355, 1356, 1359) and one E1
measured anchor from a different run (1335, v4.0 GPT-3); full-run inputs E4 (1312, 1342).
Everything computed here is E5. Energy is before facility overhead (no PUE)."""

N = 512
RUNS = [  # (round, accelerator, submitter, minutes)
    ("v5.0", "H100", "NVIDIA", 269.12), ("v5.1", "H200", "Nebius", 237.61),
    ("v5.0", "GB200", "NVIDIA", 121.76), ("v5.0", "GB200", "CoreWeave", 121.09),
    ("v5.1", "GB200", "NVIDIA", 84.94), ("v5.1", "GB300", "NVIDIA", 64.61),
    ("v6.0", "GB300", "NVIDIA", 58.34)]

print("minutes to target, 512 accelerators (E1)")
for rnd, acc, who, m in RUNS:
    print(f"  {rnd} {acc:6s} {who:10s} {m:7.2f} min  = {N * m / 60:7.0f} accelerator-hours")

t = {(r, a, w): m for r, a, w, m in RUNS}
print("ratios of time (derived)")
print(f"  H100 v5.0 / GB200 v5.0        {t[('v5.0','H100','NVIDIA')] / t[('v5.0','GB200','NVIDIA')]:.2f}")
print(f"  GB200 v5.0 -> v5.1 reduction  {1 - t[('v5.1','GB200','NVIDIA')] / t[('v5.0','GB200','NVIDIA')]:.1%}")
print(f"  H200 v5.1 / GB200 v5.1        {t[('v5.1','H200','Nebius')] / t[('v5.1','GB200','NVIDIA')]:.2f}")
print(f"  H200 v5.1 / GB300 v5.1        {t[('v5.1','H200','Nebius')] / t[('v5.1','GB300','NVIDIA')]:.2f}")
print(f"  GB300 v5.1 -> v6.0 reduction  {1 - t[('v6.0','GB300','NVIDIA')] / t[('v5.1','GB300','NVIDIA')]:.1%}")
print(f"  H100 v5.0 / GB300 v6.0 (mixes silicon, software, precision)  "
      f"{t[('v5.0','H100','NVIDIA')] / t[('v6.0','GB300','NVIDIA')]:.2f}")

KW = {"H100 TDP": 0.700, "DGX H100 node max": 10.2 / 8, "H100 measured (other run)": 0.973,
      "GB200 rack nominal": 120 / 72, "GB200 8 whole racks": 8 * 120 / N}
print("energy of the 512-accelerator slice, kWh (E5)")
for label, kw in KW.items():
    mins = 269.12 if label.startswith("H100") or label.startswith("DGX") else 121.76
    print(f"  {label:27s} {kw:6.3f} kW/acc  {N * kw:7.1f} kW  {N * kw * mins / 60:7.0f} kWh")

# full run, Meta model card (1342) and paper (1312)
GPU_HOURS, TOKENS, FLOP = 30.84e6, 15.6e12, 3.8e25
print("full Llama 3.1 405B run, before facility overhead")
for label, kw in [("GPU TDP", 0.700), ("measured H100 anchor", 0.973), ("DGX H100 node max", 1.275)]:
    gwh = GPU_HOURS * kw / 1e6
    print(f"  {label:22s} {gwh:5.1f} GWh  {gwh * 3.6e12 / TOKENS:5.2f} J per trained token")
print(f"  trained tokens per second per GPU: {TOKENS / (GPU_HOURS * 3600):.0f}")
print(f"  average FLOP/s per GPU: {FLOP / (GPU_HOURS * 3600) / 1e12:.0f} TFLOP/s (Table 4: 380 to 430)")
print(f"  slice share of full-run GPU hours: {N * 269.12 / 60 / GPU_HOURS:.4%}")
```

Output:

```text
minutes to target, 512 accelerators (E1)
  v5.0 H100   NVIDIA      269.12 min  =    2296 accelerator-hours
  v5.1 H200   Nebius      237.61 min  =    2028 accelerator-hours
  v5.0 GB200  NVIDIA      121.76 min  =    1039 accelerator-hours
  v5.0 GB200  CoreWeave   121.09 min  =    1033 accelerator-hours
  v5.1 GB200  NVIDIA       84.94 min  =     725 accelerator-hours
  v5.1 GB300  NVIDIA       64.61 min  =     551 accelerator-hours
  v6.0 GB300  NVIDIA       58.34 min  =     498 accelerator-hours
ratios of time (derived)
  H100 v5.0 / GB200 v5.0        2.21
  GB200 v5.0 -> v5.1 reduction  30.2%
  H200 v5.1 / GB200 v5.1        2.80
  H200 v5.1 / GB300 v5.1        3.68
  GB300 v5.1 -> v6.0 reduction  9.7%
  H100 v5.0 / GB300 v6.0 (mixes silicon, software, precision)  4.61
energy of the 512-accelerator slice, kWh (E5)
  H100 TDP                     0.700 kW/acc    358.4 kW     1608 kWh
  DGX H100 node max            1.275 kW/acc    652.8 kW     2928 kWh
  H100 measured (other run)    0.973 kW/acc    498.2 kW     2234 kWh
  GB200 rack nominal           1.667 kW/acc    853.3 kW     1732 kWh
  GB200 8 whole racks          1.875 kW/acc    960.0 kW     1948 kWh
full Llama 3.1 405B run, before facility overhead
  GPU TDP                 21.6 GWh   4.98 J per trained token
  measured H100 anchor    30.0 GWh   6.92 J per trained token
  DGX H100 node max       39.3 GWh   9.07 J per trained token
  trained tokens per second per GPU: 141
  average FLOP/s per GPU: 342 TFLOP/s (Table 4: 380 to 430)
  slice share of full-run GPU hours: 0.0074%
```

### A.13.4 Compute plan and notification check (`notification_check.py`)

Recomputes the architecture-based and hardware-based estimates of a run record, applies the thresholds of Article 51(2) and the Commission's guidelines (indicative criterion, 30% margin, modification fraction) and names the allocation mode. A planning aid, not legal advice; the role question (provider of a general-purpose AI model) stays with the compliance lead. Sources: 1367, 1368, 1380 to 1382, 1387, 1389. Run it as `python3 -I notification_check.py HWD-NR-1301.yaml`.

```python
"""Check a planned run against the AI Act compute thresholds and size the allocation.
Reads a run record (YAML as in Chapter 13) or uses the built-in cases. Sources: AI Act
Article 51(2) (1367); Commission guidelines C(2025) 7719, paras 30-31, 59-61, 116-130 (1368);
AI Factories access modes (1380 to 1382). A planning aid, not legal advice. E5."""
import sys
import yaml

PEAK = {"A100": 312e12, "H100": 989e12, "GH200": 990e12}   # dense BF16 FLOP/s (1387, 1368, 1389)
INDICATIVE, PRESUMPTION, MARGIN = 1e23, 1e25, 0.30

def architecture_based(params, tokens):
    return 6 * params * tokens

def hardware_based(gpu_hours, chip, mfu):
    return gpu_hours * 3600 * PEAK[chip] * mfu

def classify(flop, modification_of=None):
    """modification_of: None, or the original model's compute (0 if unknown)."""
    if modification_of is not None:
        base = modification_of or INDICATIVE              # unknown original: fall back on 1e23
        limit = base / 3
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

def evaluate(name, params, tokens, chip, gpu_hours, mfu, modification_of=None):
    a, h = architecture_based(params, tokens), hardware_based(gpu_hours, chip, mfu)
    agree = abs(h - a) / max(a, h) <= MARGIN
    verdict, limit = classify(max(a, h), modification_of)
    print(f"{name}: arch {a:.2e}, hardware {h:.2e}, methods agree within 30%: {agree}")
    print(f"  {verdict} (limit {limit:.2e}); allocation: {allocation(gpu_hours)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        r = yaml.safe_load(open(sys.argv[1]))["run"]
        evaluate(r["purpose"], r["parameters"], r["tokens"], "H100", r["gpu_hours_planned"], r["mfu_planned"], 0)
    evaluate("fine-tune 7B on 2B tokens", 7e9, 2e9, "H100", 64, 0.4, modification_of=0)
    evaluate("Chinchilla-shaped 70B on 1.4T", 70e9, 1.4e12, "H100", 4.2e5, 0.4)
    evaluate("Llama 3 405B shaped", 405e9, 15.6e12, "H100", 30.84e6, 0.35)
    evaluate("planned near 8e24 (in the band)", 100e9, 13.3e12, "H100", 5.7e6, 0.4)
```

Output with the record `HWD-NR-1301` of Chapter 13 as the argument:

```text
fine-tune an existing small language model (W1 Train, small): arch 8.40e+19, hardware 9.11e+19, methods agree within 30%: True
  modification below one third of original (limit 3.33e+22); allocation: Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity
fine-tune 7B on 2B tokens: arch 8.40e+19, hardware 9.11e+19, methods agree within 30%: True
  modification below one third of original (limit 3.33e+22); allocation: Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity
Chinchilla-shaped 70B on 1.4T: arch 5.88e+23, hardware 5.98e+23, methods agree within 30%: True
  above the indicative general-purpose criterion (1e23) (limit 1.00e+23); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
Llama 3 405B shaped: arch 3.79e+25, hardware 3.84e+25, methods agree within 30%: True
  above the Article 51(2) presumption: notify within two weeks (limit 1.00e+25); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
planned near 8e24 (in the band): arch 7.98e+24, hardware 8.12e+24, methods agree within 30%: True
  within the 30% band below 1e25: treat as potentially above (limit 7.69e+24); allocation: Large Scale (more than 50,000 GPU hours; 3, 6 or 12 months; peer reviewed)
```

### A.13.5 Run record (`HWD-NR-1301.yaml`)

The record of the chapter, illustrative, with every figure an assumption of the book.

```yaml
# HWD-NR-1301: planned training run, compute plan and notification check.
# ILLUSTRATIVE (Nordvik Region). Every figure is an assumption of the chapter.
id: HWD-NR-1301
status: illustrative
run:
  purpose: fine-tune an existing small language model (W1 Train, small)
  parameters: 7.0e+9          # assumption
  tokens: 2.0e+9              # assumption
  accelerator: H100-80GB
  gpu_hours_planned: 64      # assumption: 8 GPUs for 8 hours
  mfu_planned: 0.40          # assumption; Llama 3 reports 0.38 to 0.43 (1312)
estimates:                   # FLOP, cumulative training compute
  architecture_based: 8.4e+19   # 6 x parameters x tokens (1368, para 127 to 130)
  hardware_based: 9.1e+19       # GPU hours x 3600 x 9.89e14 x 0.40 (1368, para 123 to 126)
  margin_accepted: 0.30        # guidelines: overall error margin of 30% (1368)
  methods_agree: true          # |9.1e+19 - 8.4e+19| / 8.4e+19 = 0.083 < 0.30
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (1368)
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
  mode: none                    # 64 GPU hours is below the Fast Lane scale of 50,000
  note: local or rented GPUs; no EuroHPC allocation needed
review:
  owner: AI Act compliance lead      # role, not a person
  re_estimate_when: [parameters change, tokens change, gpu_hours_planned grows by 25%]
  next_review: 2027-03-31
```
