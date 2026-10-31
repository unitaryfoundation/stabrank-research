---
id: S2543
slug: hull-dimension-refinement-of-depth-energy-inequality
kind: theorem
title: "Hull-Dimension Refinement of the Per-Piece Depth-Energy Inequality Eliminating S1142 Phantom Pieces"
priority: high
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
agent: 04
tags: [dicke, second-layer, depth-energy, layer-hull, S1142-compression]
uses: [S1120, S1121, S1142, S2541]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
date: 2026-10-22
superseded_by: S4102
statement_sha: c76a77f3b20bcb47
---

## Statement
Let $D^n_k = \sum_{l=1}^M \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition of $D^n_k$ ($k \ge 2$). For each piece $l$, let $A_l^{(k)} = \mathrm{aff}(A_l \cap \Lambda_k)$ be its $k$-th layer hull of dimension $d_l^{(k)} = \dim A_l^{(k)} \le d_l$ (with $d_l^{(k)} = -1$ and $D_k(-1)=0$ when $A_l \cap \Lambda_k = \emptyset$). Fix any threshold $a \in \mathbb{N}$ and define $U_{\le a+k} = \bigcup_{l : d_l \le a+k} A_l$ and $\delta_l = \max(0, \mathrm{codim}_{A_l}(\mathrm{aff}(A_l \setminus U_{\le a+k})) - (a+k+1))$ as in `S1120`–`S1121`.
1. **(Hull-Clipped Per-Piece Closure Bound)**: For every piece $l$, the residual $(A_l \setminus U_{\le a+k}) \cap \Lambda_k$ is contained in the affine flat $B_l^{(k)} := \mathrm{aff}(A_l \setminus U_{\le a+k}) \cap A_l^{(k)} \subseteq A_l^{(k)}$ of dimension at most $\min(d_l^{(k)}, a+k+1+\delta_l)$, and
   $$h_{A_l}(k) = h_{A_l^{(k)}}(k) \le D_k\Bigl(\min\bigl(d_l^{(k)},\; a + k + \delta_l\bigr)\Bigr).$$
2. **(Hull-Dimension Depth-Energy Inequality at $k=2$ & Elimination of `S1142` Phantom Pieces)**: At $k=2$,
   $$\binom{n}{2} \le \sum_{l=1}^M D_2\Bigl(\min\bigl(d_l^{(2)},\; a + 2 + \delta_l\bigr)\Bigr) = \sum_{l \in L_{\mathrm{hull}}} D_2\bigl(d_l^{(2)}\bigr) + \sum_{l \in H_{\mathrm{hull}}} D_2\Bigl(\min\bigl(d_l^{(2)},\; a + 2 + \delta_l\bigr)\Bigr),$$
   where $L_{\mathrm{hull}} := \{l : d_l^{(2)} \le a+2\}$ and $H_{\mathrm{hull}} := \{l : d_l^{(2)} > a+2\}$. In particular, all `S1142`-type glued two-strand chain pieces (which have $|A_l \cap \Lambda_2| \le 4$ and $d_l^{(2)} \le 2$ despite arbitrarily large ambient dimension $d_l$ and depth $\delta_l$) lie in $L_{\mathrm{hull}}$ and contribute at most $D_2(2) = 4$ to the closure sum.

## Description
Since $A_l \cap \Lambda_k \subseteq A_l^{(k)}$, intersecting each intermediate flat $B_{l,r}$ and complement hyperplane $H'_{l,r}$ of the adaptive cover of `S1120` with $A_l^{(k)}$ restricts the process to the $d_l^{(k)}$-dimensional affine space $A_l^{(k)}$. Stopping as soon as $\dim(B_{l,r} \cap A_l^{(k)})$ can no longer be reduced by pieces of dimension $\le a+k$ uses at most $t_l \le \min(d_l^{(k)}, a+k+\delta_l)$ hyperplanes of $A_l^{(k)}$ (each covered on $\Lambda_k$ by a flat of dimension $\le \min(d_l^{(k)}-1, a+k)$) plus the final flat $B_l^{(k)} = \mathrm{aff}(A_l \setminus U_{\le a+k}) \cap A_l^{(k)}$ of dimension $\le \min(d_l^{(k)}, a+k+1+\delta_l)$. By `S1120`, this gives $h_{A_l}(k) \le D_k(\min(d_l^{(k)}, a+k+\delta_l))$, and summing over $l \in [M]$ yields (2). $\square$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N03.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Wrong. Sealed $\delta_l$ is not S1120's depth. At $n=6,k=2,a=1$ the decomposition $\frac12\mathbf 1_{E_6}-\frac12i^{\lvert x\rvert}\mathbf 1_{E_6}-\mathbf 1_{\{1^6\}}+\dots$ gives $15\le14$ and $\dim B=5>4$. |
- 2026-10-30 Round 36: both inequalities fail at $n=6$, $k=2$, $a=1$ (referee N03); S4102 keeps the trivial parts only. See attacks/round36-referee/Z3-report.md.
