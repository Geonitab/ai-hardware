# Tools, Chapter 23

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Metrics definition for the token ledger in operation | Map each ledger term to a metric, a defining source, a boundary and a maturity status, so that joules per token and goodput are never reported without their definition | 23 | YAML `metrics_definition` in the chapter (49 lines); long version in `research/appendix_a_23.md` |
| Practical guide: operate the ledger and retire a rack | Fourteen steps from definitions and collection through patching, isolation and confidential-computing decision to sanitisation, export check and register updates, with adjustable defaults and a definition of done | 23 | Numbered steps in the chapter; interruption log fields and tenant register described in the steps |
| Four-part test for confidential computing on accelerators | Four conditions (adversary, platform and mode, overhead within a buyer-set threshold, verifier with an exit path) ending in a recorded decision, verifier and exit path | 23 | Numbered rule in the section "Conclusions: one test for confidential computing on accelerators"; recorded as an AI Decision Record of the organisation's range |
| Isolation ladder and tenant register | Choose the sharing rung by tenant trust and record the reason | 23 | Table in the chapter; tenant register fields in `research/appendix_a_23.md` |
| Retirement record (illustrative, own format `RDR-HM-2301`) | Record per component the persistent state, the sanitisation method, who verified it, the export check and the DORA register updates | 23 | YAML `retirement_record` in the chapter (30 lines); long version in `research/appendix_a_23.md` |
