# Appendix A: Chapter 3, growth rates, ridge points and the claim-dating record

## A.1 Growth rates, doubling times, compounded factors and ridge points

The script holds its inputs in one YAML block, with the evidence grade of each input in a comment, and prints the arithmetic of Chapter 3 plus the compounded ten-year factors (the factors are not in the chapter). The multiply-accumulate (MAC) convention is two operations per MAC, as in the 92 TOPS of the first TPU and in Chapter 2; the TPU paper's own ridge point of about 1,350 counts a MAC as one. It needs PyYAML and runs under `python3 -I appendix_a_03_growth.py`.

```python
"""Appendix A, Chapter 3: growth rates, doubling times, compounded factors and ridge points.
Inputs are in INPUTS (grade in the comment); outputs are the book's arithmetic (E5)."""
from datetime import date
from math import log2
import yaml

INPUTS = yaml.safe_load("""
eras:                  # Hennessy and Patterson 2019, Figure 6, single-thread SPECint (E2)
  RISC:            {rate: 0.52, printed_years: 1.5}
  multicore:       {rate: 0.23, printed_years: 3.5}
  Amdahl:          {rate: 0.12, printed_years: 6}
  end of the line: {rate: 0.03, printed_years: 20}
epoch_factor_per_year: {notable models 2010 to 2024: 4.1, frontier models since 2020: 5.0}   # E5
ho_halving_months: {abstract: 8, body median: 8.4, ci low: 5, ci high: 14}   # preprint, E5 estimate
chips:                 # dense peak (TFLOPS or TOPS) and memory bandwidth (GB/s); E3 specifications
  TPU v1 (8-bit): {peak: 92, bw: 34}                    # source 332, MAC counted as two operations
  V100 (FP16 tensor): {peak: 125, bw: 900}              # source 329
  A100 (FP16 dense): {peak: 312, bw: 1555}              # source 337
  H100 SXM (BF16 dense, Chapter 2): {peak: 989.5, bw: 3350}
  B200 (BF16 dense, Chapter 2): {peak: 2250, bw: 8000}
  MI300X (BF16 dense, Chapter 2): {peak: 1307.4, bw: 5300}
  MI355X (BF16 dense, Chapter 2): {peak: 2516.6, bw: 8000}
flop:                  # E5 estimates in the papers
  transformer_big: 2.3e+19
  gpt3: 3.14e+23
  threshold: 1.0e+25    # AI Act Article 51(2)
tokens_billions: {gpt3_tokens: 300, gpt3_params: 175, chinchilla_tokens: 1400, chinchilla_params: 70}
nvidia_data_center_usd_million: {fy2022: 10613, fy2023: 15005, fy2024: 47525, fy2025: 115186, fy2026: 193737}
nvidia_fy2025_split_usd_million: {compute_fy2024: 38950, compute_fy2025: 102196, net_fy2024: 8575, net_fy2025: 12990}
fiscal: {fy2023_start: 2022-01-31, q3_fy2027_end: 2026-10-25}
""")


def doubling_years(rate):
    return 1 / log2(1 + rate)


def factor_per_year(months):
    return 2 ** (12 / months)


for name, e in INPUTS["eras"].items():
    r, p = e["rate"], e["printed_years"]
    print(f"{name:16s} implied doubling {doubling_years(r):5.1f} y, printed {p} y, "
          f"printed doubling implies {100 * (2 ** (1 / p) - 1):.1f}% a year, ten-year factor {(1 + r) ** 10:.1f}")
for name, f in INPUTS["epoch_factor_per_year"].items():
    print(f"{name}: doubling every {12 / log2(f):.1f} months")
for name, m in INPUTS["ho_halving_months"].items():
    print(f"halving every {m} months ({name}) = {factor_per_year(m):.2f}x less compute per year")

ridge = {}
for name, c in INPUTS["chips"].items():
    ridge[name] = c["peak"] * 1000 / c["bw"]       # TFLOPS x 1e12 / (GB/s x 1e9)
    print(f"{name:34s} ridge point {ridge[name]:6.0f} operations per byte")
tpu = INPUTS["chips"]["TPU v1 (8-bit)"]
print("TPU v1 with a MAC counted as one operation: %.0f" % (tpu["peak"] * 500 / tpu["bw"]))
v, a = INPUTS["chips"]["V100 (FP16 tensor)"], INPUTS["chips"]["A100 (FP16 dense)"]
print("V100 to A100: peak x%.2f, bandwidth x%.2f, ridge +%.0f%%"
      % (a["peak"] / v["peak"], a["bw"] / v["bw"], 100 * (ridge["A100 (FP16 dense)"] / ridge["V100 (FP16 tensor)"] - 1)))
print("A100 to H100 ridge +%.0f%%; H100 to B200 %+.0f%%; MI300X to MI355X %+.0f%%" % (
    100 * (ridge["H100 SXM (BF16 dense, Chapter 2)"] / ridge["A100 (FP16 dense)"] - 1),
    100 * (ridge["B200 (BF16 dense, Chapter 2)"] / ridge["H100 SXM (BF16 dense, Chapter 2)"] - 1),
    100 * (ridge["MI355X (BF16 dense, Chapter 2)"] / ridge["MI300X (BF16 dense, Chapter 2)"] - 1)))

f, t = INPUTS["flop"], INPUTS["tokens_billions"]
print("GPT-3 / Transformer %.0f; threshold / GPT-3 %.1f; tokens per parameter %.1f and %.1f" % (
    f["gpt3"] / f["transformer_big"], f["threshold"] / f["gpt3"],
    t["gpt3_tokens"] / t["gpt3_params"], t["chinchilla_tokens"] / t["chinchilla_params"]))
d = INPUTS["nvidia_data_center_usd_million"]
k = list(d)
print("revenue factors:", [round(d[b] / d[a_], 1) for a_, b in zip(k, k[1:])], "FY2026 / FY2023: %.1f" % (d["fy2026"] / d["fy2023"]))
s = INPUTS["nvidia_fy2025_split_usd_million"]
print("FY2025 Compute x%.1f, Networking x%.1f" % (s["compute_fy2025"] / s["compute_fy2024"], s["net_fy2025"] / s["net_fy2024"]))
span = INPUTS["fiscal"]["q3_fy2027_end"] - INPUTS["fiscal"]["fy2023_start"]
print("fiscal 2023 start to Q3 FY2027 end: %d days (at most 4 years 9 months)" % span.days)
```

