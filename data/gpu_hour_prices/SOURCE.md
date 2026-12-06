# data/gpu_hour_prices: cloud accelerator-hour list prices, rental indices, electricity price, depreciation lives

Source numbers: the `source_id` values are the canonical numbers of `docs/29_references.md`. The researchers' provisional keys were converted on 2026-12-06 by matching each source's address (key to address from `research/claims_15.md` and `research/bibliography_15.md`; table in `research/final_report_G6.md`). `unlisted:<address>` marks a source that is in no bibliography entry yet: the OVHcloud public-cloud price page (https://www.ovhcloud.com/en/public-cloud/prices/, three rows) and the Azure Learn size pages that gave the accelerator counts (addresses not recorded in the ledger). The Google TPU pricing page is in the bibliography twice (214 and 1155, same address); 214 is used, and `renumber_sources` should merge them.

Retrieved 2026-12-04. Claims ledger: the C15E rows of `research/claims_15.md`.

## Files

| File | Content |
|---|---|
| `tidy.csv` | Provider list prices and rental indices. Columns: provider, instance, accelerator, accelerators, region, price_per_hour_usd_or_eur, currency, pricing_model, date, source_id, grade, notes. |
| `electricity_eurostat_nrg_pc_205.csv` | Eurostat non-household electricity prices, Sweden, Germany, EU-27, bands IE, IF, IG, 2025-S1 to 2026-S1. |
| `depreciation_lives.csv` | Useful life of servers and network equipment in the latest 10-K of Alphabet, Microsoft, Amazon and Meta. |

## How to read `tidy.csv`

- `price_per_hour_usd_or_eur` is the price **per instance-hour** (or per chip-hour for Cloud TPU and for the neocloud and index rows, where `accelerators` is 1). Divide by `accelerators` for a per-accelerator hour. The `notes` column gives the per-accelerator figure for the AWS rows.
- `currency` is the currency of the source. Nothing is converted by the researcher; the two EUR rows per Azure SKU are Microsoft's own EUR list (API `currencyCode=EUR`).
- `date` is the effective start date where the source gives one (Azure, AWS price file); otherwise the retrieval date, 2026-12-04, because the page is undated.
- `pricing_model`: on_demand; capacity_block (AWS fixed-term reservation paid in advance); committed_1y, committed_3y (Google committed-use discount and TPU commitments); reserved_Ny_* (AWS Reserved Instances, Azure reservations); dws_flex_start, dws_calendar_mode (Google Dynamic Workload Scheduler); pay_as_you_go (Azure); index_* (E5 indices).
- Derived values (AWS partial-upfront effective rates, Azure reservation hourly equivalents) are labelled "derived" in `notes` with the arithmetic. Azure reservation rows rest on reading the API's `retailPrice` for type Reservation as a **term total**; confirm before use.
- Not included: spot and preemptible prices (variable), Windows images, operating-system fees, networking and storage, taxes. A list price is a price to a customer, not the provider's cost, and not a negotiated price.

## Per value: source, grade, place in source

| Rows | Source | Grade | Place in source |
|---|---|---|---|
| AWS Capacity Blocks: p5, p5e, p5en, p6-b200, p6-b300, GB200 UltraServer | 234 | E3 | Page "Amazon EC2 Capacity Blocks for ML: Reservation Prices", tables P5, P5e, P5en, P6-B200, P6-B300, P6e |
| AWS on-demand and Reserved Instances | 797 | E3 | JSON offer file, `products[sku].attributes` (instanceType, location, operatingSystem=Linux, tenancy=Shared, preInstalledSw=NA, capacitystatus=Used) joined to `terms` (OnDemand, Reserved) |
| Google GPU machines | 1154 | E3 | Table "GPU-accelerated machines pricing": rows a3-highgpu-8g, a3-megagpu-8g, a3-ultragpu-8g, a4-highgpu-8g |
| Google Cloud TPU | 214 | E3 | Table "Regional pricing": rows Ironwood, Trillium, v5e, v5p |
| Azure ND SKUs | 1153 | E3 | API `https://prices.azure.com/api/retail/prices`, filters serviceName=Virtual Machines, armSkuName and armRegionName, priceType Consumption or Reservation |
| Azure accelerator counts | unlisted (Azure Learn size pages, addresses not recorded) | E3 | "Accelerators" tab of each Azure Learn size page |
| Nebius | 798 | E3 | Table "NVIDIA GPU Instances" |
| OVHcloud | unlisted:ovhcloud.com/en/public-cloud/prices | E3 | Table "GPU Instances", France (Gravelines) |
| Silicon Data index | 800 | E5 | Latest-value box and daily table, 2026-11-05 to 2026-12-04 |
| SemiAnalysis composite index | 801 | E5 | "Detailed Pricing History" table (flattened text) |
| SemiAnalysis one-year contract index | 802 | E5 | Article text, article dated 2026-04-02 |
| Electricity (Eurostat) | 803 | E2 | Table nrg_pc_205, siec E7000, unit KWH, currency EUR, bands MWH_GE150000, MWH70000-149999, MWH20000-69999 |
| Depreciation: Alphabet | 141 | E2 | 10-K 2025, Note 1 (XBRL page R11) |
| Depreciation: Microsoft | 142 | E2 | 10-K FY2026, Note 1 (XBRL page R11) |
| Depreciation: Amazon | 1298 | E2 | 10-K 2025, Property and Equipment table (XBRL page R26) |
| Depreciation: Meta | 1297 | E2 | 10-K 2025, Critical Accounting Estimates |

## Region and comparability notes

- European regions with a published price: AWS Stockholm (eu-north-1; Capacity Blocks and price file), London; Google TPU in Amsterdam, Belgium and London; Azure Sweden Central, Germany West Central; OVHcloud Gravelines. The Google GPU table did not state its region.
- Hardware generations are not like for like. H100, H200, B200, GB200 and MI300X instances differ in memory, interconnect and networking. The price per accelerator-hour does not give price per token; that needs throughput at a stated model, precision, context and latency (Chapter 15, ledger).
- Rental indices (E5) and list prices (E3) measure different things: indices are market rents, mostly of neoclouds; list prices are hyperscaler catalogue prices.

## Electricity file

Bands: IE 20,000 to 69,999 MWh a year; IF 70,000 to 149,999; IG 150,000 and over. Tax levels: X_TAX excluding taxes and levies; X_VAT excluding VAT and other recoverable taxes and levies. The dataset status is provisional, updated 2026-10-19; latest period 2026-S1. Values are invoiced average prices for the band in the country, not offers to a new site.
