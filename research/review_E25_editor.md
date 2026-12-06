# Editorial review of docs/25_practice_nordvik_and_hansa.md (branch fix/E)

Method: full read against docs/STYLE_GUIDE.md. `bookengine` is not installed in this session, so `format_citations --check` was not run; the citation findings are from comparing labels with `docs/29_references.md` by hand. The chapter was not edited. Line numbers are those of the file as read. Em-dashes and en-dashes: none found. American spellings in prose: none found (the only hits are quoted titles).

## A. Blocking (citations and labels)

1. L28 and L425: label "Michael & A. and Cottier, 2026" is malformed. The entry is two authors (Michael, A. and Cottier, B.), so the label is `Michael & Cottier`. Fix the bibliography author field and run `format_citations --fix`.
2. L28 and L424: label "Patel et al." for entry 1168, which has two authors (Patel, D. and Nishball, D.). The rule gives `Patel & Nishball`.
3. L422-L453 (Sources list) disagree with the bibliography labels:
   - L426 entry 6: "NVIDIA (2026)" but source 45 is undated and the label is "n.d.".
   - L442 entry 22: "NVIDIA (n.d.)" but source 149 is "NVIDIA Corporation (2026)" and the label reads "NVIDIA Corporation, 2026". Align the author as well (L246 also cites 149 as "NVIDIA Corporation").
   - L452 entry 32: "European Union (2024)" but source 725 is the 2026 consolidated version and the label reads "European Union, 2026"; the bibliography author is "European Parliament and Council". Decide the author and year once and use it in the label and in the entry.
4. L445 and L449 (entries 25 and 29) cite two entries of the same instrument, DORA (687 and 1287). The guide requires each source once ("One series, no duplicates"). Merge during `renumber_sources --apply`. L246 and L250 cite 687 and L298 cites 1287.
5. L367-L393 (Python block): bracketed source numbers [2150], [2181], [2190], [2180], [2192], [2130], [2145] do not exist in `29_references.md`. They look like reserved-range numbers from drafting. Replace with the real entries (353 for [2180]; 786 for [2181]; 45 for [2190]; 798 for [2130]; 1166 for [2145]; 1177 for [2192]) or remove. [2150] (facility cost, 11433 and 309) needs a real source or the label "assumption of Chapter 21".
6. L118: "(riksdagen.se)" is a bare site name, not a bibliography citation. Cite the entry (1083 or 1085, as already in the sentence) or delete it.
7. L3: T2, T4 and T5 are never expanded, while T3 is quoted in full. Either give all four on first use or none. The T3 text ("Buildings are slower than ...") is neither quoted nor italicised, so it reads as the author's own sentence. Put it in double quotation marks.

## B. Future statements without a label (observable, expected, speculation)

8. L112: "a hall cannot operate in 2027" and "Chapter 22's first reporting year of 2027 is a design case" need a label. Suggested: "(expected, on Chapter 17's evidence)".
9. L114: "from December 2026 even the lower figure points to 2029 or later" needs *expected*. L114 "Ellagen ... until 2026-12-31 and Elmarknadslagen ... after" is a dated future provision; label it *expected*, as L299 does for a dated provision.
10. L118: "Prop. 2026/27:20 ... would add ... a cost-benefit analysis above 1 MW" needs "(*expected*, if adopted)". L297 has the label; the prose does not.
11. L155: "when a new generation is due on an assumed 12-month cadence" needs *expected* (L3 labels the same cadence; keep the two consistent).
12. L254 is labelled; L246 is labelled (*expected*); L405 is labelled (*speculation*); L118 "later rack generations" is labelled (*speculation*). No change.
13. L60 and L86: "not observable" in italics reuses the label word for another meaning (a quantity that cannot be measured at a service boundary). Rephrase to "cannot be measured at a service boundary" so the three-label vocabulary stays unambiguous. The YAML key `not_observable` is a code identifier and can stay.

## C. Anthropomorphism and "decides"

14. L3: "which inputs decide" and "server price and realised rate decide whether it is high enough". Use "determine". L230: "what decides is the contract" and L351: "decide whether it is high enough", same fix.
15. L108 and L114: "the case's decision is ..." makes the case the decider. AIDR-1701 has `status: proposed` and `decided_by: Executive officer`, so no delegation has taken place. Write "the decision recorded as proposed in AIDR-1701 is ...". Same at L170 ("The case's decision on the assumed inputs") and L269.
16. L112 and L230: "The method asks whether ..." and "The method asks what the second server is for". Mild; "The method requires the question whether ..." avoids a method that asks.

## D. Consistency inside the chapter

