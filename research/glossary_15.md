**Per-accelerator throughput** — system tokens per second divided by the number of accelerators in the system under test; the book's derived metric, which MLCommons says must not be presented as an official MLPerf metric (Chapter 15).

**Best per cell** — the selection rule of the audited series in Chapter 15: for each accelerator family, round and scenario the single best Available closed-division submission, a maximum and not a typical result (Chapter 15).

**Offline, Server and Interactive scenarios** — the MLPerf Inference scenarios used in Chapter 15: Offline has no latency limit, Server reports the highest Poisson arrival rate that meets the time-to-first-token and time-per-output-token limits, and Interactive applies tighter limits (Chapter 15).

**Available, Preview and RDI** — the MLPerf submission categories: Available hardware can be rented or bought, Preview hardware must become available within a stated period, and RDI results meet neither requirement; the audited series uses Available only (Chapter 15).

**Wall power** — the AC power of the whole system under test, host, accelerators, memory and fans included, measured during the performance run; cooling plant and storage are outside it (Chapter 15).

**Provisioned power per token** — the inverse of a tokens-per-second-per-megawatt figure that is normalised by thermal design power and scaled for facility overhead; a quantity of provisioning, not of metered energy (Chapter 15).

**Utilisation (served share)** — the share of the audited Server rate of an accelerator that is actually served, the variable that sets the derived cost per million tokens; it is not model FLOPs utilisation (Chapter 15).

**Derived cost per million tokens** — the book's estimate of euro per million output tokens from an accelerator-hour price, audited throughput, utilisation and stated assumptions; an E5 figure that is neither a price nor a reported cost (Chapter 15).

**List price** — the price a provider publishes for a hosted model or an accelerator-hour, before negotiation, caching, batch discounts or commitment; it is not the provider's cost (Chapter 15).

**Cheapest at threshold** — the series of Epoch AI and a16z that follows the cheapest listed model reaching a fixed benchmark score at each date, so the model changes between dates; it is not the price history of a named model (Chapter 15).

**Tokens per task** — the number of tokens, reasoning tokens included, that a defined unit of work consumes; the ledger line that Chapter 15 adds beside euro per million tokens (Chapter 15).
