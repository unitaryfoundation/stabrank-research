---
id: S2763
aliases: [S2763]
kind: theorem
title: "Downward-induction swap-dimension and max-column-class pruning eliminating the swap-heavy branch"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2420, S2421, S2422, S2560, S2562, S2567, S2760, S2761, S2762]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, downward-induction, swap-heavy-branch, column-multiplicity, outside-layer-vanishing, reed-muller]
superseded_by: S4134
statement_sha: 36e1beaa17661eff
---

## Statement

In the setting of `S2762`, let $\mu_0 \ge 1$ be an integer, and define for $1 \le m \le \mu_0 + 1$:
$$d_{\mathrm{cut}}(m) := T_* + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
Let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed active subset whose proper flat-closed supersets $T' \supsetneq T$ meeting $(A_T \setminus U_{\le T_*})$ satisfy $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}(|T|+1)$ (which holds in particular whenever $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$ under `S2422`). Then:

1. **(Pointwise Zero-Support Kernel and Swap-Dimension Cap Without Binomial Overhead):** For every active in-layer cell point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0) \subseteq A_T$ and zero-support even-swap subflat $E_{\mathrm{pair}}^{(0)}(x_0) \subseteq A_T$ satisfy
   $$\dim E_{\mathrm{pair}}^{(0)}(x_0) \le \dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}(|T|) - 1 < d_{\mathrm{cut}}(|T|),$$
   without requiring any $2^{d - 3|T| - 1} > D_k(d)$ threshold on $E_{\ker}^{(0)}(x_0)$.

2. **(Unconditional Cap on $s_0(A_T)$, $d_{\mathrm{pair}}(A_T)$, and $s_{\max}(A_T)$ on Non-Empty Cells):** Whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, the intersection flat $A_T$ satisfies
   $$s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}(|T|) + k - 1, \qquad d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}(|T|) + k - 1, \qquad s_{\max}(A_T) \le d_{\mathrm{cut}}(|T|) + k.$$

3. **(Elimination of the Swap-Heavy Branch in `S2562` and `S2567` at Fixed $k \in \{3, 5\}$):** For every flat-closed $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and $\dim A_T \le D_t$ (where $D_t = d_{\mathrm{cut}}(|T|)$ under `S2422(2)`), the decoupled layer bound `S2562(1)` collapses to
   $$|A_T \cap \Lambda_k| \le \binom{d_{\mathrm{cut}}(|T|) + k - 1}{k} \mathbf{1}_{0 \in A_T} + \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right)\big(d_{\mathrm{cut}}(|T|) + k\big)\right) D_{k-1}(D_t) = O_{k, \mu_0}\!\big((\log n)^k\big),$$
   which is $O_{\mu_0}((\log n)^3)$ at $k = 3$ and $O_{\mu_0}((\log n)^5)$ at $k = 5$.

## Description

Eliminates the swap-heavy branch ($s_{\max}(A_T)$ or $d_{\mathrm{pair}}(A_T)$ large) in `S2562` and `S2567` on all active Venn cells $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Because $E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$ has size $1$ (`S2761`), applying the Reed-Muller minimum distance bound (`S2421`) directly on $E_{\ker}^{(0)}(x_0)$ forces $\dim E_{\ker}^{(0)}(x_0) < d_{\mathrm{cut}}(|T|)$ and hence $s_{\max}(A_T) \le d_{\mathrm{cut}}(|T|) + k = O_{k, \mu_0}(\log n)$.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 4, Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N09.md`, under this card.

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Wrong. Clauses 1, 2 and the displayed bound of 3 hold. The tail $O_{k,\mu_0}((\log n)^k)$ needs $T_*,\log M=O(\log n)$, not sealed: $\mathbf 1_{\mathbb F_2^n}$ minus off-layer singletons gives $\binom n3$ at $k=3$. |
- 2026-10-30 Round 36 N09: the tail in log n of clause 3 fails, explicit example with $\binom{n}{3}$ points at $k=3$; clauses 1, 2 stand in S4134; attacks/round36-referee/Z6-report.md.
