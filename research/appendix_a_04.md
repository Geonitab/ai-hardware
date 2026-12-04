## Appendix A: Chapter 4, ridge points, decode bounds and generation steps

The long version of the artefact of Chapter 4, section 4. It extends the 26-line version in the chapter with FP16 ridge points, four model sizes, the ratios between consecutive parts of one line and power per GPU by boundary. Inputs are vendor peak specifications (E3), per GPU, dense, as of 2026-12-04, one top SKU per generation (the Blackwell FP16 is the rack figure divided by 72, so that FP16 and FP8 describe the same SKU); every output is derived arithmetic (E5). The Rubin FP16 and FP8 rows are footnoted dense on the vendor page and the Rubin FP8 row is the page's training row for FP8 and FP6; the Rubin FP8 to FP16 ratio of 4.4 and the MI455X's 4.0 are 2.0 on Hopper, Blackwell, the MI300X and the MI355X, and the chapter reports both. The AMD rows are read from AMD's ROCm documentation (MI300X: source 499; MI355X: source 498) and, for the MI455X, from AMD's product page (source 433: FP16 5 PFLOPS, FP8 20.1 PFLOPS taken as dense because the page marks no sparse FP8 figure, 23.3 TB/s, 432 GB); the MI325X is omitted, its compute being the MI300X's. Run with `python3 -I appendix_ch04.py`.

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
    Gpu("B200 top SKU", 2025, 2500.0, 5000.0, 8.0, 192, "415,413", "top SKU throughout; FP16 2,500 = GB200 NVL72 FP16 360 PFLOPS sparse / 2 / 72 (derived), matching FP8 720 / 2 / 72 = 5,000"),
    Gpu("B300 top SKU", 2025, 2500.0, 5000.0, 8.0, 288, "415,416", "top SKU; FP16 2,500 = GB300 NVL72 360 / 2 / 72 (derived); FP8 unchanged from B200"),
    Gpu("Rubin page", 2026, 4000.0, 17500.0, 19.2, 288, "419", "FP16 and FP8 rows footnoted dense on the page; HBM 19.2 TB/s"),
    Gpu("Rubin blog", 2026, 4000.0, 17500.0, 22.0, 288, "420", "as above with the 22 TB/s of the markdown copy and blog"),
    Gpu("MI250X", 2021, 383.0, None, 3.2, 128, "430,474", "383 as stated by the LUMI blog and the AMD page; 3.2 TB/s from the page"),
    Gpu("MI300X", 2023, 1307.4, 2614.9, 5.3, 192, "499", "ROCm table, dense"),
    Gpu("MI355X", 2025, 2500.0, 5000.0, 8.0, 288, "498", "ROCm table, dense, rounded to 2.5 and 5.0 PFLOPS"),
    Gpu("MI455X", 2026, 5000.0, 20100.0, 23.3, 432, "433", "AMD page; FP8 has no sparse marker, taken as dense; 23.3 TB/s, the brochure's 19.6 is a 2025 projection"),
    # MI325X omitted: compute as the MI300X (256 GB, 6 TB/s, source 429).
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
    pairs = [("H100 SXM", "H200 SXM"), ("H200 SXM", "B200 top SKU"), ("MI300X", "MI355X"),
             ("B200 top SKU", "B300 top SKU"), ("B300 top SKU", "Rubin page"), ("MI355X", "MI455X")]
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
