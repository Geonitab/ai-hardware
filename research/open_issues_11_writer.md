# Open issues from the writer: Chapter 11, Interconnect

## Figures the lead should check first
1. **Table 5 of Llama 3** (C11-B08, C11-C07): the chapter quotes counts (148, 72, 54, 35, 32, 7, 7 of 419) and flags the printed 30.1 per cent and the 58.7 per cent. The count 268 for all GPU rows comes from the open-issues file of slice B (rows 19, 17, 6, 6 are not named in the ledger). If the PDF is re-opened, check which of 148 or 30.1 is the misprint.
2. **Azure table values** (C11-B64): 481.42 and 354.20 GB/s at 16 GB message, and the 89 to 92 per cent of 400 GB/s derived from the 32-GPU to 512-GPU values (361.06 to 367.39). The ledger says the values were read through a fetch tool. The worked example (0.509 s and 0.790 s) was recomputed and agrees with C11-B66.
3. **GB200 ratio of 18** (Table 11.1): rests on reading NVIDIA's 1.8 TB/s as bidirectional (direction not stated on the GB200 page; stated for NVLink 6 on the NVLink page, derivable for NVLink 4 from C11-B63). The ratio is stated as a reading.
4. **UALink 200G 1.0 release date**: not printed (page undated; the 404 on the press release). The chapter says "listed as available, undated on the page".
5. **Nokia and Infinera closing date** (C11-C64): the chapter says the date, 28 February 2025, is read from the address of the release, as the ledger row states.

## Departures from the brief, and why
- **"Largest verified shipping scale-up domain is NVLink at 72"**: not stated as a ranking. AWS states 144 chips for Trn3 UltraServers (C11-A39) and the ledger holds no deployment record for it, while The Register (C11-A46) reports no NVLink deployment beyond 72 sockets (July 2025). The chapter says "the switched all-to-all domains the evidence shows in use have 72 GPUs" and ranks nothing further.
- **C11-C10** (synthesis row) says MegaScale and MLPerf v6.1 entries also use Ethernet or Clos fabrics. Open issues 7 and 13 of slice C say the MegaScale transport and the MLPerf 10,240-GPU fabric are not stated. The chapter uses only the explicit MLPerf statements of C11-C32 (CoreWeave, Crusoe, Google over RoCE) and does not state a fabric for MegaScale or the 10,240-GPU run.
- **W3 Decode**: the ledger has no decode measurement against domain size. The chapter presents the W3 step as inference from DeepSeek-V3 (training), Megatron-LM, ESUN and the Helios specification, and says so. A researcher pass on serving systems (expert-parallel serving papers) would let Chapter 14 and this chapter replace inference with evidence.
- **In-network collectives in UEC 1.1**: the brief and slice-B open issues say 1.1 adds in-network collectives; no ledger row quotes it (C11-B46 gives the Unified Local profile only). Not stated in the chapter.
- **Fixed unit labels**: Broadcom's "400G equivalent port device hours" (C11-C43) against "device hours" (C11-C44) are reported as different units, as the ledger notes.

## Left out for lack of a ledger row
- NVLink latency and any measured NVLink against Ethernet scale-up comparison (none found; said so in the chapter).
- NCCL's algorithm selection (ring, tree, NVLS, PAT): not verified (open issue 10 of slice B); the chapter says so.
- Copper reach in metres; independent optics power share; optics failure rates; CPO field failure rate (all said to be unknown).
- JUPITER GPU count (arithmetic of the ledger, 5,884 x 4 = 23,536) and LEONARDO node and GPU counts were cut for length, not for lack of support.
- Rack power of GB200 NVL72 (C11-A04): not an interconnect fact; left to Chapter 16.
- MI300X and A100 NVLink 3 rows (C11-A09), TPU Ironwood blog (C11-A37), Trn2 UltraServer (C11-A47), Quantum-X800 SHARP claim (C11-B53), MLPerf NVIDIA 1.38 minutes (C11-C30), Google EMFU (C11-C33), LPO 100G-per-lane trade press (C11-C51)and PaLM cross-pod bursts (C11-C13): ledger rows not used, for length.

## Language and form
- Grades: builder-reported figures in peer-reviewed papers (Meta SIGCOMM, Alibaba HPN, PaLM, Megatron-LM, MegaScale, TPU v4) are graded E4 in the chapter, one explanation in the utilisation section; the ledger grades several of these E2. The chapter's grade is the stricter.
- Citation labels for "n.d." entries and for source 1186 will be rewritten by `format_citations --fix` (the engine derives, for example, "NVIDIA (n.d.), n.d."); the lead's earlier fix already produced `NVIDIA, n.d.` and `LPO MSA, 2024` in the committed text.
- Identifiers: only TKL-NR-1101 and TKL-HM-1101 are used. The acceptance artefact is named `fabric-acceptance` and carries no identifier of its own because the reserved formats do not include an acceptance record.
- Length: 6,447 words of prose by my count (tables, code and headings excluded).
