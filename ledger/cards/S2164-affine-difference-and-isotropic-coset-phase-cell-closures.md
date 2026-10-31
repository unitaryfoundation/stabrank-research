---
id: S2164
aliases: [S2164]
kind: proposition
title: Affine-difference phase-cell closure V^pcell and isotropic-coset closure V^icell
status: refuted
priority: normal
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100, S0423, S0424, S0663, S0710, S0741, S1909, S2163]
assumes: []
concludes: []
related: [S1908, S2160, S2220, S2221, S4242]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md]
superseded_by: S4242
tags: [phase-cell, isotropic-subspace, two-strand-chains, S1908, S1909]
statement_sha: 5a629201018d100c
---

## Statement

In the setting of `S2163`, for each nonempty affine-phase cell $A_{T, a}$:
1. **(Affine-difference phase-cell closure $V^{\mathrm{pcell}}$):** Let $\mathcal{L}_{T, a} = \mathrm{span}_{\mathbb{F}_2}\{q_l|_{A_{T, a}} : l \in T\} \cap \mathrm{Aff}(A_{T, a})$ ($\dim \mathcal{L}_{T, a} \le |T| \le \mu$). Partitioning each $A_{T, a}$ into the level subflats $A_{T, a, c}$ of $\mathcal{L}_{T, a}$ defines an $n$-free spanning set $B^{\mathrm{pcell}}$ of size $|B^{\mathrm{pcell}}| \le \mu 4^\mu N$ such that:
   - on every sub-cell $A_{T, a, c}$, any two distinct surviving phases have non-affine quadratic difference $q_l \oplus q_{l'} \notin \mathrm{Aff}(A_{T, a, c})$ (polar rank $2r \ge 2$); and
   - on all two-strand sign chains (`S0663`, `S1909`), $e(V, B^{\mathrm{pcell}}) = 0$ ($L_V \subseteq L_{B^{\mathrm{pcell}}}$).
2. **(Isotropic-coset phase-cell closure $V^{\mathrm{icell}}$):** On each flat phase-cell $A_{T, a}$, let $U_{T, a} \le \mathrm{dir}(A_{T, a})$ be a maximal common isotropic subspace for the polar bilinear forms $\{B_{q_l}\}_{l \in T}$, of codimension $c_{T, a}$ in $A_{T, a}$. Partitioning $A_{T, a}$ into the $2^{c_{T, a}}$ cosets $F = x_0 + U_{T, a}$ makes every $q_l|_F$ ($l \in T$) affine on $F$, so by `S0424` every coset span $V_F = \mathrm{span}_K\{(-1)^{q_l}\mathbf{1}_F : l \in T\}$ satisfies
   $$a_{\max}(V_F) \le e_B(V_F) \le 2\lceil\log_2 \rho_F\rceil \le 2\lceil\log_2 \mu\rceil \qquad (\forall \mu \ge 1).$$
   Further refining each coset $F$ by the affine half-spaces $\{x \in F : q_l(x) = q_{l'}(x)\}$ splits $F$ into at most $2^{|T|} \le 2^\mu$ subflats on which all $q_l$ are constant, reducing the flat-cell relative exponent to $0$.

## Description

Characterises the two further refinements of `S2163`:
1. Splitting along the affine subspace $\mathcal{L}_{T, a} \subseteq \mathrm{span}_{\mathbb{F}_2}\{q_l|_{A_{T, a}}\}$ stays $n$-free ($\le \mu 4^\mu N$ generators), eliminates all affine phase differences (so two-strand chains `S0663` drop from $e(V, B^{\mathrm{cell}}) = 2$ in `S1909` to $e(V, B^{\mathrm{pcell}}) = 0$), and isolates the purely non-degenerate quadratic regime ($2r \ge 2$).
2. Splitting flat cells into cosets of a maximal common isotropic subspace $U_{T, a}$ linearises all $q_l$ simultaneously on every coset $F$, giving the exact $2\lceil\log_2 \mu\rceil$ ceiling for all $\mu \ge 1$ via `S0424` (and exponent $0$ after splitting $F$ into at most $2^\mu$ atom subflats).

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Proposition 2.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N50.md`, under this card.

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Wrong. Clause 1, first bullet fails: $B=\{1,(-1)^{x_1},(-1)^{x_1x_2}\}$ on $\mathbb F_2^2$, sub-cell $\{x_1=1\}$, $q_1\oplus q_3=x_2$ is affine. Clause 2's "all $q_l$ constant" also fails literally. |
- 2026-10-31 Clause 1 first bullet and clause 2 'constant' refuted by attacks/round36-referee/referee-N50.md; size, isotropic ceiling and chains stand in S4242; attacks/round36-referee/Y8-report.md.
