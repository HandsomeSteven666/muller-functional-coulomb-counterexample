# PC-90884: redacted discovery-trajectory record

**Result:** A Unit-Nuclear-Charge Counterexample to the Müller Energy Lower-Bound Conjecture  
**Author:** Xiuzhi Yang  
**Problem:** Physics Commons PC-90884, solution issue [#10341](https://github.com/OpenRSI-Foundation/physics-commons/issues/10341)  
**Original manuscript:** [DOI 10.5281/zenodo.24884935](https://doi.org/10.5281/zenodo.24884935), [fixed manuscript and checks](https://github.com/HandsomeSteven666/muller-functional-coulomb-counterexample/tree/0571ecc51f68f479406493b00cc8020e32f4d405)

## Record provenance and coverage

- Tool/harness: ChatGPT; Python for finite-dimensional exact calculation and numerical diagnostics. The exact model identifier and reasoning setting of the December 4–5 conversation cannot be ascertained from the recovered visible research exchanges; the public manuscript states that ChatGPT assisted the derivations.
- The historical events below use the recorded UTC message timestamps from the original ChatGPT research conversation, not the date on which this document was assembled. The available visible exchanges run from 2026-12-04T15:58:45.599783Z to 2026-12-05T02:31:07.648576Z. The author supplied the research objective and continuation/review instructions; ChatGPT generated the reported mathematical work. We do not represent the work as manual-only.
- This is a **partial, redacted historical trajectory**, not a raw provider session export. The original user instructions are retained (with English translations); assistant-response events are editorial descriptions of the contemporaneous visible research reports, with key reported results and historical artifact names. The reports state the searches and computations performed. Complete per-tool timestamps, original search outputs, unpublished intermediate file contents, and non-visible model computations are not available in the recovered record. No missing event or timestamp has been invented.
- Private conversation identifiers, local storage locations, unrelated conversations, internal interface citation markers and private/personal information are omitted. The public pinned manuscript and verification files below permit independent checking of what is currently claimed. The finite checks do not establish the complete analytic proof.

## Recorded discovery and review events (UTC)

### 1. Initial problem and scope; first unsuccessful route to the original infimum inequality

**Author instruction (recorded 2026-12-04T15:58:45.599783Z; original and English translation)**

> 完整解决Müller 能量下界猜想，推进直至完整闭合，注意在文献检索的时候除了原来的预印本或者什么别的期刊，也要充分调用github上可能的数学手稿，但是要标注情况。继续推进解决全局问题，此外如果你在推进过程中需要用到用到一些AI近期的数学成果，比如OpenAi或者anthropic的相关定理，不用考虑是否与同行评议，最后标注即可。

English translation: Solve the Müller energy lower-bound conjecture completely and continue until closure. In the literature search, use GitHub mathematical manuscripts as well as preprints and journals, identifying their status. If recent mathematical results by AI groups, such as OpenAI or Anthropic, are useful, use them without requiring peer review, but identify them in the final write-up.


**2026-12-04T16:10:28.042295Z — ChatGPT research report.**

The original Frank–Lieb–Seiringer–Siedentop problem was identified as comparing the two full energy infima of the unshifted Müller functional and the exact physical-spin Coulomb Hamiltonian. The report explicitly distinguished that problem from a pointwise comparison at a prescribed reduced density matrix. The first construction adapted Seiringer's published three-particle Wigner–Yanase coefficient witness to physical electrons, with a finite quantitative Coulomb error bound, thereby reporting a failure of a universal pointwise lower-bound approach. However, a different admissible density matrix could have lower Müller energy. Hence this route did **not** settle the actual physical-spin ground-energy problem. The report also described a separate arbitrarily large spin-multiplicity extension using a bosonic Coulomb gas upper bound and rational positive point charges; this was not a fixed physical-spin counterexample.

The contemporaneous report referred to the working files `muller_energy_comparison_report.md` and `muller_exact_certificate.py`. These names are evidence from the visible report, not a claim that the original working versions have been recovered.

### 2. From pointwise failure to the full physical-spin minimum; positive-real-charge limitation

**Author instruction (recorded 2026-12-04T16:32:31.257093Z; original and English translation)**

> 继续攻克剩余问题，争取交付完整证明或反例

English translation: Continue attacking the remaining problem, aiming to deliver a complete proof or counterexample.


**2026-12-04T17:02:01.132047Z — ChatGPT research report.**

The next report proposed a strict energy-infimum counterexample for three electrons with two physical spin states and a finite set of distinct fixed nuclei carrying positive real charges. It stated the limitation explicitly: it had not proved integer-charge, neutral-system or single-nucleus failure. The reported route used the finite two-region/three-spatial-label/two-spin model, convexity and a supporting hyperplane to make the selected reduced density matrix a global Müller minimizer, then a genuine three-electron trial state with lower energy. Three thin layers and localized even/odd Dirichlet double-well eigenfunctions were used to implement the one-particle matrix (tunnelling and a small asymmetric deformation). The report claimed a continuous-space reduction with errors kept below a strict gap; 23 exact finite symbolic checks were reported for the finite part, not as certification of the continuum limit.

The report referred to `muller_coulomb_counterexample_proof.md` and `muller_ground_energy_certificate.py`. The earlier arbitrary-positive-charge restriction was left visible in the result.

### 3. Unit-nuclear-charge transfer; the theorem submitted to PC-90884

**Author instruction (recorded 2026-12-05T01:36:02.834787Z; original and English translation)**

> 现在我们已经有了很多有意义的阶段性突破了，让我们继续推进猛猛干，争取全局问题闭合，其它要求不变

English translation: We now have multiple meaningful intermediate advances. Keep working hard towards closure of the global problem; all other requirements remain unchanged.


**2026-12-05T02:03:01.538786Z — ChatGPT research report.**

The report claimed to remove the positive-real-charge limitation by a constructive existence argument with every fixed nuclear charge exactly one. It retained the same three-electron physical-spin finite model, thin-layer/dumbbell realization and nonlinear full-space spectral truncation. Its proposed new step used a fixed smooth region and its positive capacitary surface measure to create a confining potential. Simultaneous integer approximation was used to bring patch charge errors to zero; subdivision into equal-mass cells and tensor-product two-point Gauss cubature gave four equal weights per cell, hence unit charges. The reported proof selected parameters in an ordered sequence and compared the full continuum infima, rather than a truncated matrix-only comparison.

The reported lower-band truncation error was of higher order than the surviving gap. The contemporaneous report named `muller_unit_charge_counterexample_proof.md` and `muller_unit_charge_certificate.py`, stating 52 exact finite-model/cubature checks passed. It explicitly said those checks were not formal proof of the complete analytic argument and that external peer review had not occurred. The current manuscript contains this theorem, its limitations and the supporting checker.

### 4. Adversarial review and mechanism; residual limitations

**Author instruction (recorded 2026-12-05T02:08:39.894122Z; original and English translation)**

> 现在进行一轮攻击性审查，对已有反例和相关结论，查看是否真的成立，最好能进一步探讨反例产生的原因

English translation: Now perform an adversarial review of the existing counterexample and related conclusions, check whether they really hold, and if possible investigate the mechanism producing the counterexample.


**2026-12-05T02:31:07.648576Z — ChatGPT research report.**

The visible review report retained the proposed main theorem while identifying points requiring clearer justification, and stated a mechanism in terms of the difference between the true regional particle-number variance and Wigner–Yanase skew information of the one-particle marginal. It reconstructed the entire 220-dimensional three-electron sector of the 12-dimensional orbital-spin model using creation and annihilation operators, including the fermionic signs, then compared against the analytical block decomposition. It reported 46 exact identity checks and separate numerical diagnostics. The reported finite-model energy gap between the Müller minimum and the explicit trial witness was about 0.019278664639 in the normalized units and was bounded below by 1/60 analytically. The report described additional checks on thin-layer coefficient errors, vanishing tunnelling splitting, and the continuum/unit-charge transfer.

The public manuscript's adversarial revision specifies the further clarifications: complex gradient directions, Sobolev limits at the collapsing neck, weighted resolvent bounds, regular surface charts, cross-patch node separation and trace preservation. These are reported review steps, not independent external peer review or proof-assistant verification. The final assertion is for some finite non-neutral fixed configuration of distinct unit-charge nuclei; it does not assert specified numerical nuclear coordinates, a single nucleus, neutrality, or an energy ordering after independently optimizing the nuclear geometry.

## Documented searches and sources

The search record is corroborated by Appendix B of the pinned manuscript (the citations below reflect the manuscript's own contemporaneous source audit, not a new search represented as historical tool output).

- Original open problem: Frank, Lieb, Seiringer and Siedentop, [arXiv:0705.1587](https://arxiv.org/abs/0705.1587), [journal DOI](https://doi.org/10.1103/PhysRevA.76.052517); Open Problem 2 and two-electron result.
- Seiringer, [arXiv:0704.1435](https://arxiv.org/abs/0704.1435), provided the pre-existing coefficient witness; no novelty is claimed for that witness. The distinction between the seed correlation-inequality counterexample and the min-energy counterexample is essential.
- [Wigner–Yanase](https://doi.org/10.1073/pnas.49.6.910), [Powers–Størmer](https://doi.org/10.1007/BF01645492), classical [capacitary potential theory](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/chap11.pdf), and smooth triangulation are documented in the manuscript.
- The audit records search terms including Müller/Muller/Mueller, Coulomb, functional, energy, lower bound, unit nuclei, capacitary, positive point, and scoped OpenAI/Anthropic repository searches. It records [Siedentop's 2026 manuscript](https://arxiv.org/abs/2611.18018) as a related homogeneous result, not a theorem used here.
- The audit identifies the [OpenAI continuum Coulomb manuscript](https://github.com/openai/math/tree/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026) and individual inspected Git blobs for four TeX files, plus a fixed Lean source snapshot. The final capacitary-surface and nonlinear Müller estimates are not claimed as consequences of that manuscript; the public proof addresses them independently. The audit says no additional applicable Anthropic theorem was used. Full scope details and blob identifiers are in Appendix B.
- The complete manuscript was dated December 5, 2026 and made public on December 6, before Physics Commons issue #10341. The record is [Zenodo 24884935](https://doi.org/10.5281/zenodo.24884935).

## Public materials and reproducibility

The checked version of the scientific submission is the unchanged fixed commit `0571ecc51f68f479406493b00cc8020e32f4d405`.

- [Manuscript](https://github.com/HandsomeSteven666/muller-functional-coulomb-counterexample/blob/0571ecc51f68f479406493b00cc8020e32f4d405/manuscript.md)
- [Verification scope and commands](https://github.com/HandsomeSteven666/muller-functional-coulomb-counterexample/blob/0571ecc51f68f479406493b00cc8020e32f4d405/VERIFICATION.md)
- [52 exact algebra/cubature checks](https://github.com/HandsomeSteven666/muller-functional-coulomb-counterexample/blob/0571ecc51f68f479406493b00cc8020e32f4d405/verification/muller_unit_charge_certificate.py)
- [46 exact identities and numerical diagnostics](https://github.com/HandsomeSteven666/muller-functional-coulomb-counterexample/blob/0571ecc51f68f479406493b00cc8020e32f4d405/verification/muller_finite_mechanism_independent_check_round2.py)

The calculations are the finite components described above; the continuum existence proof is analytical and not independently formalized. This record supplements the original submission; it is not a new proof or a new verification claim.