## A.2 A fuller claim-dating record

The record extends the one in Chapter 3 with the other two status statements used in the chapter's register (the A100 and Ironwood), so that one file shows the three kinds of status: a vendor statement of shipping, a vendor statement of general availability with a preview, and an unaudited release that rests on a filing's earlier expectation.

```yaml
# Claim-dating records, kept with the decision they support (illustrative; dates and sources as in Chapter 3)
as_of: 2026-12-04
grade_rule: "E4 vendor status statements; E3 announcements and datasheets; E2 company filings; no E1 exists for a status claim"
owner: "architect (role)"
verified_by: "second reviewer (role)"
source_opened: true
verified_on: 2026-12-04
recheck_by: 2027-03-04      # earlier of 90 days and any purchase decision (the book's default)
records:
  - claim: "Vera Rubin NVL72 has begun shipping"
    subject: {vendor: NVIDIA, generation: "Vera Rubin", product: "Vera Rubin NVL72", scope: rack, precision: "not applicable (rack-level claim)"}
    sources:
      - {id: 375, type: vendor earnings release, published: 2026-11-17, grade: E4}
      - {id: 373, type: annual report on Form 10-K, published: 2026-02-25, grade: E2}
    dates:
      announced:
        value: "Rubin platform unveiled in fiscal 2026 (27 January 2025 to 25 January 2026); rack-level announcement not found"
        stated_by: "NVIDIA, 10-K (source 373)"
      first_shipped:
        value: "fiscal Q3 2027 (27 July to 25 October 2026)"
        stated_by: "NVIDIA, earnings release (source 375)"
      generally_available:
        value: "not found"
        vendor_reported: "Oracle Cloud Infrastructure and Google Cloud A5X instances, source 375"
        region: "not stated"
        stated_by: "NVIDIA, earnings release (source 375), vendor-reported"
    future_statements:
      - text: "Production shipments in the second half of fiscal 2027"
        label: expected
        stated_by: "NVIDIA, 10-K (source 373)"
        note: "Met inside the stated window (27 July 2026 to 31 January 2027, derived from the fiscal calendar) by the shipping statement above"
    decision_use: "Not evidence of availability for a delivery date; the contract states one"
  - claim: "A100 is shipping"
    subject: {vendor: NVIDIA, generation: "Ampere", product: "A100", scope: GPU, precision: "FP16 or BF16 dense peak 312 TFLOPS (specification, source 337)"}
    sources:
      - {id: 338, type: vendor press release, published: 2020-05-14, grade: E4}
      - {id: 337, type: white paper, published: "2020", grade: E3}
    dates:
      announced: {value: "not found in the sources used", stated_by: "not applicable"}
      first_shipped: {value: "2020-05-14, 'in full production and shipping to customers worldwide'", stated_by: "NVIDIA, press release (source 338)"}
      generally_available: {value: "not found; date of general availability to customers not verified", region: "not stated", stated_by: "not applicable"}
    decision_use: "Vendor statement only; check delivery in the contract"
  - claim: "Ironwood (TPU7x) is generally available"
    subject: {vendor: Google, generation: "Ironwood (seventh generation)", product: "TPU7x", scope: "Cloud TPU", precision: "not applicable"}
    sources:
      - {id: 379, type: vendor release notes, published: 2026-03-31, grade: E4}
    dates:
      announced: {value: "not found in the sources used", stated_by: "not applicable"}
      preview: {value: "2025-11-24, 'TPU7x is available in Preview'", stated_by: "Google, release notes (source 379)"}
      first_shipped: {value: "not found", stated_by: "not applicable"}
      generally_available: {value: "2026-03-31, 'TPU7x is generally available (GA)'", region: "not stated", stated_by: "Google, release notes (source 379)"}
    decision_use: "A preview is not availability; regional availability to be confirmed with the provider"
```
