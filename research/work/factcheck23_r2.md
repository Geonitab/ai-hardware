# Fact-check, Chapter 23, round 2 (2026-12-04)

Scope: `docs/23_operating_securing_and_retiring.md` at HEAD against round-1 findings, the round-1 text (commit 72980fd) and the sources. "Re-opened" = opened this session (curl, pdftotext, `data/law` cache, WebFetch). Verdicts: MATCH, MISMATCH, IMPRECISE, UNSUPPORTED, NOT FIXED.

## 1. Round-1 items

| Round-1 item | Status | Location and current wording |
|---|---|---|
| Delta MTBE sentence | fixed | Delta row: "3.2 times more frequent per GPU (mean time between errors 3.2 times lower), but per GB the mean time between errors is only 24% lower". Matches arXiv 2503.11901 (88,768 h vs 283,271 h; per-GB 24 % reduction). Paper says "uncorrectable ECC memory errors"; the chapter says "memory errors" (minor) |
| January bulletin [2332] / numbering | fixed | January bulletin is [2326] (5747.md); [2332] repointed to `.../tree/main/2026` in bibliography_23 and 29_references |
| Zhu: "below 7 per cent" is not the average | fixed | "average ... below 9 per cent (its abstract says below 7 per cent for most typical queries)" |
| Zhu: ITL 5.29 and 6.87 | fixed | present |
| TEE.fail relay sentence | fixed | re-read tee.fail: matches |
| Ecodesign firmware | fixed | matches Annex II 1.2.3 as corrected |
| WEEE Art 13 | fixed | "Article 13(1) ... after 13 August 2005 ... Article 13(2)"; ledger 22C-40 corrected |
| Titan | fixed | "over a six-year production period ... from 2016"; "Kepler" removed |
| NERC mechanism | fixed | six faults in 82 s; about 1,260 MW at third depression (round-1 PDF reading) |
| Summary lives "5.5 to 6" | fixed | now "one to six years across six filers" |
| DCGM earlier name | fixed | name removed |
| CRA Annex III network interfaces | fixed | added |
| DORA Art 2(1)(n) not in ledger | fixed | row 23D-58 added; text re-checked against the instrument (2(1)(n); 2(3)(b)) |
| Kepler not in ledger | fixed | removed |
| Chapter numbers of *AI Export Control* | partly | Chapter 6 verified (exportcontrol.geon.se/06_what_is_controlled/ treats 3A090 and 4A090 as US entries); Chapter 8 pointer dropped. But see new item N1 |
| Source labels malformed | NOT FIXED | still in the chapter: `[2375, Chandramouli & R. and Hibbard, 2025]`, `[2351/2352/2363/2364/2377, NVIDIA (n.d.), n.d.]`, `[2365, AMD (n.d.), n.d.]`, `[2379, Hewlett Packard Enterprise (n.d.), n.d.]`, `[2386, CoreWeave & Inc, 2026]`, `[2381, Alphabet Inc, 2026]`, `[2201, European Union (2024 & consolidated 2026-07-27), 2024]`, `[2301, Llama Team & AI @ Meta, 2024]`, `[2306, Meta AI & metaseq team, 2022]`, `[2336, University of Toronto & SITH Lab, 2025]`. Correction: normalise to `Chandramouli and Hibbard, 2025`; `NVIDIA, n.d.`; `AMD, n.d.`; `Hewlett Packard Enterprise, n.d.`; `CoreWeave, 2026`; `Alphabet, 2026`; `European Union, 2024`; `Llama Team, 2024`; `Meta AI, 2022`; `University of Toronto, 2025`; then `format_citations --fix` (the labels are derived from the author string in the bibliography entry, so edit those strings first) |
| Microsoft 10-K third-party copy | fixed in fragment | see section 3; chapter Sources entry 95 and `docs/29_references.md` line 179 still carry the old text and the Fortune URL |

## 2. New or changed sentences

