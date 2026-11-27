---
id: S4242
aliases: [S4242]
kind: proposition
title: Affine-difference phase-cell closure V^pcell on iterated sub-cells and at every chain length, and isotropic-coset closure V^icell with pairwise-equal atoms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S0424, S0562, S0662, S0710, S2100, S2163]
assumes: []
concludes: []
related: [S2164, S0423, S0663, S1908, S1909, S2160, S2220, S4243]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md, attacks/round36-referee/referee-N50.md]
referees: [attacks/round36-referee/referee-N115.md]
superseded_by:
tags: [phase-cell, isotropic-subspace, two-strand-chains, S1908, S1909, successor]
lean:
statement_sha: fdc46a6b86adc421
---

## Statement

In the setting of [[S2163]], with $N$ the number of index sets $\emptyset\ne T\subseteq[M]$ with $A_T\ne\emptyset$, for each nonempty affine-phase cell $A_{T,a}$:

1. **(Affine-difference phase-cell closure.)** Let $\mathcal L_{T,a}=\mathrm{span}_{\mathbb F_2}\{q_l|_{A_{T,a}}:l\in T\}\cap\mathrm{Aff}(A_{T,a})$, so $\dim\mathcal L_{T,a}\le|T|\le\mu$, let $A_{T,a,c}$ be the level subflats of $\mathcal L_{T,a}$, and put $B^{\rm pcell}=\{(-1)^{q_l}\mathbf 1_{A_{T,a,c}}:l\in T\}$ over all $(T,a,c)$. Then:
   - $|B^{\rm pcell}|\le\mu4^\mu N$, and $L_{B^{\rm acell}}\subseteq L_{B^{\rm pcell}}$.
   - If $l,l'\in T$ and $q_l\oplus q_{l'}\notin\mathcal L_{T,a}$, then $q_l\oplus q_{l'}\notin\mathrm{Aff}(A_{T,a})$.
   - There is a partition of $A_{T,a}$ into at most $2^{|T|}$ affine subflats $G$, refining the $A_{T,a,c}$, such that on each $G$ every element of $\mathrm{span}_{\mathbb F_2}\{q_l|_G:l\in T\}$ is constant or non-affine. So for $l,l'\in T$, $q_l\oplus q_{l'}$ on $G$ is constant or has polar rank $2r\ge2$. The set $B^{\rm pcell,*}=\{(-1)^{q_l}\mathbf 1_G:l\in T\}$ has $|B^{\rm pcell,*}|\le\mu4^\mu N$ and $L_{B^{\rm pcell}}\subseteq L_{B^{\rm pcell,*}}$.
   - If $B$ is a two-strand sign chain ([[S0662]]) with levels $0,\dots,L$, $L\ge1$, then $L_V\subseteq L_{B^{\rm pcell}}$, so $e(V,B^{\rm pcell})=0$.

2. **(Isotropic-coset phase-cell closure.)** On each flat phase-cell $A_{T,a}$ let $U_{T,a}\le\mathrm{dir}(A_{T,a})$ be a maximal common isotropic subspace for the polar bilinear forms $\{B_{q_l}\}_{l\in T}$, of codimension $c_{T,a}$ in $A_{T,a}$. Partitioning $A_{T,a}$ into the $2^{c_{T,a}}$ cosets $F=x_0+U_{T,a}$ makes every $q_l|_F$ ($l\in T$) affine on $F$, so by [[S0424]] every coset span $V_F=\mathrm{span}_K\{(-1)^{q_l}\mathbf 1_F:l\in T\}$ of dimension $\rho_F$ satisfies
   $$a_{\max}(V_F)\le e_B(V_F)\le2\lceil\log_2\rho_F\rceil\le2\lceil\log_2\mu\rceil\qquad(\forall\mu\ge1).$$
   Further, for $l_0\in T$ the level sets on $F$ of $(q_l\oplus q_{l_0})_{l\in T\setminus\{l_0\}}$ are at most $2^{|T|-1}$ subflats $F'$, on each of which the $q_l$ are pairwise equal up to a constant. So $V_{F'}$ is one ray, and the flat-cell relative exponent on these subflats is $0$.

## Description

Successor of [[S2164]], refuted by referee N50.

What was wrong. Clause 1 sealed that on every sub-cell $A_{T,a,c}$ any two distinct phases have non-affine difference. Restriction creates new affine differences. Counterexample: $n=2$, $\lambda_l=0$, $q_1=0$, $q_2=x_1$, $q_3=x_1x_2$, $T=\{1,2,3\}$. Then $\mathcal L_{T,a}=\{0,x_1\}$, and on $\{x_1=1\}$ the difference $q_1\oplus q_3=x_2$ is affine. Clause 2 sealed "all $q_l$ constant" on the refined subflats, which fails for $q_1=x_1$, $q_2=x_1+x_2$ on $\mathbb F_2^2$: the half-spaces are $\{x_2=b\}$ and $q_1$ is not constant there.

What changed. The parent-cell form and the iterated partition replace the first bullet. "Constant" becomes "pairwise equal up to a constant", with the count $2^{|T|-1}$. $N$ counts index sets. The chain clause holds for every $L$, and it no longer rests on the computation [[S1909]], which covers small $L$ only. Kept verbatim: the size bound and the isotropic log ceiling, which is what [[S2262]] and [[S2481]] use.

Proof. Size: $\le\mu$ phases, $\le2^{|T|}$ values of $a$, $\le2^{|T|}$ levels; each $\sigma_{l,T,a}$ is the sum of its $(-1)^{q_l}\mathbf 1_{A_{T,a,c}}$. Parent-cell form: the difference lies in the span, and $\mathcal L_{T,a}$ is the affine part of the span. Partition: split by a nonconstant affine element of the current restricted span, starting with a basis of $\mathcal L_{T,a}$. Each split lowers the dimension of the span modulo constants, and it starts at most $|T|$, so there are at most $2^{|T|}$ leaves; a level subflat is a disjoint union of leaves. Chains: in a two-strand chain every exact region has $N_T$ of rank $1$, except the top cells $T=\{B^{L-1}_a,u'^L_a\}$. The [[S2100]] inversion then gives $t_0=t-\sum_at\mathbf 1_{T^L_a\times L}\in L_{B^{\rm cell}}\subseteq L_{B^{\rm pcell}}$. On top, $t\mathbf 1_{T^L_a\times L}$ is an $R$-combination of $\mathbf 1_{H^L_a}$, $\mathbf 1_{N^L_a}$, which lie in $B^{\rm pcell}$ up to sign (N50, S2164 notes). Clause 2: a map $\Phi$ from a basis of the linear parts has full image, so [[S0424]] applies with $M=\rho_F$. On $F'$ an integral $t\in V_F$ is a constant in $R$ times one sign.

## Evidence

- `attacks/round30-structure/25-single-flat-thin-cells.md`, Proposition 2.2.
- `attacks/round36-referee/referee-N50.md`, section 2 and the notes on S2164.

## History

- 2026-10-31 created in round 36 by agent Y8 as successor of S2164.
- 2026-10-31 Created as successor of S2164: iterated partition replaces the sub-cell bullet, pairwise-equal atoms replace constant, chains at every $L$; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N115.md`): Correct. All bullets re-derived, including the partition (span drops mod constants), chains for every $L$ (ranks of exact regions), S0424 on cosets. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
