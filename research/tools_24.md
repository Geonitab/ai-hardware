# Tools, Chapter 24

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Practical guide: running the method for a hardware decision | Nine steps from demand profile to record, with roles, defaults and a definition of done | 24 | AI Decision Record (yaml in the chapter, full form in Appendix A, A.24.1) |
| Fit screens S1 to S6 | Ordered pass or fail screens (capacity, tier, availability, evidence, portability, envelope) applied before any score | 24 | `screens` block of the record; Table 24.1 |
| Scoring model with robustness check | Weighted sum, one-at-a-time weight shift and share of random weightings in which each option is first | 24 | Python script in the chapter, full form in Appendix A, A.24.2; `research/_work24/score_model.py` |
| Review triggers | Six default triggers and a review date no later than one generation after the record | 24 | `review` block of the record |
