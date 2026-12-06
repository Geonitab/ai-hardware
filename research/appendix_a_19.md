## Appendix A, Chapter 19: heat-reuse assessment (long versions)

Illustrative. Every input is cited or marked as an assumption. Source numbers refer to the bibliography of Chapter 19 (1901 to 1988). The short record is in Chapter 19; this is the long version, with the seasonal table and the metrics under both boundary choices.

### A.19.1 Heat-reuse assessment record (YAML)

```yaml
record: heat-reuse-assessment
id: example-hra-01              # example identifier, not one of the book's reserved ranges
status: illustrative
as_of: 2026-12-04
owner_role: facility owner
facility:
  it_load_mw: 20.0              # assumption: annual average
  hours_per_year: 8760
  pue_design: 1.2               # assumption; German limit for new data centres, EnEfG 11(2), source 1976
  facility_input_mw: 24.0       # derived: it_load_mw * pue_design
  boundary_note: "heat pump outside the data-centre boundary; sensitivity with it inside"
  liquid_capture_share: 0.80    # assumption; Lenovo middle tier 0.80-0.85 without rear-door exchanger (supply 27-32 C), source 1940
  loop_return_c: 40             # assumption, above the 27-32 C supply of that tier; no verified return temperature
heat_pump:
  supply_c: 70                  # Danish average supply, source 1949
  cop: 4.5                      # assumption; catalogue 4.52 at 70 C from a 30-20 C source, source 1947
  cop_sensitivity: [3.0, 3.7, 4.5]   # 3.0 Stockholm design (1922); 3.7 Finnish annual implied (1945)
  capex_meur_per_mw_heat: 1.14  # 0.95 heat pump plus 0.19 piping, source 1947; excludes connection and exchangers
  life_years: 25                # source 1947
network:
  demand_gwh_per_year: [300, 100]    # assumptions
  acceptance_cap_share: [0.50, 0.30] # assumption: share of period-average demand the network will take
  periods:
    - {name: winter,   days: 151, hours: 3624, demand_share: 0.60}   # November to March
    - {name: shoulder, days: 122, hours: 2928, demand_share: 0.28}   # April, May, September, October
    - {name: summer,   days: 92,  hours: 2208, demand_share: 0.12}   # June to August
  profile_basis: "assumption; no source gives a monthly profile (open issue)"
prices:
  heat_eur_per_mwh: [14.3, 24, 29, 50]   # 24: source 1921 EUR 190,000 per MW at an assumed 8,000 h; 29: same payment at the example's 6,541 equivalent hours; 14.3 and 50: Espoo buy-in range, source 1945
  electricity_eur_per_mwh: [50, 161]   # 2019 and 2022 values of the Finnish model, source 1945
results_300_gwh_cap_50:
  heat_delivered_mw: 20.57
  heat_deliverable_gwh: 180.2
  heat_taken_gwh: 134.6
  share_of_deliverable: 0.747
  heat_pump_electricity_gwh: 29.9
  connection_added_mw: 4.57       # about 19 % of the 24 MW facility input, at winter peak
  source_heat_taken_gwh: 104.7
  facility_electricity_gwh: 210.2   # held by assumption; a cooling-side saving would lower it
  metrics_pump_outside: {pue: 1.20, erf: 0.50, ere: 0.60}
  metrics_pump_inside:  {pue: 1.37, erf: 0.56, ere: 0.60}
  revenue_meur: 3.23
  margin_meur: {at_50: 1.73, at_161: -1.58}
  breakeven_electricity_eur_per_mwh: 108   # at heat price 24; 131 at 29; 64 at 14.3; 225 at 50
  equivalent_hours: 6541
  margin_meur_heat_29: {at_50: 2.41, at_161: -0.91}
  capex_meur: 23.5
  simple_payback_years_at_50: {heat_24: 13.5, heat_29: 9.7}
  overhead_gwh_at_pue_1_2: 35.0     # 4 MW non-IT; pump electricity is 85 % of it
sensitivities:
  summer_share_8_pct_heat_taken_gwh: 128.6
  summer_share_16_pct_heat_taken_gwh: 140.6
  cap_30_pct_heat_taken_gwh: 90.0
  cop_3_7: {electricity_share: 0.27, breakeven_eur_per_mwh: 89}
  margin_meur_at_electricity_50: {heat_14_3: 0.43, heat_24: 1.73, heat_50: 5.23}
results_100_gwh_cap_50:
  heat_taken_gwh: 50.0
  share_of_deliverable: 0.277
  margin_meur_at_50: 0.64
reporting:
  articles: ["Directive (EU) 2023/1791 Article 12", "Delegated Regulation (EU) 2024/1364 Annex II and III"]
  national: ["Lag (2025:570) 3 §, if the facility is in Sweden and at least 500 kW IT"]
  pump_boundary_stated_in_report: true
checks:
  - "ERF and PUE reported with the heat pump boundary stated"
  - "Article 26(7)(d) analysis covers seasonal variation, heat pumps and district heating connection"
  - "Contract term compared with the refresh cycle of the racks (T3)"
  - "Network buying terms obtained in writing (price formula, share accepted, term, connection finance)"
review_trigger:
  - "electricity or heat price moves so that the break-even electricity price is crossed"
  - "rack generation changes loop return temperature by more than 5 K"
  - "network demand profile or acceptance cap changes"
  - "reporting boundary of the heat pump changes"
```

