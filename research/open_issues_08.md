# Open issues, Chapter 8 (as of 2026-12-04)

## Not used as fact (ledger rows flagged or unverified)

- C8A-05 (RNNT word error rate 9.475%, degradation 2.02%) and C8A-06 (0.4% after one week of drift): the ledger says the baseline and whether the figures are absolute or relative must be re-read in the paper. Not used.
- Intel Hala Point efficiency footnote (multi-layer perceptron, 8-bit weights, sparsity): from an extraction, not a verbatim quote. The chapter says only that the configuration is footnoted and is not a transformer; the fact-check must re-open the Intel page.
- SynSense Speck latency figure (C8A-45): unit read from extraction; only the 327,000-neuron pipeline is used.
- Mythic M2 core count, funding and acquisition; EnCharge 40 TOPS/W and PCIe variants; Axelera datasheet peak INT8 and power, EuroHPC DARE grant and CHASSIS or TURANDOT funding; Samsung HBM-PIM; Sparxity rebrand date, the Jülich system and customer claims; Chips JU neuromorphic call; Human Brain Project end date; MLPerf Inference or Tiny entries by analogue, in-memory or neuromorphic vendors; Akida 2 silicon status; NorthPole availability: all unverified, not used.
- Lightmatter blog figures (65.5 trillion operations per second, 78 W), Tsinghua Taichi, Lightelligence, NVIDIA Quantum-X ship date, Broadcom's own release, Snowcap 2026 status and operating temperature, Vaire 50% figure, Willow author correction (2026-04-28), Quantum Echoes Nature paper, D-Wave claim and rebuttal, QuEra 96 and Microsoft/Atom 24 logical qubits, IBM 2026 milestones: unverified, not used.
- LRZ article total of "four trillion operations per second or 4 Gop/s" is internally inconsistent; not quoted. The LRZ test report was not located; LRZ is treated as E5.
- EuroHPC: sites and status of the other four quantum computers; Euro-Q-Exa upgrade to 150 qubits; SOL user availability. Quantum Act legislative status and funding; Quantum Europe Strategy document number; Swedish strategy text, horizon and funding; WACQT achieved qubit count; PIXEurope service status.
- No source read addresses large language models on quantum hardware, or dequantisation of newer machine-learning work.

## Wording to re-check

- Readiness classes are the book's classification, not the sources'. Mythic ("limited product, vendor-stated, unverified") and Broadcom ("shipping unconfirmed") are the least certain.
- Grade of the NorthPole row is E4 (the 25 times figure is IBM's blog); the Science abstract is E2 and is cited separately. The AAAS release (source 804) is graded E2 in the ledger although it is a press release; the text attributes it as a release.
- Citation labels for sources 808, 834, 842 and 844 are as derived by `format_citations`; the bibliography author fields for 842 and 844 yield "Marvell Technology & Inc" and "Lightmatter & Inc", which the integrators may want to correct in the bibliography.
- Source 815 title not captured in the bibliography fragment.
- Illustrative statements about Nordvik Region and Hansa Mutual add no fact to `docs/EXAMPLE_ORGANISATIONS.md`.

## Round 1 revision, 2026-12-04

- Resolved: Willow author correction (figure labels only); Quantum Echoes Nature paper opened (source 865); Hala Point footnote 2 read in full; IBM word error rate and drift read in the full text; AI Environment Chapter 10 characterisation re-checked; Euro-Q-Exa gives two dates; Mythic live wording.
- Still open: Nechipurenko et al. body (13 systems, N of about 100, modulator count, the sentence 'behind digital electronics') could not be re-read (paywall; escholarship returned 403), so the chapter uses the abstract only; the D-Wave rebuttal; Broadcom's own release; the LRZ test report; Euro-Q-Exa upgrade and SOL user availability; Gimlet Labs post; MLPerf Tiny results table; a source for the optical-link share of cluster power or cost; GPU joules-per-token anchor (Chapter 15); precedent data on past hardware transitions.
- Wording to re-check: 'expected' includes a vendor's roadmap under WRITING_PLAN 1.1 rule 2; the chapter says so.

## Round 3 revision, 2026-12-04

- Resolved: LRZ test report located (Zenodo 24112408, source 866, abstract read; body not read in full); Q.ANT page tags; Innatera city; Mythic alt text; *AI Export Control* Chapter 8.
- Still open: availability of any approach to a European buyer; delivery of Corsair units; the body of the LRZ report; Euro-Q-Exa installation and SOL user access (dates past or near, unconfirmed).
