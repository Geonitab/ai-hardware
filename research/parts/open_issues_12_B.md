# Open issues, Chapter 12 part B (software stack, portability, lock-in)

Date 2026-12-04. Numbers 1226 to 1259 used; 1260 free.

## Could not open or verify (not recorded as claims)

1. MLCommons primary results. `mlcommons.org` returned HTTP 403 (Cloudflare challenge) to curl and WebFetch, and `gh` has no access to `mlcommons/inference_results_v6.0` or `_v6.1`. All MLPerf figures in the ledger (12B-28, 12B-29) are AMD's own statements about audited results (E4), not E1. The writer or integrator needs the official result tables (mlcommons.org visualizer or the GitHub results repositories) to check every ratio, and to read the NVIDIA, Google and other non-AMD submissions in v6.0 (1 April 2026) and v6.1 (16 September 2026). Not recorded: participation figures (30 organisations, 486 results), NVIDIA Vera Rubin NVL72 preview results, Intel and Nebius claims; seen only in search snippets.
2. MLPerf Training v6.0 and v6.1 (AMD blogs returned 503 and were not read). No Training results recorded; Chapter 12 has no audited training-side portability evidence from this part.
3. NCCL against RCCL. The RCCL page I read does not state NCCL API compatibility or a licence. I found no primary source on measured RCCL against NCCL scaling. Needs the RCCL README or licence file and an independent collective benchmark (the December 2024 SemiAnalysis article covers collectives but its network section was paywalled).
4. cuDNN and cuBLAS, ROCm library equivalents (hipBLASLt, MIOpen), SYCL/oneAPI specification versions, JAX documentation, torch.compile/Inductor documentation (the 2.15 page returned empty, the stable URL 404), ChipsAndCheese analyses, and Hugging Face or academic ROCm-versus-CUDA LLM comparisons were not opened. The brief asked for them; the one search for arXiv ROCm versus CUDA LLM studies returned only vendor blogs, a SemiAnalysis article and an unreviewed GitHub report. No peer-reviewed LLM-specific performance-portability study was found. The only peer-reviewed portability study recorded (12B-20, 12B-21, 12B-44) measures HPC proxy applications.
5. Competition authorities. Only the French sector opinion 24-A-05 was verified from the primary PDF. Not verified: the reported French Autorité investigation or statement of objections against Nvidia (July 2026, PYMNTS and Le Monde Informatique only), the 2026 Autorité opinion 26-A-05 (17 July 2026, on AI agents; only a snippet), US DOJ (Fortune article read; it does not mention CUDA), China SAMR (late 2024), the DOJ and the Groq deal, and any European Commission or CMA statement (nothing found). Do not state any of these as fact in the chapter.
6. Anthropic's delivery of the TPU capacity announced on 23 October 2025 is unverified; the statement is a plan.
7. Status of the PyTorch/XLA repository after 15 November 2026 not checked; ROCm release notes read only to character 100,000 of 204,531; InferenceX v2 read to 100,000 of 129,039 characters.
8. ZLUDA: the README names no maturity level, supported GPUs or benchmark; its history (AMD funding, withdrawal, later relaunch) is undocumented in what I read and is not recorded. SCALE: licence and price not stated on the page.
9. Directive 2014/24/EU and open-source support in tenders were not part of my brief slice and were not opened; the writer should use `fetch_eu_law` for that.
10. Quotes marked † in the ledger came from the fetch tool's extraction, not from a raw copy of the page (the EULA, FlashAttention-3 abstract, French opinion, TorchTPU post, SGLang README and vLLM LICENSE quotes were read from raw text or the PDF and are exact). Recheck the daggered ones before print.

## Conflicts and surprises

- vLLM's installation documentation lists no TPU, AWS Neuron or Ascend backend, while the vllm.ai home page lists them (12B-03 against 12B-05). "Supported hardware" depends on which page is read; out-of-tree plugins explain part of the difference but I did not confirm which backends are in-tree.
- PyTorch/XLA, long the standard route for PyTorch on TPU, is deprecated as of this retrieval and replaced by TorchTPU (open-sourced October 2026). Text written from 2024 or 2025 knowledge (PyTorch/XLA as the TPU path) is out of date. The TorchTPU post is Google and Meta's own account and the replacement is two months old.
- The ROCm release is now numbered "ROCm Core SDK 10.2.0" (18 November 2026), not 7.x; the release notes do not explain the jump. Check naming before the chapter says "ROCm 7".
- SemiAnalysis tests of AMD software span "out of the box training is impossible" (December 2024) to "AMD SGLang disaggregated FP8 matches NVIDIA" (February 2026). AMD's MLPerf figures (12B-29) show a 28% and 38% gain on unchanged hardware within one cycle. Taken together: the gap is real but time-dependent, so the chapter must date every statement about software maturity.
- TensorRT-LLM is mostly Apache 2.0 but ships some kernels as NVIDIA-licensed binaries; "open-source engine" does not mean fully open kernels.
- The Anthropic announcement and the TorchTPU, Neuron and Hugging Face material are all company-authored. No independent audit of porting effort (engineer-months, performance after porting) was found. This is the weakest part of the chapter's evidence base on lock-in.

## Summary of findings (10 lines)

1. Frameworks do abstract the hardware at the API level: PyTorch, vLLM and SGLang list five to ten backends each; TorchTPU and AWS Neuron claim device-string swaps. Support is documented; efficiency parity is not.
2. Strongest evidence: the CUDA EULA clause text (E2), the French opinion 24-A-05 text (E2), the Davis et al. portability study (E2, HPC only), the open InferenceMAX/InferenceX measurements (E1, analyst-run, partly paywalled).
3. Efficiency gap, dated: B200 clearly ahead of MI355X for Llama 70B FP4 in October 2025 (E1); AMD matches NVIDIA on FP8 disaggregated SGLang in February 2026 but not when disaggregation, wide-EP and FP4 are combined (E1/E5).
4. Software moves faster than hardware: AMD reports +28% and +38% on the same eight MI355X in under six months (E4, unverified against MLCommons tables).
5. Below the framework, lock-in is real and documented: CUDA-specific kernels (FlashAttention-3 for Hopper, E2/E3), proprietary TPU ISA (E4), kernel DSLs that differ per vendor (Pallas, Helion, Triton), NVIDIA binary kernels in TensorRT-LLM (E2).
6. Counter-position at its best: Anthropic documents three chip platforms (E4), vLLM, SGLang, Triton, OpenXLA and UXL are open and multi-vendor, and TorchTPU, Neuron and ROCm all track upstream PyTorch; portability cost has fallen sharply since PyTorch/XLA (2020).
7. The same sources also show why that is incomplete: Hugging Face's TPU port still shows residual failures ("not all green yet"), AMD's vLLM was a fork in early 2026 (analyst), HIPIFY does not translate libraries.
8. No regulator finding on CUDA exists in what I verified; the French text records concerns and a "position prépondérante" in components, not an infringement. The CUDA EULA clause bears on translation of SDK output; its legal effect is not assessed.
9. Weakest evidence: MLPerf figures (vendor-reported, official tables blocked), ZLUDA and SCALE claims (self-reported), all migration-effort statements (vendors), press reports on antitrust probes.
10. Brief claim contradicted or at risk: "frameworks abstract the hardware" holds for API coverage but is not supported for performance without vendor engineering; and the common premise that PyTorch/XLA is the TPU route is out of date.
