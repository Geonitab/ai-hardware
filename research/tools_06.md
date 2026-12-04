| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Latency-versus-capacity screening section | Count the units of each design whose on-chip memory holds a stated model, compute the decode ceiling, and reject candidates that cannot meet a per-user speed target; record the review point | 6 | `screening` YAML, a section of hardware demand profile HWD-NR-0601 (illustrative); long version in `research/appendix_a_06.md`. Round 3: unchanged; ceilings are bounds on speed, and KV-cache sizing (0.33 MB per token for Llama 3.1 70B at 16 bits) is outside the artefact (`kv_cache_included: false`) |

Round 4: the screening section's decision rule now says ceilings are short-context and the KV cache per user (about 33 GB at 100,000 tokens, dense 70B, 16-bit) is added to memory before counting units.
