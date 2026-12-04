## Appendix A fragment: Chapter 6, latency-versus-capacity screening (section of hardware demand profile HWD-NR-0601)

Illustrative. Inputs are cited specifications (source numbers in the chapter); every derived value is E5. Run with Python 3 and PyYAML; the script prints the units needed and the decode ceiling for each candidate and checks them against a target.

```yaml
screening:
  profile: HWD-NR-0601
  as_of: 2026-12-04
  workload: {class: "W3 Decode", model_parameters: 70000000000, bytes_per_weight: 1, kv_cache_included: false}
  target: {tokens_per_second_per_user: 20}   # assumption, set in the profile
  candidates:
    - {name: hbm_gpu_h100_sxm,  memory_gb_per_unit: 80,    bandwidth_gb_s_per_unit: 3350,     source: 677}
    - {name: wafer_scale_wse3,  memory_gb_per_unit: 44,    bandwidth_gb_s_per_unit: 21000000, source: 601}
    - {name: hbm_gpu_mi355x,    memory_gb_per_unit: 288,   bandwidth_gb_s_per_unit: 8000,     source: 651}
    - {name: sram_rack_lpx,     memory_gb_per_unit: 128,   bandwidth_gb_s_per_unit: 38400000, source: 624}   # 16 trays x 2.4 PB/s (tray table); rack table states 40 PB/s; upper bound, attention sits on GPUs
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
rec = yaml.safe_load(open(sys.argv[1]))["screening"]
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

Round 3 note: the YAML and script are unchanged. `kv_cache_included: false` means every unit count is a minimum for weights only; for a dense 70B model at 100,000 tokens of context a 16-bit KV cache adds about 33 GB per user (Chapter 6, counter-position; 6Z-09), so a screening at long context must add units. A ceiling above the target is an upper bound on speed.

Round 4 note: the chapter YAML gained one decision-rule line (ceilings are short-context; add the KV cache per user, about 33 GB at 100,000 tokens for a dense 70B model at 16 bits, to the memory before counting units) and the `sram_rack_lpx` comment now reads that attention on GPUs adds time to every token, so the ceiling is an upper bound on the system. The YAML and script here are otherwise unchanged. A long-context intensity check, for the batch argument (6Z-15):

```python
w, kv = 140e9, 2*80*8*128*2*1e5            # weight bytes; cache bytes per user (16-bit)
wo, ao = 2*70e9, 2*2*64*128*1e5*80          # weight ops; attention ops per user per step
for b in (1, 5, 100):
    print(b, round(wo*b/(w+kv*b), 2), round((wo+ao)*b/(w+kv*b), 2))   # weights only; with attention
```

