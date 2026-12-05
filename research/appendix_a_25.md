## Appendix A, Chapter 25: sourcing, site and heat arithmetic (illustrative)

The reduced script is in Chapter 25. This long version adds the sensitivities and the heat model; run with `python3`.

```python
import math
FX, WACC, LIFE, PUE, OPS, H = 1.15, 0.08, 5, 1.3, 0.10, 8760
crf = lambda n, r=WACC: r / (1 - (1 + r) ** -n)
FAC = 11433 * crf(14) + 309
KW_LOAD, KW_PROV, CAPEX = 10.437, 14.3, 400e3
GPTOSS, R1 = 90204.7, 56121.3
def own_hour(kwh, fx=FX):
    return (CAPEX / fx * crf(LIFE) / H + KW_PROV * FAC / fx / H + KW_LOAD * PUE * kwh) * (1 + OPS)
# Nordvik
cap_m = GPTOSS * 3600 * 730; u = 2.0e9 / cap_m
for fx in (1.15, 1.0801):
    hosted = (0.60 * 2000 + 0.15 * 30000) / fx
    us = own_hour(0.0728, fx) / (GPTOSS * 3.6e-3) / (hosted / 2000)
    print(f"fx {fx}: hosted all-in {hosted:,.0f}/month, u* {us:.2%}, x{us/u:.1f}, output-only u* {own_hour(0.0728,fx)/(GPTOSS*3.6e-3)/(0.60/fx):.2%}")
for months in (12, 24, 48):
    eur = (0.60 * 2000 + 0.15 * 30000) / FX * months
    print(months, f"EUR {eur:,.0f}", f"SEK {eur*11.236:,.0f}")
# Heat (Chapter 19 method), 1.2 MW IT, PUE 1.5
IT, COP, CAP = 1.2, 4.5, 0.80
Q = IT * CAP * COP / (COP - 1); W = Q / COP
hours = {"winter": 3624, "shoulder": 2928, "summer": 2208}; share = {"winter": .6, "shoulder": .28, "summer": .12}
taken = sum(min(Q, 0.5 * 120 * share[k] * 1000 / hours[k]) * hours[k] / 1000 for k in hours)
capex = 1.14 * Q
for ep in (50, 72.8, 161):
    for hp in (24, 29):
        print(ep, hp, round(taken * hp / 1000 - taken / COP * ep / 1000, 3))
print(Q, W, taken, taken / COP, capex, capex / (taken * 24 / 1000 - taken / COP * 72.8 / 1000))
```

Output (excerpt): hosted all-in 4,957 per month at 1.15 (u* 1.82%, 2.2x) and 5,277 at 1.0801 (u* 1.82%); 12 months EUR 59,478 (SEK 668,298), 24 months EUR 118,957, 48 months EUR 237,913; Q 1.234 MW, W 0.274 MW, 10.81 GWh taken, capex EUR 1.41 million, payback 16.6 years.

### Round 2 sensitivities (Hansa, German price excluding taxes unless stated)

Hybrid base EUR 154,527; rent EUR 234,137; server price break-even 1.83 times (1.75 including taxes); rent-list factor 0.630 (0.666); reserved committed share 17.1% (15.5%) of EUR 465,575; facility charge doubled EUR 177,723; three-year life EUR 207,166; cost of capital 12% EUR 169,465. At a realised rate of 0.55: rent EUR 425,704 (EUR 0.1064 a claim), one server and cloud EUR 169,853, two servers and cloud EUR 305,649 (EUR 0.0764). At 0.15: four servers, EUR 543,186 owned, hybrid EUR 668,059 (EUR 0.167), rent EUR 0.390 a claim. Gross break-even utilisation 28.5% (30.1%) against a* 26.2% (27.7%) on own-served tokens.