| Location | Sentence (short) | Ledger | Verdict | Exact correction |
|---|---|---|---|---|
| Opening of Proposition 1 | 466 / 47 / 419; 7.8 a day; one every 3.1 h; 78 %; three manual interventions; above 90 % effective training time | 23A-01..06 | MATCH (paper PDF re-read, p. 12) | none |
| same | Table 5 GPU terms 148, 72, 19, 17, 6, 6 = 268 = 64.0 % of 419; paper text 58.7 %; 148/419 = 35.3 printed 30.1 | 23A-05 | MATCH. Re-read in the PDF: printed GPU percentages 30.1 + 17.2 + 4.5 + 4.1 + 1.4 + 1.4 = 58.7; 268/419 = 63.97 %; all 18 rows sum to 419; "GPU issues ... 58.7%" and "higher than 90% effective training time" are in the text | none |
| Delta row | 96 GB GH200 variant, academic mix, 92 % mitigated, 5 % overprovisioning for 99.9 % job availability | 23A-16, 17 | MATCH (paper lines: "96 GB HBM3", GH200, "alleviated 92% of the time on H100", "overprovisioning of 5%", 99.9 % job level). "academic workload mix" is the book's description of a university HPC system | none |
| Scale paragraph | no inference-fleet figure; 8-GPU MTTF 47.7 days; Delta availability transfer | 23A-11 etc. | MATCH (own search statement; arithmetic checked in round 1) | none |
| SDC | ByteDance OSDI 2026: 23 defective GPUs, microbenchmarks miss over 60 %; "authors' experience" | 23A-27 | MATCH (abstract re-read: "our experience shows these methods miss over 60% of defective devices"; "23 SDC-defective GPUs harvested from a large-scale production cluster") | none. The chapter's "already identified as defective by other means" is the book's reading of "harvested"; acceptable |
| Observing | OTel, DCGM fields | 23A-33..37 | MATCH (round 1) | none |
| DCGM/Reg 2024/1364 | "fixes E_IT at the UPS output and E_DC at the supply input before the transfer switchgear" | 22-series | IMPRECISE. Annex text: E_IT "measured in accordance with the category 1 methodology ... EN 50600-4-2" and "at every uninterruptible power system (UPS) connected to data centre information technology equipment"; the word "output" is not in the Regulation. E_DC "shall be measured at the input of the data centre system before the supply transfer switchgear" is exact | "fixes E_IT as measured at every UPS connected to IT equipment (category 1 of EN 50600-4-2) and E_DC at the input of the data-centre system before the supply transfer switchgear"; or keep "output" only if EN 50600-4-2 category 1 is cited for it. Same wording in the YAML `boundary: it_at_ups: ... at the UPS output` |
| Attack table | CVE dates, fixed versions, driver counts 5 / 15 / 114 | 23B | MATCH (round 1; 2326 now cited for 5) | none |
| Attack table | Supermicro: Binarly says CVE-2025-7937 bypasses fix for CVE-2024-10237; "complete and persistent control of both the BMC system and the main server OS"; press scores 6.6 and 6.4 vs vendor 7.2 | 23B-29, 30 | MATCH (THN page re-read: CVSS 6.6 and 6.4, "medium-severity", Binarly quotes) | none |
| Attack table | "No supply-chain incident on AI accelerators was found" | 23B | MATCH (negative search claim, labelled) | none |
| Vendor remote services | The Register "opt-in, customer-installed fleet-management service"; spokesperson "There is no kill switch" | 23B (X2) | UNSUPPORTED in part. Page (10 Dec 2025): customers "would need to opt in"; the service would be "offered by Nvidia as a managed service" and is "paid"; the quote is exact ("There is no kill switch"). "customer-installed" is not in the page | "an opt-in, paid managed fleet-health and inventory service (not yet announced)" |
| same | SIA opposed as "new, untested, and potentially infeasible"; one of three chip-security bills for the Senate NDAA | 23B | MATCH (MIT Technology Review 12 Nov 2026 re-read: SIA, March 2026; "one of three chip-security bills under consideration for inclusion in the Senate's National Defense Authorization Act") | none |
| Law | NIS 2 Art 21, 22, 23(4); CRA 13(8), 13(9), 14, 71(2); Annex III; DORA 8(4),(6), 9(4), 28(3),(8); CTPP list 19 | 22D | MATCH (round 1; DORA 2(1)(n), 2(3)(b) re-read now) | none |
| Law | Toolbox 13 Feb 2026 with two assessments (connected vehicles, detection equipment) | 22D / 2346 | MATCH (Commission page re-read) | none |
| Confidential computing | Azure GA 24 Sep 2024, East US 2 and West Europe | 23C-13 | MATCH (round 1) | none |
| same | "Intel's TDX has had two Google-partnered reviews: 2023 (TDX 1.0, 10 confirmed vulnerabilities, fixed before release) and 2025 (five vulnerabilities, all patched) ... [2362, Intel, 2026]" | 23C-25 | MISMATCH in citation. The Intel blog (posted 10 Feb 2026) gives the 2025 review (five vulnerabilities, "all five ... have been patched", 35 further weaknesses) and does not give the 2023 figures. The 2023 figures are in Google Project Zero, "Release of a Technical Report into Intel Trust Domain Extensions" (https://projectzero.google/2023/04/technical-report-into-intel-tdx.html, re-opened): "10 confirmed security vulnerabilities which were fixed before the final release of products with the TDX feature" (and 5 defence-in-depth areas). The bibliography range 2301..2399 is full | Either add a bibliography entry for the Project Zero page (next free number outside this range, assigned by the lead) and cite it after "fixed before release", or cut the 2023 clause to "a 2023 review of TDX 1.0 is referred to in Intel's account" |
| same | benchmark below 9 % (below 7 % abstract for typical queries), TTFT 18.02 / 25.60, ITL 5.29 / 6.87, SEV-SNP and TDX, 2.5 tokens/s | 23C-16, 17 | MATCH (round 1 and ledger; arXiv 2409.03992 v4, 5 Nov 2024, re-confirmed) | none |
| same | Wang et al.: 17.7 and 21.1 % at fixed request rate | 23C-19 | MATCH (arXiv 2607.19353 page: "Submitted on 20 May 2026"; the id prefix 2607 does not fit a May date, a feature of the source record) | none |
| same | Code of Practice "as appropriate", Art 55(1)(d) | 22A-22, 24 | MATCH (Code PDF re-read: "(5) ... implementing confidential computing as appropriate, using hardware-based, and attested trusted execution environments") | none |
| Threat model | NVIDIA: PCIe and DDR interposers a goal; basic physical attacks in scope; sophisticated physical attacks and denial of service out of scope | 23C-03 | MATCH (white paper PDF re-read) | none |
| same | CCC: bus monitoring an in-scope basic physical attack | 23C | MATCH (CCC v1.3 line: basic physical attacks include "cold DRAM extraction, bus and cache ..." in scope) | none |
| same | "the researchers behind three papers report that Intel and AMD said that DRAM-interposer attacks lie outside the threat models of those environments; this chapter relies on the researchers' project pages and opened no Intel or AMD document" | 23C-21, 22, 24 | MATCH as attribution (see section 4), but the disclaimer is now out of date: the vendors' own documents can be opened and say it for SEV-SNP and SGX | see section 4 |
| same | WireTap SGX key DDR4; Battering RAM SEV-SNP DDR4 fully patched; TEE.fail DDR5 | 23C-21..23 | MATCH (pages re-read) | none |
| Assurance | NRAS; RFC 9334; Gu et al. "disclosed the findings to NVIDIA"; proprietary, difficult to inspect | 23C-26, 27 | MATCH (round 1) | none |
| same | RAND 2024: GPU confidential computing "still nascent"; current implementations do not protect against physical attacks | 23B-48 | MATCH (report PDF re-read: "The use of confidential computing in GPUs is still nascent and may not be 'production-ready'"; "The TEE does include protections against physical attacks (current implementations of confidential computing in GPUs do not)"; "mid-2024") | none |
| same | BIS 2026 paper (not on GPUs) | 23C-29, 30 | MATCH (ledger; round 1) | none |
| Retirement | AWS: "all data-storing media is sanitised before demanufacturing"; storage media only | 2320 | MATCH (page re-read: "Prior to being demanufactured ... all data-storing media is sanitized to ensure customer data is securely removed") | none |
| Export | "A text search of the consolidated Annex I (21 September 2026) found no entries 3A090 or 4A090" | 23D-28 | MATCH for that clause (0 hits in the 766,126-character text) | none |
| same | "The EU entry that can catch computing hardware is 4A003.b, digital computers with an Adjusted Peak Performance above 70 Weighted TeraFLOPS; whether an accelerator board is a 'digital computer' ..." | 23D-28 | MISMATCH (incomplete and misleading). The same consolidated text has 3A501.a.16 "Integrated circuits having one or more digital processing units having a 'Total Processing Performance' ('TPP') of 6 000 or more" and 4A507 "Computers, 'electronic assemblies', and components containing one or more integrated circuits, specified by 3A501.a.16" ("4A507 includes 'digital computers' and hybrid computers"). *AI Export Control*, Chapter 6, names these as the EU entries. 4A003.b (70 WT) is correct as quoted but is the older entry | "The EU entries that cover advanced computing items are 3A501.a.16 (integrated circuits with a Total Processing Performance of 6 000 or more) and 4A507 (computers, electronic assemblies and components containing them); 4A003.b, digital computers above 70 Weighted TeraFLOPS, is the older general entry. Whether a given accelerator or board falls within them is a classification question for the exporter; the text search is the book's and not a legal opinion." Also change "found no entries 3A090 or 4A090, the classification numbers under which ... treats advanced computing items" to "found no entries 3A090 or 4A090, which are United States numbers" (Chapter 6 treats both orders). Ledger row 23D-28 corrected in this round. Check the YAML `annex_i_text_checked` block and the appendix for any text repeating "4A003.b only" |
| Ecodesign | Annex II 1.2 disassembly, deletion (1 March 2020), firmware wording (1 March 2021) | 22C-29 | MATCH | none |
| Lives | Titan: "failures correlated with heat dissipation and cooling-air transport" | 23D-25 | MATCH (ORNL page: failure hazard depends on "heat generation and architecture of air transport heat dissipation") | none |
| same | Google staff study: six-year life; embodied about 10 %, operational about 90 %; about 70 % market-based | 23D-37 | MATCH (round 1; authors Schneider, Patterson, Ranganathan and Elsworth are Google-affiliated per the bibliography; arXiv listing re-opened) | none |
| Depreciation table | Microsoft two to six years | 23D-18 | MATCH, now against the SEC filing (see section 3) | none |
| Power | Meta tens of MW; NERC 1,500 MW, six faults in 82 s, about 1,260 MW; Level 3 alert 4 May 2026; ENTSO-E 11 Dec 2025 | 23A-08, 44..48 | MATCH (round 1) | none |
| Water | Li et al. 5.4 M litres, 700,000 on site; 1 to 9 L/kWh; 3.1 L/kWh; Uptime 47 % | 23D-40..43 | MATCH (round 1) | none |
| Summary | 419 in 54 days; 1,500 MW lost through own protection settings; lives one to six years across six filers | | MATCH | none |
| Practical guide | defaults (15 s, 15 min, 90 days, 7 / 30 / 90 days) | | NOT IN LEDGER, declared as defaults in the chapter | none |

## 3. Microsoft 10-K address (settled)

`https://data.sec.gov/submissions/CIK0000789019.json` lists the Form 10-K for the period 2026-06-30, filed 2026-07-29, accession 0001193125-26-323660, primary document `msft-20260630.htm`. The filing at `https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/msft-20260630.htm` was opened (8.6 MB); its cover reads "For the Fiscal Year Ended June 30, 2026" and the policy text reads "servers and network equipment, two to six years". Corrected: `research/bibliography_23.md` entry 2382 (address and accession, third-party remark removed) and ledger row 23D-18 in `research/claims_23.md`. Not corrected (not mine to edit): chapter Sources entry 95 ("text read in a third-party copy") and `docs/29_references.md` line 179, which still hold the Fortune address; the lead should make the same replacement and drop the remark.

## 4. Intel and AMD scoping (settled)

- AMD, vendor documents opened: AMD-SB-3024 (SEV-SNP Physical Memory Aliasing, 2025-09-30): "AMD does not plan to release any mitigations ... because the reported exploit is outside the scope of the published threat model for SEV-SNP, as detailed in Table 1 of the AMD SEV-SNP technical paper." AMD-SB-3040 (DDR5 memory bus interposition, 2025-10-28, for TEE.fail): "AMD does not plan to provide mitigations since physical vector attacks are out of scope for AMD SEV-SNP." Both name the researchers. (AMD-SB-3015, a Medium-severity SPD-metadata issue, CVE-2024-21944, is different: a patch exists.)
- Intel, vendor documents (WebFetch, because intel.com refused a plain fetch): the Intel security announcement of 2025-10-28 says the new DDR5 research "does not change Intel's previous out of scope statement for these types of physical attacks"; its scope is SGX and it does not mention TDX. "More information on encrypted memory frameworks" says such attacks "are outside the scope of the boundary of protection" of AES-XTS memory encryption, that the encryption gives "limited confidentiality protection, and no integrity or anti-replay protection against attackers with physical capabilities", and that Intel "does not plan to issue a CVE"; it does not mention TDX. Intel's TDX scoping is therefore stated only by the researchers (tee.fail: "interposer attacks are considered out of the threat model for Intel SGX and TDX"; batteringram.eu: "Both vendors have acknowledged our findings, but noted that physical attacks on DRAM are out of scope for their current products").
- Researcher pages re-read: wiretap.fail ("considered by Intel to be outside the threat model, as SGX offers no protections against physical attacks"), batteringram.eu (disclosure February 2025; embargo to 30 September 2025; the page links the AMD bulletins 3015 and 3024), tee.fail (relay: "not bound to the identity of a specific CVM"; AMD "does not plan to publish any updates").
- Settled wording for the chapter: "AMD states in bulletins AMD-SB-3024 and AMD-SB-3040 that physical memory-bus attacks are outside the SEV-SNP threat model; Intel states in its announcement of 28 October 2025 that interposer attacks on SGX are out of scope, and the researchers report the same for TDX." The disclaimer "opened no Intel or AMD document" can be replaced by this and the two AMD bulletins and the Intel announcement added to the bibliography (range full; lead assigns numbers). The chapter's synthesis (NVIDIA scopes basic physical attacks in, the CPU environments scope bus interposers out) is now supported by vendor documents for AMD and SGX and by researcher report for TDX.

## 5. Llama 3 figures (settled)

arXiv 2407.21783 PDF re-read (Table 5, section 3.3.4): 148 / 72 / 19 / 17 / 6 / 6 = 268 GPU-category counts; 268/419 = 63.97 %; printed GPU percentages sum to 58.7 %, the figure the paper's text gives; the "Faulty GPU" row prints 30.1 % where 148/419 = 35.3 %; counts of all rows sum to 419; "About 78%" and "higher than 90% effective training time" are verbatim. The chapter's wording is correct.

## 6. Bibliography fragment against chapter

`research/bibliography_23.md` has 99 entries (2301..2399). Every number cited in the chapter body from this range exists. The ten numbers 2201, 2204, 2226, 2259, 2262, 2275, 2276, 2278, 2280, 2281 are Chapter 22's and are in its fragment.

Uncited in the chapter (body and Sources): **2337** (BleepingComputer, GDDR6 Rowhammer guidance) and **2397** (Microsoft zero-water blog). The chapter's Sources list carries the other 97. Both can be removed at `renumber_sources --apply`; 2397's claim was dropped with the water cut. (Not removed here; the lead decides, since removal renumbers.)

Further source-fragment issues: entry 2382 fixed; entry 2305 (Cui) author list ends "Sow, D. et al." (the arXiv list also has Kalbarczyk and Iyer; harmless); the new sources named in sections 2 and 4 (Project Zero TDX page, AMD-SB-3024, AMD-SB-3040, Intel announcement) have no entries.

## 7. Files I changed

- `research/bibliography_23.md`: entry 2382 (SEC address, accession; verified).
- `research/claims_23.md`: row 23D-18 (SEC address, round-2 note) and row 23D-28 (EU entries 3A501.a.16 and 4A507 added; verified in the consolidated text). The chapter was not edited.

## 8. Not verified this round

Intel TDX threat-model statement from an Intel document (none found); EN 50600-4-2 category 1 wording; Zhu Table 3 values and Wang abstract figures beyond round 1; NERC, ENTSO-E and Gu et al. beyond round 1; the chapter's Chapter 6 pointer beyond the existence of the treatment of 3A090 and 4A090.
