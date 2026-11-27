---
id: S3569
aliases: [S3569]
kind: theorem
title: "jump 4-cell covering number J_k(n, delta) is O(log(1/delta) n^ceil(k/4)); J_7 = O(n^2 log(1/delta)), so the answer to S3568 is no"
status: refereed
priority: archived
date: 2026-10-29
round: attacks/round34-jump-cells
uses: [S0004, S0041]
assumes: []
concludes: []
related: [S3568, S3271, S3273, S3103, S3104, S3106, S0065, S2240, S0622, S0023]
proofs: [attacks/round34-jump-cells/01-jump-cell-covering-construction.md]
referees: [attacks/round37-referee/referee-R27.md]
superseded_by:
tags: [theorem, dicke-layer, 4-overlap, jump-cells, covering-number, construction, negative-answer]
statement_sha: 2e69ac8656b666ae
---

## Statement

Fix $k\ge3$. For integers $T_4\le T_3$ and a family $\mathcal F=(A_1,\dots,A_M)$ of affine flats of $\mathbb F_2^n$ (repetitions allowed) write $A_S=\bigcap_{l\in S}A_l$; a $4$-subset $T\subseteq[M]$ is a jump cell if $\dim A_S>T_3$ for every $3$-subset $S\subset T$ and $A_T\ne\emptyset$ with $\dim A_T\le T_4$; $\mathrm{cov}_4(\mathcal F;k)=|\Lambda_k\cap\bigcup_{T\text{ jump}}A_T|$; and $J_k(n,\delta;T_3,T_4)$ is the least $M$ for which some family of $M$ flats has $\mathrm{cov}_4(\mathcal F;k)\ge(1-\delta)\binom nk$ (the quantities of S3568). Let $j=\lceil k/4\rceil$ and $q_k=4^{-k}\sum\binom{k}{a_1,a_2,a_3,a_4}$ over $a_1+\dots+a_4=k$ with all $a_i\le j$, so $q_k>0$. Then for all $n\ge8k(k+1)$, $T_4\ge0$, $T_3<\lfloor n/4\rfloor$ and $\delta\in(0,1)$,
$$J_k(n,\delta;T_3,T_4)\le4\Big\lceil\frac{2\ln(1/\delta)}{q_k}\Big\rceil\Big(\frac n4+2\Big)^{j},\qquad J_k(n,0;T_3,T_4)\le4\Big\lceil\frac{2\ln\binom nk}{q_k}\Big\rceil\Big(\frac n4+2\Big)^{j},$$
and, if $T_4\ge4j$ and $b=\lfloor T_4/(4j)\rfloor$, $J_k(n,\delta;T_3,T_4)\le4\lceil2\ln(1/\delta)/q_k\rceil\,(n/(4b)+3)^j$. In particular $q_7=315/2048$ and $J_7(n,\delta;T_3,T_4)\le4\lceil13.01\ln(1/\delta)\rceil(n/4+2)^2=O(n^2\log(1/\delta))$, $J_7(n,0;T_3,T_4)=O(n^2\log n)$ for all $T_3<\lfloor n/4\rfloor$: the question S3568 has a negative answer for every $\delta\in(0,1)$ and $\epsilon>0$.

## Description

An explicit construction. Take a balanced partition of the coordinates into four quarters and, for each quarter $Q_i$ and each pattern $x\subseteq Q_i$ of weight at most $j$, the affine coordinate subcube that fixes $Q_i$ to $x$ and leaves the other three quarters free (dimension about $3n/4$). One flat per quarter is a jump cell: the four flats fix disjoint coordinate sets, so the core is the single point $1_{x_1\cup\dots\cup x_4}$ and each triple leaves a whole quarter free (dimension about $n/4$, far above any $T_3=O(\log n)$). These cores are exactly the $k$-sets with at most $j$ points in every quarter, a $q_k(1-o(1))$ fraction of the layer. Taking $O(\log(1/\delta))$ independent random partitions (or $O(\log n)$ for full coverage) and the union of their families, a fixed $k$-set is missed by all of them with probability at most $e^{-pq_k/2}$, so some choice covers a $1-\delta$ fraction, or all, of $\Lambda_k$. With $T_4\ge4j$ free coordinates the patterns can be replaced by unions of $j$ coordinate blocks of size $T_4/(4j)$, which divides the count by $T_4^j$. The proof is four short claims in the route file; the only computations are exact rational evaluations of the probabilities and a rank check on a $16$-qubit instance, reproduced there.

Consequences. The counting floor from [[S0065]] is $n^{k/4-o(1)}$, so the exponent of $J_k$ lies in $[k/4,\lceil k/4\rceil]$ and the theorem is tight for $4\mid k$. For the program: the jump-cell residual of [[S3271]] (item 2) cannot be controlled by any argument that sees only the supports of the deep hubs, since $O(n^2\log n)$ coordinate subcubes of dimension about $3n/4$ realise jump cells whose cores exhaust $\Lambda_7$; every proof of [[S3273]] or [[S3103]] must charge the fourth piece arithmetically (coefficients, valuation shells, the web condition, or the protrusion and Kraft rules of [[S2240]], since these flats protrude into $2^{3n/4}$ outside-layer points each), as the leader-pair absorption [[S3106]] does. The same holds at every fixed $k\ge4$, where $\lceil k/4\rceil<k/3$: the fixed-$k$ slicing route ([[S3102]], [[S3104]], [[S3105]]) cannot be closed by cell counting alone. S3568's description had estimated full coverage in the subcube model at $n^{7-o(1)}$ flats; that figure used a single partition and is superseded by this card.

## Evidence

Proof: `attacks/round34-jump-cells/01-jump-cell-covering-construction.md` (Sections 2 and 3; constants and the $n=16$ check in Section 4; lower bound in Section 5).

## History

- 2026-10-29 created and proved by the coordinator (Claude) at Farrokh's request, answering S3568 on the day it was stated; id S3569 is the next free id (S3600-S3615 are taken by round 33 on `main`).
- 2026-10-30 round 35: the phrase 'residual of S3271' in the Description now reads the jump atoms $\mathcal J$ of S3625 (attacks/round35-repair/succ-01-report.md).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Minor. All four claims, the refinement and $q_7=315/2048$ check. Only slip: $O(n^2\log(1/\delta))$ is not uniform as $\delta\to1$ (ceiling stays 1); read it for fixed $\delta$. The displayed bounds are exact. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
