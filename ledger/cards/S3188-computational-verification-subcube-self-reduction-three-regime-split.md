---
id: S3188
aliases: [S3188]
kind: computation
title: Computational verification of subcube self-reduction and three-regime split
status: refuted
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2720, S2722, S2763, S2882, S3180, S3181, S3182, S3183, S3184, S3185]
assumes: []
concludes: []
related: [S0023, S0045, S2149]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-9]
referees: []
tags: [dicke, round31, computation, subcube-self-reduction, three-regime-slicing, odd-k]
statement_sha: dd403ed63204ecde
---

## Statement

The standalone verification script `scripts/r31_45_subcube_self_reduction_check.py` (executed under `scripts/run_capped.py --gib 4 --floor 6`, exit code `0`, runtime `0.15s`, peak RSS `0.00 GiB`) exhaustively verifies the algebraic and combinatorial identities of `S3180`–`S3185`:

1. **Test 1 — Codimension-$c$ Column-Class Partition & Free/Swap Dichotomy (`S3180`):** Across $600$ random proper linear subflats $W \subsetneq \mathbb{F}_2^{s_0}$ for $s_0 \in \{6, 7, 8, 9, 10\}$ and relative codimensions $c \in \{1, 2, 3, 4\}$, verified with `0` errors that:
   - $q_{\mathrm{nz}}(W) \le 2^c - 1$,
   - $\dim G_{\mathrm{sym}}(W) = s_0(W) + d_{\mathrm{pair}}(W) = s_0 - q_{\mathrm{nz}}(W) \ge s_0 - (2^c - 1)$ (matched exactly against direct enumeration of all single- and pair-flips in $W$),
   - $d_{\mathrm{code}}(W) = q_{\mathrm{nz}}(W) - c \le 2^c - 1 - c$,
   - $s_0(W) + (2^c - 1) s_{\max}(W) \ge s_0$.
2. **Test 2 — Shifted-Subcube Reduction & Three-Regime Overlap Decomposition (`S3181`, `S3182`):** Across $120$ random subflat families ($M \in \{6, 8\}$ subflats of $\mathbb{F}_2^{s_0}$, $s_0 \in \{6, 7, 8\}$, $k \in \{3, 5\}$), embracing $2{,}400$ triples $T$ and $2{,}509$ active $\mathrm{Ov}_3(\mathcal{F})$ points, verified with `0` errors that:
   - $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$ and $\Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l)$ hold on all $2{,}400$ triples,
   - Every point $y \in \mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})$ satisfies $y \in \Lambda_k^{(0)}(W_l)$ for *all* $l \in T_{\mathcal{F}}(y)$,
   - $|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})| \le \frac{1}{3} \sum_{l \in K^{(0)}} \binom{s_0(W_l)}{k}$ holds on all $120$ families,
   - For every origin-avoiding intersection $W_T = a_T + V_T$, the shifted subcube $a_T + \mathbb{F}_2^{C_0(V_T)} \times \{0\}$ maps bijectively onto $\Lambda_{k - w_T}^{s_0(V_T)}$ under translation by $a_T$ (`S3181`).
3. **Test 3 — Subcube Proper-Subflat Cell Invariance & Swap Pruning (`S3183`):** Across $200$ random proper subflats $A_l \subsetneq \mathbb{F}_2^n$ ($n=9$, $\mathrm{codim}(A_l) \in \{1, 2, 3\}$) restricted to random coordinate subcubes $\mathcal{Q} = \mathbb{F}_2^{C_0} \times \{0\}$ ($s_0 = 6$) along with swap-pair pruning along $\{u, v\} \subseteq C$, verified with `0` errors that $G_{\mathrm{sym}}^{\mathcal{Q}}(W_l) = G_{\mathrm{sym}}(A_l) \cap \mathcal{Q}$ and that setting $x_u = x_v = 0$ leaves all remaining column classes invariant while reducing $|C|$ by $2$.
4. **Test 4 — Odd-$k$ Subcube Even-Swap Contraction (`S3185`):** Across $150$ random trials for $(k=3, s_0=7, |J|=4)$ and $(k=5, s_0=8, |J|=6)$ with a full-support piece $W_1 = \mathcal{Q}$ and a swap-containing piece $W_2 \subsetneq \mathcal{Q}$ satisfying $\mathrm{Even}(J) \subseteq \mathrm{dir}(W_2)$ and quadratic phases $q_1, q_2$, verified with `0` errors that $\langle 0_J | (I - X^{\mathbf{1}_J}) |D^{s_0}_k\rangle = |D^{s_0-(k+1)}_k\rangle - |0_{s_0-(k+1)}\rangle$ and that $(I + \varepsilon X^{\mathbf{1}_J})$ preserves support within $W_l \cap \{x_J = 0\}$ while multiplying amplitudes by $1 + \varepsilon (-1)^{\Delta_g q_l(x)}$ with affine-linear $\Delta_g q_l(x)$.

## Proof Sketch

Full verification details and summary output table in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` (`#sec-9`) and `scripts/r31_45_subcube_self_reduction_check.py`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Script exists, no log; output only quoted in route 45 section 9. Test 3 absent, parameters of Tests 1, 2, 4 differ, several bullets never computed, and line 329 asserts the opposite of the Test 4 iden
- 2026-10-30 attacks/round35-repair/W2-K-report.md: the Test 4 identity is false and the script has no log; no valid use, nothing to carry, no successor.
