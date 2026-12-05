# Appendix A: Chapter 2, roofline script and claim card

Longer versions of the artefacts of Chapter 2. Every number is identical to the chapter; the grades are E3 for the specification inputs and E5 for every result. The script was run with `python3 -I` (requires PyYAML).

## Roofline, KV-cache and decode-bound script (`chapter02_roofline.py`)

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

## Claim card, long form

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
