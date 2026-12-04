# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [21x-nn] = row of the evidence record research/claims_21.md; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
FX, WACC, LIFE, PUE, OPS = 1.15, 0.08, 5, 1.3, 0.10   # all A: USD/EUR, cost of capital, life (y), PUE, ops uplift
KWH = 0.0728                  # EUR/kWh, Sweden band IF excl. taxes, H2 2025 [21H-26]; Germany incl. taxes 0.1869
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)          # capital recovery factor
FAC = 11433 * crf(14) + 309   # USD per kW-year: facility capex [21H-10], 14 y [21H-12], opex ex energy [21H-11]
PROV = 14.3 / 10.437          # provisioned kW per loaded kW: DGX B200 max [21K-17] / measured wall [21K-14]
HW = {"H200": (250e3, 7.0), "B200": (400e3, 10.437)}   # USD per 8-GPU server, kW at load
# H200: A = H100 server [21H-18]; kW = 8 x 700 W [21K-16] x 1.25 (A). B200: A = 1.6 x H100 [21H-18]; kW [21K-14]
RENT = {"H200": (5.40, 3.76), "B200": (8.50, 7.64)}    # USD per GPU-h: on-demand list [21G-22] (E3), Silicon Data index [21G-25] (E5)
ANCHORS = [("Llama2-70B  H200 fp8 Nebius", "H200", 34029.4),  # MLPerf Server tokens/s per 8-GPU system [21K-03]
           ("Llama2-70B  B200 fp4 NVIDIA", "B200", 99123.0),  # [21K-04]; power is a Lenovo run [21K-14]
           ("Llama3.1-405B B200 NVIDIA", "B200", 1240.42),    # [21K-08]
           ("gpt-oss-120b B200 CoreWeave", "B200", 90204.7)]  # [21K-10]

def own_hour(hw):             # EUR per server-hour, paid whether used or not
    capex, kw = HW[hw]
    cap = capex / FX * crf(LIFE) / 8760
    fac = kw * PROV * FAC / FX / 8760
    return (cap + fac + kw * PUE * KWH) * (1 + OPS)

print("EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds); b = headroom of a pay-per-use renter (A)")
print("pay-per-use = R/(b*M), paid only for hours with load; u* = b * own/h / R/h; committed = R/(u*M), paid every hour, same u as own")
print(f"{'anchor':28}{'own/h':>6} | own u=30/60/90 | pay-per-use b=1.0 (u*) | pay-per-use b=0.8 (u*) | committed u=30/60/90")
for name, hw, tps in ANCHORS:
    mt, h = tps * 3.6e-3, own_hour(hw)            # million tokens per hour at u = 1
    r = 8 * RENT[hw][0] / FX                      # EUR per hour, on-demand list for 8 GPUs
    pu = [f"{r / (b * mt):.3g} ({b * h / r:.0%})" for b in (1.0, 0.8)]
    own = [h / (u * mt) for u in (.3, .6, .9)]
    res = [8 * RENT[hw][1] / FX / (u * mt) for u in (.3, .6, .9)]
    print(f"{name:28}{h:6.2f} | " + "/".join(f"{x:.3g}" for x in own) + f" | {pu[0]:>22} | {pu[1]:>22} | " + "/".join(f"{x:.3g}" for x in res))
print("Index rent / own cost = %.1f (B200), %.1f (H200) at any u (E5 index, not a contract); u* does not depend on the anchor." % tuple(
    8 * RENT[k][1] / FX / own_hour(k) for k in ("B200", "H200")))
