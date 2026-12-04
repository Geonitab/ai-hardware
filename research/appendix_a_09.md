## Appendix A: Chapter 9, memory budget model (long version)

The chapter shows a short budget (under 60 lines) for one model and one node. This long version holds three public models and one counterfactual, three context lengths and a script that recomputes the table. Every input is a specification or a marked assumption; the output is an estimate (E5) at peak bandwidth and is not a measurement. Source numbers in the comments refer to the Sources of Chapter 9. Keep both files under version control and rerun the script when a model, a node or an assumption changes. The script needs PyYAML.

### Budget file (`memory_budget.yaml`)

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

### Script (`memory_budget.py`)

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

### Output on 2026-12-04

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
