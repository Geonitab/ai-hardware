## Chapter 13: Training hardware: longer artefacts

Revised 2026-12-04 (round 2). Five scripts and one record back the worked numbers of Chapter 13. Each prints its results, which are reproduced below it, and each states the grade of its inputs. All results are E5 (estimates or the book's own arithmetic) unless a line says otherwise. They need only the Python standard library, except `notification_check.py`, which needs PyYAML to read a run record, and `epoch_count.py`, which reads Epoch's CSV files. Keep them under version control next to the run records they check. The integrators copy this section into `docs/28_appendix_a_code_examples.md` as section A.13; the chapter points to sections A.13.1 to A.13.6.

### A.13.1 Sizing of a dense run (`training_sizing.py`)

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

### A.13.2 Checkpoint size and overhead (`checkpoint_model.py`)

Checkpoint size for 12, 14 and 16 bytes per parameter, write time at three bandwidths, the Llama 3 interruption rate, the Meta cluster failure rate, and the first-order and exact interval models with a 5-minute restart (assumption), and the longest blocking write that keeps effective time at 0.90 at restart times of 0 to 15 minutes (about 33 s at 5 minutes, 14.5 s at 10). Sources: 1303, 1312, 1322.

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
    for r_min in (0, 2, 5, 10, 15):                     # longest write keeping effective time >= 0.90 (Llama 3 rate)
        ok = [d / 10 for d in range(1, 1200)
              if max(exact(t, d / 10, m_llama, r_min * 60) for t in range(10, 20000, 5)) >= 0.90]
        print(f"restart {r_min:2d} min: longest write keeping effective time at 0.90: {max(ok, default=0):.1f} s")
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
restart  0 min: longest write keeping effective time at 0.90: 59.6 s
restart  2 min: longest write keeping effective time at 0.90: 48.2 s
restart  5 min: longest write keeping effective time at 0.90: 33.3 s
restart 10 min: longest write keeping effective time at 0.90: 14.5 s
restart 15 min: longest write keeping effective time at 0.90: 3.3 s
M=1.8 h, write 300 s: first order 33 min, 0.65; exact best 30 min, 0.69
M=2.5 h, write 10 s: first order 7 min, 0.92; exact best 7 min, 0.92
M=3.1 h, write 300 s: first order 43 min, 0.74; exact best 40 min, 0.76
M=3.1 h, write 60 s: first order 19 min, 0.87; exact best 19 min, 0.88
M=3.1 h, write 30 s: first order 14 min, 0.90; exact best 13 min, 0.90
M=3.1 h, write 10 s: first order 8 min, 0.93; exact best 8 min, 0.93
```

### A.13.3 Energy at stated boundaries and the ledger pre-view (`energy_full.py`)

The MLPerf Training Llama 3.1 405B rows at 512 accelerators (E1, vendor-run), the time ratios and the software factor, the energy of the slice at stated boundaries (E3 inputs, E5 results, including the v5.1 GB200 row of 1,208 kWh), the full-run bracket and a pre-view of the training ledger terms for Llama 3.1 405B from Meta's model card (E4 inputs; Chapter 15 owns the record), and the Patterson cross-check with its PUE basis. Sources: 1312, 1323, 1335, 1342, 1356, 1359, 1392.

```python
"""Appendix A, Chapter 13: MLPerf Training Llama 3.1 405B at 512 accelerators, time and
energy at stated boundaries, and a pre-view of the training ledger terms (Chapter 15 owns
the record). Time derived from E1 (source 1335, retrieved 2026-12-04); power E3 (1356,
1359, 1392) and one E1 measurement of another benchmark result (1335, v4.0 GPT-3); full-run inputs E4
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

KW = {"H100 node maximum": 10.2 / 8, "H100 measured, other slice": 0.973, "H100 board TDP": 0.700,
      "GB200 rack provisioned": 125 / 72, "GB200 rack nominal": 120 / 72, "GB200 rack limited": 90 / 72}
MIN = {"H100": h100, "GB200 v5.0": gb, "GB200 v5.1": gb51}
def kwh(label, run):
    return N * KW[label] * MIN[run] / 60
print("energy of the 512-accelerator slice, kWh (E5)")
for label in KW:
    run = "H100" if label.startswith("H100") else "GB200 v5.0"
    print(f"  {label:26s} {KW[label]:6.3f} kW/acc {N * KW[label]:7.1f} kW {kwh(label, run):6.0f} kWh")
print(f"  GB200 v5.1 rack nominal (newer software) {kwh('GB200 rack nominal', 'GB200 v5.1'):.0f} kWh")
for a, b in [("H100 node maximum", "GB200 rack provisioned"), ("H100 measured, other slice", "GB200 rack nominal")]:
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
  H100 measured, other slice  0.973 kW/acc   498.2 kW   2234 kWh
  H100 board TDP              0.700 kW/acc   358.4 kW   1608 kWh
  GB200 rack provisioned      1.736 kW/acc   888.9 kW   1804 kWh
  GB200 rack nominal          1.667 kW/acc   853.3 kW   1732 kWh
  GB200 rack limited          1.250 kW/acc   640.0 kW   1299 kWh
  GB200 v5.1 rack nominal (newer software) 1208 kWh
  ratio H100 node maximum / GB200 rack provisioned: 1.62
  ratio H100 measured, other slice / GB200 rack nominal: 1.29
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

### A.13.4 Compute plan and notification check (`notification_check.py`)

Recomputes the architecture-based and hardware-based estimates of a run record, applies the thresholds of Article 51(2) and the Commission's guidelines (indicative criterion, 30% margin, modification fraction) and names the allocation mode. The guidelines state 6PD for dense models with P the total number of parameters (paragraph 129) and contain no treatment of a mixture of experts, so a sparse model is computed on both readings (activated and total parameters). A planning aid, not legal advice; the role question (provider of a general-purpose AI model) stays with the compliance lead. Sources: 1367, 1368, 1380 to 1382, 1387, 1389. Both modification fallbacks are applied when the original's compute is unknown: one third of 10^23 and, if the base model has systemic risk, one third of 10^25. The script also checks that the record carries the role decision, site and energy fields. Run it as `python3 -I notification_check.py HWD-NR-1301.yaml`.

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

def classify(flop, modification_of=None, original_systemic=False):
    """modification_of: None, or the original model's compute (0 if unknown). If unknown, the
    fallback is one third of 1e25 for a base model with systemic risk, else one third of 1e23."""
    if modification_of is not None:
        limit = (modification_of or (PRESUMPTION if original_systemic else INDICATIVE)) / 3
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

def evaluate(name, params, tokens, chip, gpu_hours, mfu, modification_of=None, active=None,
             original_systemic=False):
    a = architecture_based(params, tokens, active)
    h = hardware_based(gpu_hours, chip, mfu)
    readings = a if isinstance(a, tuple) else (a,)
    base = readings[0]
    agree = abs(h - base) / base <= MARGIN                   # divided by the architecture value
    verdict, limit = classify(max(max(readings), h), modification_of, original_systemic)
    print(f"{name}: arch {' / '.join(f'{x:.2e}' for x in readings)}, hardware {h:.2e}, "
          f"methods agree within 30%: {agree} ({abs(h - base) / base:.3f})")
    print(f"  {verdict} (limit {limit:.2e}); allocation: {allocation(gpu_hours)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        rec = yaml.safe_load(open(sys.argv[1]))
        r = rec["run"]
        for systemic in (False, True):                       # both fallbacks for an unknown original
            evaluate(r["purpose"] + (" [base model with systemic risk]" if systemic else ""),
                     r["parameters"], r["tokens"], "H100", r["gpu_hours_planned"], r["mfu_planned"], 0,
                     original_systemic=systemic)
        missing = [k for k in ("role", "site", "energy") if k not in rec]
        print("role decision, site and energy fields present:", not missing, missing)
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
fine-tune an existing small dense language model (W1 Train, small) [base model with systemic risk]: arch 8.40e+19, hardware 9.11e+19, methods agree within 30%: True (0.085)
  modification below one third of original (limit 3.33e+24); allocation: Fast Lane (up to 50,000 GPU hours, up to 3 months) or local capacity
role decision, site and energy fields present: True []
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

### A.13.5 Run record (`HWD-NR-1301.yaml`)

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
  methods_agree: true          # 0.083 on the rounded figures (the script prints 0.085), divided by the architecture value
  excluded: [evaluation, red-teaming, reward models, activation recomputation]
thresholds:                    # FLOP
  indicative_general_purpose_model: 1.0e+23    # guidelines (1368); indicative, not a duty threshold
  systemic_risk_presumption: 1.0e+25           # AI Act Article 51(2) (1367)
  action_band_lower: 7.7e+24                   # book default: 1e25 / 1.3
  modification_fraction_of_original: 0.3333   # guidelines (1368)
  modification_fallback_if_original_unknown: 3.3e+22
  modification_fallback_if_original_systemic_risk: 3.3e+24
result:
  ratio_to_indicative_criterion: 0.0008       # 8.4e+19 / 1e23
  ratio_to_modification_fallback: 0.0025      # 8.4e+19 / 3.3e+22
  notification_needed: false
  basis: compute far below every threshold; roles and duties go to Chapter 22
role:
  provider_role_decision: not_a_provider   # signed by the AI Act compliance lead (step 1); assumption
site:
  where_run_executes: rented GPUs in a Union data centre   # assumption
  in_union: true
energy:
  estimate_mwh: 0.045          # 64 GPU-hours x 0.70 kW board rating; GPU only, no PUE (E5)
allocation:
  mode: local_or_fast_lane      # 64 GPU hours is far below the Fast Lane limit of 50,000
  note: local or rented GPUs; no Large Scale allocation needed
review:
  owner: AI Act compliance lead      # role, not a person
  re_estimate_when: [parameters change, tokens change, gpu_hours_planned grows by 25%]
  next_review: 2027-03-31
```

### A.13.6 Epoch model count (`epoch_count.py`)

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
