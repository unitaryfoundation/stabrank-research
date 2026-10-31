---
id: S2143
aliases: [S2143]
kind: theorem
title: Single-cell layer closure, flat-cell dimension cap, and linear-cut slicing barrier
status: refuted
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0047, S2141, S2142, S3783, S4171]
assumes: []
concludes: []
related: [S1923, S1925, S2140, S2141, S2144]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-22]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S4231
tags: [dicke, venn-cell, cell-closure, dimension-cap, slicing-barrier, reed-muller]
lean:
statement_sha: 061d89ae936e25f2
---

## Statement

In the setting of `S2142`, for any non-empty $T \subseteq [M]$ with intersection flat $A_T = \bigcap_{l \in T} A_l$, boundary union $U_T = \bigcup_{l \notin T} (A_l \cap A_T)$, Venn cell $C_T = A_T \setminus U_T$, phase rank $\rho_T \le |T|$, and deepest relative 2-adic level $e_T = \max_{l \in T} \max(0, -v_2(c_l)) - v_2(\gcd_{l \in T} c_l)$, define
$$a_T := \lceil \log_2 \max(1, |C_T \cap \Lambda_k|) \rceil, \qquad d_{\mathrm{cap}}(T) := a_T + \min\!\left(2\rho_T + r_\lambda(T) + k,\ \left\lceil \frac{k}{2}(e_T + 3) \right\rceil - 1\right) \le a_T + 3|T| + k.$$
Then:
1. **Single-Cell Layer Closure:** If $\dim A_T \ge d_{\mathrm{cap}}(T) + 1$, then $C_T \cap \Lambda_k \subseteq \operatorname{cl}_k(U_T)$, and the layer section of $A_T$ is bounded by the subflats $A_l \cap A_T$ ($l \notin T$):
   $$|A_T \cap \Lambda_k| \le \sum_{l \notin T} D_k(\dim(A_l \cap A_T)).$$
2. **Flat-Cell Dimension Cap:** If $C_T = A_T$ (i.e., no $A_l$ for $l \notin T$ meets $A_T$) and $A_T \cap \Lambda_k \ne \emptyset$, then
   $$\dim A_T \le d_{\mathrm{cap}}(T) \le 3\rho_T + k + \lceil \log_2 D_k(\dim A_T) \rceil,$$
   which is bounded purely in terms of $(\rho_T, k)$ (or $(e_T, k)$) and independent of $n$.
3. **Linear-Cut Slicing Bound:** Let $J_T = \{l \notin T : \emptyset \subsetneq A_l \cap A_T \subsetneq A_T\}$ ($m_T = |J_T| \le M - |T|$). For each $x^* \in C_T \cap \Lambda_k$, choosing for each $l \in J_T$ an affine hyperplane $H_l \subseteq A_T$ containing $A_l \cap A_T$ and avoiding $x^*$ yields an affine subflat $F_{x^*} = \bigcap_{l \in J_T} (A_T \setminus H_l) \subseteq C_T$ through $x^*$ of dimension $\dim A_T - r_{\mathrm{cut}}(T)$ ($r_{\mathrm{cut}}(T) \le m_T$), forcing
   $$\dim A_T \le d_{\mathrm{cap}}(T) + r_{\mathrm{cut}}(T) \le 3\rho_T + m_T + k + a_T \le 2|T| + M + k + a_N.$$

## Description

Proves three structural results on individual Venn cells $C_T$ of a Dicke decomposition:
(1) When $\dim A_T > d_{\mathrm{cap}}(T)$, combining the atom-level polynomial $B_T$ (`S2142`, where $O_T \setminus U_T = C_T \cap \Lambda_k$) or the 2-adic constancy of $\sum_{l \in T} c_l \tau_l$ on $C_T$ with `S1921` (`S0047` + `S1901`) forces every point of $C_T \cap \Lambda_k$ to lie in the $\operatorname{RM}(k, A_T)$-closure $\operatorname{cl}_k(U_T)$ of the boundary union $U_T = \bigcup_{l \notin T} (A_l \cap A_T)$, and `S1920` bounds $|A_T \cap \Lambda_k|$ by the sum of $D_k(\dim(A_l \cap A_T))$.
(2) Any flat cell ($U_T = \emptyset$) meeting $\Lambda_k$ has dimension capped at $3\rho_T + O(k \log(\rho_T + k))$, completely independent of $n$.
(3) Slicing $A_T$ by one affine cut per non-empty proper boundary flat $A_l \cap A_T$ produces a pure subflat $F_{x^*} \subseteq C_T$, yielding an unconditional linear dimension cap $\dim A_T \le 3\rho_T + m_T + k + a_T$ and showing why naive single-cell slicing cannot eliminate $m_T$ without global Möbius cancellation (`S2144`).

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 2.2, Theorem 2.2).

**Referee Note (`29-referee-24-layer-protrusion.md`):** In $e_T$, the valuation is in $\varpi$-units ($-v_\varpi(c_l)$) matching `S0052`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N49.md`, under this card.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 refereed with minor notation clarification by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.1). Status set to refereed.
- 2026-10-30 2-adic branch is closure on $A_T$ off $U_T$, S3783, proved at $k\ge2$ only; Lemma 2.1 is S4171(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Wrong. Fails at $k=1$, which route and setting allow: a flat cell of dimension $3$ through $e_1$ with $a_T=0$, $e_T=3$, $d_{\mathrm{cap}}=2$. Every clause stands at $k\ge2$ via S3783. |
- 2026-10-31 Fails at $k=1$: a 3-flat through $e_1$ with $d_{\mathrm{cap}}=2$, attacks/round36-referee/referee-N49.md. All clauses stand at $k\ge2$ in S4231; attacks/round36-referee/Y7-report.md.
- 2026-10-31 Route 24 Theorem 2.2 never invokes S2102; the Smith step is local to the cell; attacks/round36-referee/Y8-report.md.
