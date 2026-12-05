# Review of Chapter 11 (Interconnect), round 2: IT architecture

Scope: `docs/11_interconnect.md`, `research/appendix_a_11.md`, `research/tools_11.md`, `docs/images/diagram_11_interconnect.mmd` and its PNG. The chapter was not edited. Scratch: `/tmp/claude-0/s/091632450505/scratchpad/r2/`. `bookengine` is not installed in this shell, so `validate_diagram_readability`, `check_mermaid_diagrams` and `bookengine test` could not be run; the diagram was checked by hand against the style guide.

## 1. Artefacts (python3 -I; duplicate-key-detecting YAML loader)

| Block | Result |
|---|---|
| Chapter Python helper (25 lines) | Runs: 0.058 / 0.509 s and 0.090 / 0.790 s; ring 20.5 ms, halving-doubling 0.2 ms |
| Chapter YAML `fabric-acceptance` | Parses, no duplicate keys |
| Chapter YAML TKL-NR-1101, TKL-HM-1101 | Parse, no duplicate keys |
| Appendix Python (A.11.1) | Runs: 0.509 s, 0.790 s, bandwidth term 5.64 us at 1 MB, hierarchical 0.69 s |
| Appendix YAML (A.11.2) | **Fails the duplicate-key check: `note` appears twice under `tests.allreduce`** (line 28 of the block) |

**Finding R2-1 (new, medium).** In A.11.2, `tests.allreduce` has two `note:` keys (the NCCL-tests README remark and "in-node results can differ ... one NIC per GPU"). PyYAML and most loaders keep the last silently, so the README instruction is lost from the parsed artefact, and a strict loader rejects the file. Fix: rename to `note_flags` and `note_ceiling`.