### A.19.2 Script reproducing the worked example (Python)

```python
# Heat-reuse worked example for Chapter 19. Illustrative; all inputs as in A.19.1.
IT, PUE, CAPTURE, COP, HOURS = 20.0, 1.2, 0.80, 4.5, 8760
PERIODS = {"winter": (151, 0.60), "shoulder": (122, 0.28), "summer": (92, 0.12)}
HEAT_EUR, ELEC_EUR, CAPEX_PER_MW = 24.0, (50.0, 161.0), 1.14

fac_mw = IT * PUE                                  # 24.0 MW
fac_gwh, it_gwh = fac_mw * HOURS / 1e3, IT * HOURS / 1e3
src_mw = IT * CAPTURE                              # 16 MW source heat
q_mw = src_mw * COP / (COP - 1)                    # 20.57 MW delivered at 70 C
deliverable_gwh = q_mw * HOURS / 1e3               # 180.2 GWh


def heat_taken(demand_gwh, cap):
    total = 0.0
    for days, share in PERIODS.values():
        h = days * 24
        avg_mw = demand_gwh * share * 1e3 / h
        total += min(q_mw, cap * avg_mw) * h / 1e3
    return total


def heat_taken_shares(demand_gwh, cap, shares):
    return sum(min(q_mw, cap * demand_gwh * sh * 1e3 / (d * 24)) * d * 24 / 1e3
               for (d, _), sh in zip(PERIODS.values(), shares))


for demand, cap in ((300, 0.5), (100, 0.5), (300, 0.3)):
    t = heat_taken(demand, cap)
    w = t / COP
    print(f"demand {demand} GWh cap {cap}: taken {t:.1f} GWh "
          f"({t / deliverable_gwh:.1%}), pump electricity {w:.1f} GWh")
t = heat_taken(300, 0.5)
w, s = t / COP, t - t / COP
print("outside: PUE %.2f ERF %.2f ERE %.2f" % (fac_gwh / it_gwh, s / fac_gwh, (fac_gwh - s) / it_gwh))
e = fac_gwh + w
print("inside:  PUE %.2f ERF %.2f ERE %.2f" % (e / it_gwh, t / e, (e - t) / it_gwh))
for p in ELEC_EUR:
    print(f"electricity {p:.0f}: margin {(t * HEAT_EUR - w * p) / 1e3:.2f} MEUR")
print("break-even electricity", HEAT_EUR * COP, "EUR/MWh; capex", round(CAPEX_PER_MW * q_mw, 1), "MEUR")
print("pump electricity MW", round(q_mw / COP, 2), "share of facility input", round(q_mw / COP / fac_mw, 3))
for shares in ((0.64, 0.28, 0.08), (0.56, 0.28, 0.16)):
    print("shares", shares, "taken", round(heat_taken_shares(300, 0.5, shares), 1), "GWh")
hours = t / q_mw * 1e3
print("equivalent hours", round(hours), "price at 190,000 per MW:", round(190000 / hours, 1), "overhead GWh", round((fac_mw - IT) * HOURS / 1e3, 1), "pump share of overhead", round(w / ((fac_mw - IT) * HOURS / 1e3), 2))
for price in (14.3, 24.0, 29.0, 50.0):
    print(f"heat price {price}: break-even {price * COP:.1f}, margin at 50 {(t * price - w * 50) / 1e3:.2f}, at 161 {(t * price - w * 161) / 1e3:.2f} MEUR, payback at 50 {CAPEX_PER_MW * q_mw / ((t * price - w * 50) / 1e3):.1f} y")
```
