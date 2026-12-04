# Fact-check B, Chapter 10, round 3 (sources 1046 to 1099 except 1080, 1081)

Method: live re-open on 2026-12-04 of Qin (PDF text, Table 5 and conclusion), Kurtic, Liu (PDF Table 1), Dutta (PDF), Marchisio, Mekala (arXiv 2505.20276), Hong, Mishra (PDF), Wanda (PDF), SparseGPT (PDF), Kumar, Llama 3 (PDF v3), MLPerf rules (master), MLCommons chairs' blog, DGX B200, Trainium3 architecture page, Ironwood blog, H100 and Rubin NVL72 pages, local Cellar copies of Regulation 2026/1744 and Decision 2026/2274, and `fetch_eu_law get ai_act` for Articles 3, 13, 15, 16, 25, 26, 43, 53. All round-2 changed sentences checked (Rubin 1027/1041 rows, Qin 1.76/83 per cent, Liu points, Kurtic GPQA and MuSR placement, chairs' sentence, 43 per cent split, C56 and F05 points, 217/407/814, recitals method statement, Article 3(23) wording, B28 "only"). Arithmetic recomputed (Tables 10.3, KV figures, 367 tok/s and 54 per cent, 1.46/1.33/1.76/0.825, 43 times, 109/217/407/814, 1.2, 3.3, 1.4, 3.7, 1.43, 1.48, 3.75, 3.2/6.3). Sources list equals the cited set (62 and 62). Bibliography entries (title, authors, year, URL) for 1046, 1090, 1099 and the arXiv items agree with the pages. Round-2 mismatches B1 to B10 and A1 to A7 for these sources are corrected in text and ledger.

## Mismatches

1. **"Two of three model sizes" (Answer in brief, line 7; Summary, line 387).** Liu et al. Table 1 covers four Qwen-distilled sizes (1.5B, 7B, 14B, 32B). FlatQuant W4A4KV4 loses 10.9 points (1.5B) and 11.8 (7B) but 3.0 (14B) and 2.9 (32B), so the figure is "two of four sizes". Line 196 is correct; the two summaries are not. Ledger C10-C28/C29 should state the four sizes.
2. **Rounding, line 169.** 250/4 to 450/4 pJ over 0.32 pJ gives 195.3 to 351.6; the chapter writes "195 to 350". Say "about 195 to 350" or 352.
3. **Ledger status.** C10-F02 (SUPERSEDED in part by G01) and C10-B36 (SUPERSEDED by F06) are rows the chapter still relies on (1.48 from 400/270; the chairs' sentence and 5.58). The surviving claims are not restated in a live row: F06 holds the median and grade only, not the FP4 and "did not come at the cost" wording. Move the live content into F06 and G01 or drop the SUPERSEDED mark.
4. **Ledger C10-B37 still grades E1** (Preview Rubin results under audit); the chapter does not use it, but it conflicts with F06's rule that the blog is E2. Low severity.

## Unverified

- Ironwood sentence "emulated for v4 and v5p, natively supported for Ironwood" (1051): the figure caption is an image; the blog text fetched does not contain it. 4,614 TFLOPs, 192 GB and 7.37 TB/s agree.
- AMD MI355X datasheet (1046): server returned 503; MXFP rates and the 2.0 ratios not re-opened this session.
- Not re-opened: 1049 (TPU docs), 1052, 1054, 1055 (Gaudi 3), 1061 to 1065 (method numbers 66.8/66.9, 8.37/8.34, 5.60/5.47), 1095, 1097, Hong page numbers, Mishra "A100" attribution of the nearly-2x figure (text says "nearly 2x" for larger GEMMs).
- Legal: Articles 3(23), 3(67), 13(3)(b)(ii) and (e), 15(1) and (3), 16(f), 25(1)(b), 26(1) and (5), 43(4), 53(1)(a) agree; the Omnibus dates (2 December 2027, 2 August 2028), entry into force on the third day after 24.7.2026 and Decision 2026/2274 (EN 18286:2026) agree. Article 113 text was not printed by the tool.

MISMATCHES: 4; UNVERIFIED: 5