`tools_11.md` says 26 lines for the helper; the block is 25 lines (the chapter's closing fence excluded). Minor, update the number.

Residual minor points on the artefact:
- Chapter YAML uses `-b 1M`, the appendix `-b 8`. Both are valid; state one convention or say the appendix sweeps from small sizes on purpose.
- `alltoall` in the chapter YAML has no `command`. Acceptable ("same flags").
- Step 2 says to record the NCCL version and algorithm; the YAML matches (`nccl_version`, `nccl_algo`). Consistent.

## 2. Recomputed numbers

| Item | Recomputed | Status |
|---|---|---|
| Table 11.1: 3 / 0.45; 3.6 / 0.6; 4.2 / 0.6; 900 / 50 | 6.67; 6.0; 7.0; 18.0 | MATCH |
| 800G adapter variant 900 / 100; Rubin 3.6 / 0.45; DeepSeek 160 / 50 | 9; 8; 3.2 | MATCH |
| H100 450 / 50 per direction | 9 | MATCH |
| MI455X 36 x 400 Gbit/s per direction | 1.8 TB/s per direction, 3.6 bidirectional | MATCH |
| Gaudi 3 21 x 200 GbE | 4.2 Tb/s = 525 GB/s per direction | MATCH |
| MI300X 7 x 128; MI355X 7 x 153, 7 x 144 | 896; 1,071; 1,008 GB/s | MATCH |
| Llama 3 weights 405e9 x 2 B | 810 GB, 10.1 x 80 GB ("ten times") | MATCH |
| DeepSeek 20 / 132 SMs | 15.15, printed 15.2 | MATCH |
| Factor n = 8 / 1,024; algbw 481.42 / 1.75; 354.20 / 1.998 | 1.750 / 1.998; 275.1; 177.3 | MATCH |
| t at 16 GB; at 140 GB | 0.058, 0.090 s; 0.509, 0.790 s | MATCH |
| Ratio of times | 1.55 | MATCH |
| Hierarchical 2 x (127/128) x 17.5 / 50 (17.5 = 140 / 8) | 0.695 s, printed 0.69, below 0.79 | MATCH |
| Ring 2 x 1,023 x 10 us; halving-doubling 2 lg 1,024 x 10 us | 20.46 ms; 0.20 ms | MATCH |
| Bandwidth term, 1 MB at 354.2 GB/s, factor 1.998 | 5.64 us | MATCH |
| Ceiling 354.20 / 400; 367.39 / 400; 361.06 / 400 | 88.55 (88.6); 91.85 (91.8); 90.3 per cent | MATCH |
| Default pass 0.80 x 8 x 400 / 8; Microsoft 330 / 400 | 320 GB/s; 82.5 per cent, so 80 is "just below" | MATCH |
| Llama 3: 466 = 47 + 419; 35 + 7; 42 / 419; 49 / 419 | 466; 42; 10.0; 11.7 per cent | MATCH |
| 148 / 419 | 35.3 per cent | MATCH |
| 10 per cent x 10 per cent | about 1 per cent of wall-clock | MATCH |
| 100 - 43; 100 - 38 | 57 to 62 per cent unrealised | MATCH |
| Megatron 163 / 312 | 52.2 per cent | MATCH |
| Fat tree k^3/4, k = 64; 144 x 72; 3,072 x 8 | 65,536; 10,368; 24,576 | MATCH |
| Summary: Vera Rubin 16.12 / 4.14 min, 3.9x for 4x GPUs (ledger C11-C31) | 3.89x, 97.4 per cent | MATCH, but see R2-3 |

Round-1 mismatches (89 to 92 per cent; x16 slot wording) are resolved: the range is now 88.6 to 91.8 with inputs, and the ConnectX-7 row is cut. No MISMATCH remains.

## 3. `fabric-acceptance` against NCCL-tests (curl, NVIDIA/nccl-tests, master)

- README: `all_reduce_perf` is documented with `-b`, `-e`, `-f`, `-g`; the multi-node example is `mpirun -np 64 -N 8 ./build/all_reduce_perf -b 8 -e 8G -f 2 -g 1`. The chapter command has the same shape. MATCH.
- Flags: `-b,--minbytes`, `-e,--maxbytes`, `-f,--stepfactor`, `-g,--ngpus` (per thread), `-n,--iters` (default 20), `-w,--warmup_iters` (default 1), `-c,--check` (default 1) all exist with the meanings the artefact uses. Size suffixes (`M`, `G`) are used in the README examples. MATCH.
- `alltoall_perf`: the README does not list binary names other than `all_reduce_perf`; `src/Makefile` builds `BIN_FILES_LIST := all_reduce all_gather broadcast reduce_scatter reduce alltoall alltoallv ...` as `%_perf`, so `alltoall_perf` is correct. The YAML comment "confirm the binary name in the build" is still sensible; the name is confirmed here. MATCH.
- `doc/PERFORMANCE.md` gives AllReduce 2(n-1)/n and AlltoAll (n-1)/n, as Table 11.3 does. MATCH.
- Caution (minor): in `mpirun -N 8` the `-N` is Open MPI's processes per node, while nccl-tests has its own `-N,--run_cycles`. The README uses the same form, so it is correct, but the chapter could say once that the launcher is Open MPI syntax and that `srun` or another launcher needs its own equivalent.
- `-c 1` is the default; stating it is harmless and the README warns it can be slow at large GPU counts. The 16G message with `-g 1` fits an 80 GB GPU; the chapter's 140 GB case is stated as not runnable there. Consistent.

## 4. Diagram

Source: `flowchart TB`, 8 boxes, no subgraph, classes `geon-primary`, `geon-accent`, `geon-muted`, `geon-highlight`. PNG exists, 1,390 x 870 px (1.60 : 1, below 1.8 : 1 and 1,800 px). Labels at most 5 words and 33 characters. I read the PNG: every label is legible and nothing is clipped. Two rows hold at most two boxes side by side.

Findings:
- **R2-2a (low, rule breach).** The edge label "if domain small" is three words; the guide allows one or two ("edge labels one or two words", "no edge labels unless essential"). The label is essential to proposition 2, so shorten it ("if small") or move it to the caption. The round-1 log said the label was cut; it was shortened, not brought within the limit.
- **R2-2b (medium, asserts what the text does not).** `LO --> MM` ("Limit: routing, flow count" to "Llama 3: 42 of 419 interruptions") draws routing and flow count as the cause of the 42 interruptions. The text says those 42 are switch, cable and NIC faults (availability), that routing and flow count set the tail latency of the fabric (operator comparisons, E4), and that Meta's 42 of 419 and Alibaba's link rates "measure different things". The two are not linked in the text. Fix: connect `SO --> MM` directly ("faults seen") or drop the edge and put the 42 beside `GAP` only.
- **R2-2c (low).** `LU --> GAP` and `MM --> GAP` imply both limits feed the open question; the text says only that the network share of the efficiency gap is not decomposed. Reasonable as "what is open", but the arrow from `LU` ("domain size, medium") to the MFU gap has no support in the text. Acceptable if the edges are read as "bear on", better made dotted.
- Consistent with the text: tensor and expert to scale-up with a dashed fall-back to scale-out (proposition 2 as revised); data and pipeline to scale-out; copper-reach box removed; optics edges removed; "NVLink, ICI" is a subset of the named fabrics, not wrong. The caption (direction convention, limit seen at each tier, open question) matches.
- Style-guide checks not run (`bookengine` absent); the manual count says the diagram should pass.

## 5. Nordvik, Hansa and identifiers

- Nordvik: no data centre, regional shared-services platform and public cloud contract, so the platform operator chooses the accelerator and fabric; heaviest work on a national or EuroHPC allocation; W2 and W3 assistants. All agree with `docs/EXAMPLE_ORGANISATIONS.md`. The round-1 conflict ("the node it buys") is gone.
- Hansa: research cluster for W1 used by actuarial research and Group Quantitative Research; fixed-size inference estate in German colocation; DORA and third-party risk. Agrees. The model-fits-one-domain assumption is labelled illustrative.
- Identifiers: TKL-NR-1101 and TKL-HM-1101 follow TKL-{NR,HM}-NNSS with NN = 11 and SS = 01. They occur once each in the chapter YAML and prose, and in `tools_11.md`; Chapter 10 uses TKL-NR-1001 and TKL-HM-1001. No clash. AIDR ranges 1700 to 1799 are not used in Chapter 11.
- The YAML keys changed from a decision to `fabric_requirement` with `ledger_entry`. This is acceptable: nothing is delegated to a system, so no delegation record, autonomy level or stop path applies. No block contains attack tooling. The failure-injection step is an acceptance test on a delivered, not-yet-accepted cluster, with the owner named in "Roles".

## 6. Round-1 IT-architect findings

| Round 1 | Status |
|---|---|
| A1 PNG missing | RESOLVED (PNG present, 1,390 x 870); readability validator still to be run |
| A2 0.80 in prose | RESOLVED |
| A3 executable artefact | RESOLVED; residuals: `-N` note (minor); appendix duplicate key (R2-1, new) |
| A4 Nordvik | RESOLVED |
| B5 direction convention | RESOLVED |
| B6 89 to 92 | RESOLVED |
| B7 x16 | RESOLVED by cutting |
| B8 uncited inputs | RESOLVED (Table 5 rows removed, 0.45 TB/s described as the page's figure, spares basis a proxy) |
| B9 "upper bound" | RESOLVED (estimate wording, conditions, 140 GB over 80 GB, 16 GB rows) |
| B10 1.55 | RESOLVED |
| B11 proposition 2 | RESOLVED in text, Summary and diagram |
| C1 direction | RESOLVED |
| C2 edge label | PARTLY: shortened to three words, still over the limit (R2-2a) |
| C3 unsupported claims | RESOLVED for copper box, optics edges, Infinity Fabric in text; new edge issue R2-2b |
| C4 caption | RESOLVED |
| D12 Summary | RESOLVED |
| D14 source-ID gaps | Open by decision (engine step). Chapter's list is numbered 1 to 79 and every cited source is listed and every listed source is cited. Run `renumber_sources --check` before merge. |

## 7. Other points found this round

- **R2-3 (low).** The Summary states NVIDIA's "above 97 per cent scaling efficiency from 256 to 1,024 GPUs on Vera Rubin" with no citation; the body mentions only "audited entries of 256 to 1,024 GPUs" in Table 11.2. The ledger (C11-C31, source 1169) supports the figure and the arithmetic (16.12 / 4.14 = 3.89 for 4x). Add the statement and `([1169, NVIDIA, 2026](29_references.md#source-1169))` in the body, or cite it in the Summary. The same applies to "Alibaba's HPN gave 14.9 per cent" and "up to 40 per cent", which are cited in the body but not in the Summary; the Summary may rely on the body for these.
- Table 11.2 row for Vera Rubin says 3 TB/s bidirectional and the ledger says the 1169 blog uses 3.6 TB/s; the chapter already flags the 3 against 3.6 disagreement. No action.

## Summary

All five blocks of the chapter and the appendix Python run; all chapter YAML parses with no duplicate keys. Every recomputed number matches (no MISMATCH). The artefact agrees with the NCCL-tests README and Makefile. Open: R2-1 (duplicate `note` key in the appendix YAML, medium), R2-2b (diagram edge asserting routing causes the 42 interruptions, medium), R2-2a (three-word edge label, low), R2-3 (uncited 97 per cent in the Summary, low), and the engine checks that could not be run here.
