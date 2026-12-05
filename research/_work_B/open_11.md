# Open issues: Chapter 11 (consolidation B)
1. Vera Rubin: the phrase "NVIDIA states that it has shipped; no delivery count is public" is added to Tables 11.1 and 11.2 without the 17 November 2026 date, because the source for that statement (cited in Chapter 4) was not re-opened here.
2. Llama 3 Table 5 misprint (148 or 30.1 per cent), 0.45 TB/s Rubin scale-out, GB200 NIC speed (400 or 800 Gb/s): unchanged, as in open_issues_11_writer.md.
3. T0 generational test depends on Chapters 4 to 6 giving per-chip arithmetic growth.
4. No new sources; no legal statements beyond fetch_eu_law check (passes).

# Round 2 (verification)
- Re-opened: Llama 3 paper v3 (Table 5; 18 counts sum to 419 only with 148, so 30.1 per cent is the misprint; printed percentages sum to 94.9; text's 58.7 per cent GPU share does not match 268 GPU-category counts = 64.0 per cent), MegaScale v1 (Table 3: 47.7 to 65.3 = 17.6; TP 2.2 + PP 2.5 + DP 1.5 = 6.2 points of overlap, matching text), UEC 1.0 (Linux Foundation, 11 June 2025), UEC 1.1 (spec text: four UET profiles, Unified Local first; Network World 12 October 2026), UALink page (1,024 accelerators, 200G per lane; no date or copper statement on the page), NVIDIA GB200 page (1.8 TB/s, 130 TB/s), Vera Rubin page (3 TB/s, 216 TB/s, 0.45 TB/s bidirectional, "Available Now"), NVIDIA 17 November 2026 statement (confirmed by search reports of the press release; press release itself not opened).
- UALink 1.0 release date 8 April 2025 added from The Register (source 3180, E4); the Business Wire and HPCwire releases returned 403. 18-month hardware estimate is the consortium chair's, as reported.
- Not re-opened: ConnectX-9 1.6 Tb/s figure, the 3.6 TB/s NVLink Fusion page, H100 900 GB/s (Hopper paper).
- Law: the chapter makes no statement of EU or Swedish law (it states no export-control fact); fetch_eu_law check passes.
- Format check reports source 3180 missing from docs/29_references.md until the lead merges bib_11.md.
