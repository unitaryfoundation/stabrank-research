---
id: S3280
kind: theorem
status: deprecated
referees: []
title: Ambient-Subflat Zero-Crosstalk 4-Cell Elimination Closing the Low-Hull / High-Flat Gap on Ov4 \ Ov5
tags:
  - dicke-state
  - stabilizer-rank
  - zero-crosstalk
  - overlap-4
  - ambient-subflat
  - k7
uses:
  - S0425
  - S2260
  - S2462
  - S2464
  - S2663
  - S2903
  - S2941
  - S2943
  - S3000
  - S3100
  - S3102
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3640
statement_sha: c210966ec76b5f26
---

# S3280: Ambient-Subflat Zero-Crosstalk 4-Cell Elimination Closing the Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$

## Statement

Let $k \ge 5$ be odd with $v_3(k) = 0$ (in particular $k \in \{5, 7\}$), let $e_{\mathrm{sh}} \ge 0$, and let $T_*^{(4)} := a_N + 21 + e_{\mathrm{sh}} + 4 = O(\log n)$. For each deep quadruple $Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ and each relative parity vector $a = (a_2, a_3, a_4) \in \mathbb{F}_2^3$, define the ambient relative-phase subflat
$$A_{Q, a} := \bigl\{x \in A_{1234} : \bigl(\lambda_{l_1}(x) - \lambda_{l_2}(x),\, \lambda_{l_1}(x) - \lambda_{l_3}(x),\, \lambda_{l_1}(x) - \lambda_{l_4}(x)\bigr) = a \pmod 2\bigr\} \subseteq A_{1234},$$
and let $\Omega_{Q, a}^\circ := (C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}) \cap A_{Q, a}$ with affine hull $F_*(Q, a) := \operatorname{aff}(\Omega_{Q, a}^\circ) \subseteq A_{Q, a}$. Then:

1. **Exact Ambient-Subflat Isolation and Zero Crosstalk outside $\operatorname{Ov}_5(H_{\mathrm{deep}})$**:
   Every non-empty $A_{Q, a}$ is an affine flat of dimension $\dim A_{Q, a} = \dim A_{1234} - r_Q \ge \dim A_{1234} - 3$ (and $\ge \dim A_{1234} - 2$ on active coupled fibres by `S2943(2)`) satisfying:
   - $\Omega_{Q, a}^\circ = (C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}) \cap A_{Q, a}$;
   - $A_{Q, a} \cap A_{Q, a'} = \emptyset$ for all $a \ne a'$ in $\mathbb{F}_2^3$;
   - For every $Q' \in \binom{H_{\mathrm{deep}}}{4} \setminus \{Q\}$ and every $a' \in \mathbb{F}_2^3$,
     $$A_{Q, a} \cap (C_{Q'}^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}) = \emptyset \quad \text{and} \quad A_{Q, a} \cap A_{Q', a'} \subseteq A_{Q \cup Q'} \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}}).$$

2. **Ambient-Subflat Real-Phase Replacement at Zero Closure Cost**:
   On all of $A_{Q, a} \cap \Lambda_k$, $\sum_{r=1}^4 c_{l_r} i^{\lambda_{l_r}(x)} = C_{Q, a} i^{\lambda_{l_1}(x)}$ with $C_{Q, a} = c_{l_1} + \sum_{r=2}^4 (-1)^{a_r} c_{l_r}$. Whenever $\dim A_{Q, a} > T_*^{(4)}$, the single-flat real-phase replacement (`S0425`, `S2260`, `S2462(2)`, `S2464`, `S2903(1)`, `S2663`, `S3100`) applies directly to the ambient flat $A_{Q, a}$ at 2-adic depth $\le e_{\mathrm{sh}} + 4$ (and $\le e_{\mathrm{sh}} + 2$ whenever $\rho(Q) \le 3$ or $Q$ is non-$H_4$).

3. **Closure of the Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$**:
   Every 4-cell slice $\Omega_{Q, a}^\circ$ with $\dim A_{Q, a} > T_*^{(4)}$—including every slice with $\dim F_*(Q, a) \le T_*^{(4)} < \dim A_{Q, a}$—is eliminated at **zero weight-$k$ closure cost** without modifying any other 4-cell slice outside $U_{\le T_*^{(4)}} \cup \operatorname{Ov}_5(H_{\mathrm{deep}})$.

## Proof Sketch

Extends `S3000` from 3-cells to 4-cells (`S2941`). The parity relations $\lambda_{l_r}(x) \equiv \lambda_{l_1}(x) + a_r \pmod 2$ hold on the entire ambient flat $A_{Q, a}$, and any intersection $A_{Q, a} \cap A_{Q', a'}$ with $Q' \ne Q$ lies inside $A_Q \cap A_{Q'} = A_{Q \cup Q'} \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}})$. See Theorem 1.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: (1) correct; (2) mod-2 parity does not fix the mod-4 phase; depth bound not in S2941; threshold below S2941(3) for $e_{\mathrm{sh}}\ge1$
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: (1) is S3260(1) plus S2940(1),(2), (2) is false as written, (3) is S3640.
