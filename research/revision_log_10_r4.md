# Revision log, Chapter 10, round 4 (2026-12-04)

Inputs: review_10_r4_factcheck.md (4 mismatches), review_10_r4_critic.md (6 cosmetic), review_10_r4_itarch.md (minor).

## Fact-check
1. Kernel gains "below two": P5 text, Answer in brief, proposition 5, Summary and the kernel paragraph now say 1.3 to 1.7 is at the FP8 and NVFP4 floors and name the exception, 2:4 INT8 on the H100 at 2.39 (weights, kernel) and 2.03 (activations with preprocessing). New ledger row C10-I01 quotes the Table 11 cells as reported by the fact-check, marked "from fact-check report 2026-12-04", not independently read by the writer.
2. C10-H01 corrected: 62.9 is the Table 1 plain MXFP4 32B average (BF16 74.8, loss 11.8; 14B MXFP4 56.5, loss 15.0); "verify" request dropped; blank line before the row removed. The chapter still uses only the FlatQuant losses and 71.9 against 74.8.
3. Wanda antecedent: "on that GPU" now "on the A6000".
4. Derived 632 kept in the chapter; new ledger row C10-I02 records 79 x 8 = 632, 315 x 8 = 2,520 against 2,517, 2,517 / 671 = 3.75, with inputs C10-A46 and C10-B31. Proposition map updated.

## Critic and IT architect
- Summary: dropped the "Chapters 9 and 15" pointer; "open as to its falsifier" now "open: no test that could refute it was run".
- Naming: appendix function renamed decode_ceiling, appendix string aligned to "not sized (no native rate)", tools_10.md updated; both appendix Python blocks re-run without error.
- INT4 against MXFP4 sizing: one sentence added after the Table 10.3 reading (INT4 sized as software-dequantised; no MXFP4 or NVFP4 kernel assumed without a native rate).
- Not done: MT-Bench 5 per cent clause (kept as is), AWQ duplicate sources (renumber_sources work at merge), A.10.2 "every record" wording.

## Length
Prose trimmed by repeats (Summary T1 paragraph, Reading, Prefill and other sentences): about 157 words net against the round-3 text on the same crude counter (7,566 to 7,409, citation labels and tables excluded), after adding the kernel exception and the sizing sentence. Citations: cited set and Sources list unchanged (62 entries). No em-dashes. bookengine is not installed in this environment, so `bookengine test -q` was not run.
