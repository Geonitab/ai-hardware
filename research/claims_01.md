# Claims ledger, Chapter 1 (Introduction)

Chapter 1 states the question and the thesis and restates a few dated findings of later chapters as motivation. Each row points to the line of the earlier chapter that holds the finding, with the source numbers that chapter gives on that line, the grade and the limitation. The definitions of the red-thread concepts are the book's own and sit in `research/WRITING_PLAN.md` section 0.1. The rows on earlier volumes are series references, which support conclusions of the series and never an external fact. State as of 2026-12-05.

| ID | Claim in Chapter 1 | Where the finding is | Sources given there | Grade | Limitation |
|---|---|---|---|---|---|
| C01-01 | Typical rack densities 7.8 to 11 kW in a 2026 survey | docs/16_power_and_cooling.md:21 | 1602 | E5 | Self-selected respondents |
| C01-02 | GB200 NVL72 specified at about 120 kW; Vera Rubin NVL72 up to 227 kW (MaxP profile) | docs/16_power_and_cooling.md:23 | 1603, 1609, 1610, 1612, 1697, 1698, 1699 | E3 | Vendor specification; profile not defined in datasheet |
| C01-03 | Vendors state an annual rhythm of system generations (statement of intent) | docs/17_establishing_a_data_centre.md:38 | 1784 | E4 | Stated at GTC March 2025; not a delivery record |
| C01-04 | Svk phases sum to about 4.5 to 7.5 years where a new transmission station is needed | docs/17_establishing_a_data_centre.md:56 | 1709 | E4, E5 | Operator-stated; summed by the book |
| C01-05 | Svk announced on 2026-12-03 no notices for loads of 50 MW or more until 2027-06-30 | docs/17_establishing_a_data_centre.md:54 | 1704 | E4 | Operator notice |
| C01-06 | Rules for large loads are being rewritten in Norway, Denmark and other countries examined | docs/17_establishing_a_data_centre.md:83 | none on the line | E4, E5 | Instruments differ in kind and status |
| C01-07 | AI Environment: Chapters 5 and 6 footprint of a model and a use; Chapter 10 rebound; Chapter 18 data centres in Europe | docs/02_foundations.md:208 | 14, 273 | Series | Series reference, not external evidence |
| C01-08 | AI Environment Chapter 10: per-unit figures falling while totals rose, consistent with rebound not demonstrating it | docs/15_generations_of_tokens.md:319 | 14 | Series | As the book describes it in Chapter 15 |
| C01-09 | AI Export Control Chapters 4, 6, 8, 14: compute elsewhere, what is controlled, services and remote access, Europe's own controls | docs/20_supply_chain_and_geopolitics.md:17 | 15 | Series | Chapter numbers per the verified map of WRITING_PLAN section 6 |
| C01-10 | In the T3 first wording chips were replaced in quarters; the ledger of Chapter 17 holds no source for that | docs/17_establishing_a_data_centre.md:143 | 1790 | E5 | Absence in evidence base |
| C01-11 | Two comparators for the replacement cycle: vendor cadence about a year, buyer accounting life about six years in one filing | docs/17_establishing_a_data_centre.md:143 | 1790 | E4 | One filing (CoreWeave); cadence is intent |
| C01-12 | Loss rate of a cluster is an operating loss within L1 and L2, not a layer | docs/23_operating_securing_and_retiring.md:3 | none on the line | E4 | Training clusters of 1,000 to 16,000 GPUs |
| C01-13 | Prefill and decode bind different layers on the same chip | docs/14_inference_hardware.md:29 | none on the line | E2 | GPU and TPU systems |
| C01-14 | Unit of delivery moved from a board of eight GPUs to a rack of seventy-two | docs/04_gpus.md:7 | none on the line | E3 | Vendor specification |
| C01-15 | Binding constraint defined in Chapter 2 as the layer with the lowest attainable rate at a stated operating point | docs/02_foundations.md:458 | none on the line | E5 | Book's definition |
| C01-16 | The one audited benchmark series covers one model | docs/15_generations_of_tokens.md:455 | none on the line | E1 | Series may end (MLPerf Endpoints) |
| C01-17 | Chapter 7: 'edge' and Chapter 8: assessment of approaches beyond digital silicon by readiness (scope statements) | docs/08_beyond_digital_silicon.md:7 | none on the line | E5 | Scope |
