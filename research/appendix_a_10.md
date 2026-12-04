# Appendix A fragment, Chapter 10 (Numerical formats, quantisation and sparsity)

## A.10.1 Batch-1 decode ceiling: the long version

Reproduces Tables 10.3 and 10.4 of Chapter 10. Inputs are vendor peak bandwidths and capacities (decimal units); every input is cited in the chapter or marked there as an assumption. The checks at the end fail if the chapter's figures drift.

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


def table_10_4():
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
    for row in table_10_4():
        print(row)
    c, f = measured_fraction()
    print(f"8B FP8 ceiling {c:.0f} tok/s, measured fraction {f:.2f}")
    assert round(ceiling(8, 3.35, 80, **MODEL)["tok_s"], 1) == 47.9
    assert round(ceiling(4.5, 8.0, 180, **MODEL)["tok_s"], 1) == 203.2
    assert table_10_4()[2] == [131072, 42.9, 42.5, 21.5, 52.5]
    assert round(f, 2) == 0.54
```

## A.10.2 Precision record: the long version

A complete `precision-record` with the fields the short version in the chapter leaves out: per-slice sizes, tolerances by slice, the sampling settings, the sign-off and the declaration reference. Values are illustrative; identifiers follow the book's reserved formats.

```yaml
precision_record:
  ledger_entry: TKL-NR-1001
  as_of: 2026-12-04
  owner: model-owner
  validator: validation-function
  approvers: [service-owner, compliance-officer]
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
    activations: {format: fp8_e4m3, scale: dynamic_per_token, scale_upper_bound: "<stated if used>"}
    kv_cache:    {format: fp8_e4m3, effective_bits: 8.0}
    kept_higher: [embeddings, output_head, attention_scores, normalisation]
    sparsity: {pattern: none, peak_convention: dense}
  calibration:
    data: "<set name and hash>"
    method: "<named method and version>"
    excluded_from_test: true
  tests:
    workload_set: {name: "<held-out set>", items: 1000, sha256: "<hash>", source: "<traffic or tasks>"}
    slices:
      - {name: language_primary, items: 300}
      - {name: language_secondary, items: 200}
      - {name: long_context_max, items: 200, context_tokens: "<longest served>"}
      - {name: hard_task_class, items: 200}
      - {name: declared_accuracy_metric, items: 200}
    measures: [score_per_slice, flip_rate, score_spread_over_repeats, reward_distribution_check]
    sampling: {temperature: "<as deployed>", top_p: "<as deployed>"}
    repeats: 3
  tolerance:
    fixed_on: "<date, before the first run>"
    score_delta_max: 0.01
    slice_score_delta_max: {default: 0.03, hard_task_class: 0.05}
    flip_rate_max: 0.05
  results_ref: "<path in version control>"
  retest_on: [driver, kernel, inference_engine, model, calibration, precision, hardware_generation]
  retest_interval_months: 6
  decision: {status: pending, date: null, signed_by: [validation-function, model-owner]}
  declared_in_instructions_for_use: {article: "15(3)", metrics_ref: "<where the declared metrics are>"}
```
