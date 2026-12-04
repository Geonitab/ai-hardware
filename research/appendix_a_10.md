# Appendix A fragment, Chapter 10 (Numerical formats, quantisation and sparsity)

## A.10.1 Batch-1 decode ceiling: the long version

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


def decode_ceiling(weight_bits, bandwidth_tbs, capacity_gb, context=0, kv_bits=16, **m):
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
                cells.append("not sized (no native rate)")
                continue
            r = decode_ceiling(bits, bw, cap, **MODEL)
            cells.append("does not fit" if r is None else f"{r['tok_s']:.1f} ({r['spare_gb']:.1f})")
        rows.append((fmt, bits, MODEL["params"] * bits / 8 / 1e9, cells))
    return rows


def context_cases():
    cap, bw = GPUS["H200"]
    rows = []
    for ctx in (8192, 32768, 131072):
        row = [ctx]
        for kv_bits in (16, 8):
            r = decode_ceiling(8.0, bw, cap, context=ctx, kv_bits=kv_bits, **MODEL)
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
    assert round(decode_ceiling(8, 3.35, 80, **MODEL)["tok_s"], 1) == 47.9
    assert round(decode_ceiling(4.5, 8.0, 180, **MODEL)["tok_s"], 1) == 203.2
    assert context_cases()[2] == [131072, 42.9, 42.5, 21.5, 52.5]
    assert round(f, 2) == 0.54
```

## A.10.2 Precision record: the long version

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

## A.10.3 The decision rule of the practical guide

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

## A.10.4 Inputs behind the ratios of Table 10.2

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