17. L60 calls the EUR 5,000 ceiling "the board's number in this case"; L15 and L349 say the ceilings are comparators and not limits set by a board. Reconcile (suggest "a comparator set for this case").
18. L1 "choose and build compute" against L3 "Nothing here is built". Suggest "choose and source compute".
19. L19: "as Chapter 21 stands on this branch (recomputed 5 December 2026 ...)" is process language and a repository term in reader-facing text; the as-of date elsewhere is 4 December 2026 (L3, L23, L68). Delete "on this branch" and state one date.
20. L60: "superseded ... by TKL-NR-2501 in Chapter 25" is a self-reference; write "in this chapter". "It moves the model to the 120B-class" has no clear subject after the list of older records; write "TKL-NR-2501 moves ...".
21. L193: "...on the estate; Two workloads are in play" has a capital after a semicolon; use a full stop.
22. L52 and L189: role titles are capitalised inconsistently within one list ("Regional director of administration", "Executive officer", "Security officer" but "legal counsel", "procurement", "data protection officer"; at Hansa "Chief claims officer", "Third-party risk manager" but "legal counsel", "group procurement"). Check against `docs/EXAMPLE_ORGANISATIONS.md` and apply one rule; the same roles recur in the YAML (L162, L262), Table 25.4 and the practical guide (L357, where roles are lower case).
23. L396-L409: the usage-mode table has no caption or number, and the H3 "Nordvik Region and Hansa Mutual" at L407 holds only an italic "Illustrative" note and repeats the names of the H2 sections. It reads as a stray figure or table caption. Move the note under the mode table as a caption, or give it a proper table number.
24. L234-L236: a double blank line before Table 25.3; harmless, but remove.

## E. Serial comma (STYLE_GUIDE: Grammar and Punctuation)

The chapter mixes forms. Add the comma in at least these places:

25. L3: "sourcing, site and power"; "**W1 Train**, **W2 Prefill**, **W3 Decode** and **W4 Retrieve and embed**"; "on T2 (...), on T4 (...) and on the priced part of T5".
26. L100 (Table 25.2): "SKU, memory, precision and basis".
27. L413: "..., the **token ledger**, the evidence grades **E1** to **E5** and the **binding constraint**".
28. L52: "the data protection officer, and the Security officer" already has it; the earlier items in L3 and L413 do not, so apply one form throughout.

## F. First-use introduction of acronyms and legal terms

Nothing below is expanded in this chapter (earlier chapters may have done so, but the chapter is read alone on the web and in PDF). Expand at first use or add a short sentence:

29. L7: "8-GPU" (graphics processing unit). L19: PUE (power usage effectiveness), first at L19; COP at L37 (coefficient of performance); ECB at L21 (European Central Bank); MLPerf at L27 (MLCommons benchmark); SKU at L100; VAT at L309; FP8 and NVFP4 at L215 and L273 (number formats).
30. L189: DORA is used before the instrument is introduced. The guide requires "Regulation (EU) 2022/2554 (DORA)" at first mention in prose. L254, L300 and L297: "CRA" should be introduced as the Cyber Resilience Act (Regulation (EU) 2024/2847), and "EED" as the Energy Efficiency Directive (Directive (EU) 2023/1791) at L297 (first prose mention at L118 gives only the number). L301: the AI Act is introduced nowhere in prose; add "Regulation (EU) 2024/1689 (the AI Act)".
31. L87 and L110: "OSL 10 kap. 2 a §" without naming the Offentlighets- och sekretesslag (2009:400) (source 761 exists in the bibliography; cite it). L230, L250 and L274: "EnEfG" without "Energieeffizienzgesetz". "Lag (2025:570)" first appears at L114 without a short description (data centre energy-performance reporting).
32. L158 and L164: the record prefixes HWD, TKL, SRD and AIDR are used with their earlier-chapter identifiers but are never expanded in this chapter. Add one sentence at L60 or in the header paragraph (for example "AIDR, the architecture decision record of Chapter 5").
33. L3: W5, L1 to L5 and E1 to E5 are bolded and defined by name; fine. "u" and "a*" at L42 are defined at L3 and L232; fine.

## G. Figure and table captions

34. L11: caption form `*Figure 25.1: ... Illustrative: ...*` is correct. The image exists at `docs/images/diagram_25_practice.png` with its `.mmd`. No change.
35. Table captions L23, L96, L237, L291, L303, L315 are in bold and numbered in order 25.1 to 25.6. The guide specifies only the figure form. Keep as is if this is the book's convention; if the engine expects italics, align.

## H. Tone and marketing language

36. No marketing language found. Two mild items: L21 "Meta lives" (write "the asset lives that Meta reports"); L349 "a feature of the case" (write "a consequence of the case design").
37. L3 and L19 are very long paragraphs that carry the whole section. Consider splitting at the semicolons, but this is the author's call.

## Left for the author

Items 5 (source for FAC), 15 (decision wording, since it touches the model of delegation), 17, 22 and 23 need the author's choice. Items 1 to 4 need a bibliography change and `renumber_sources`, which belong with the reference owner.
