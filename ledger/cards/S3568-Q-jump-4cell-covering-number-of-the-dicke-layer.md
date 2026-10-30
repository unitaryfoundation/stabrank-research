---
id: S3568
aliases: [S3568]
kind: question
title: "Q - jump 4-cell covering number J_k(n, delta) of the Dicke layer; is J_7 at least n^(7/3 + eps)?"
status: deprecated
priority: high
date: 2026-10-29
round: coordinator/2026-10-29
uses: [S0004, S0041]
assumes: []
concludes: []
related: [S3271, S3273, S3103, S3102, S3104, S3106, S2560, S1640, S0065, S0622, S0023]
proofs: []
referees: []
superseded_by: S3569
tags: [question, dicke-layer, k-7, 4-overlap, jump-cells, covering-number, combinatorial-core]
statement_sha: 261e215106c235a7
---

## Statement

Fix $k\ge3$. For $n\ge k$, integer thresholds $T_4\le T_3$, and a family $\mathcal F=(A_1,\dots,A_M)$ of affine flats of $\mathbb F_2^n$ (repetitions allowed), write $A_S=\bigcap_{l\in S}A_l$ for $S\subseteq[M]$. A $4$-subset $T\subseteq[M]$ is a *jump cell* of $\mathcal F$ if $\dim A_S>T_3$ for every $3$-subset $S\subset T$ and $A_T\ne\emptyset$ with $\dim A_T\le T_4$. Let
$$\mathrm{cov}_4(\mathcal F;k)=\Big|\Lambda_k\cap\bigcup_{T\ \text{jump cell}}A_T\Big|,\qquad J_k(n,\delta;T_3,T_4)=\min\Big\{M:\ \exists\,\mathcal F,\ |\mathcal F|=M,\ \mathrm{cov}_4(\mathcal F;k)\ge(1-\delta)\tbinom nk\Big\}$$
for $\delta\in[0,1)$. Question: for $k=7$ and every constant $C>0$, are there $\delta\in(0,1)$ and $\epsilon>0$ such that for all thresholds $T_4\le T_3\le C\log_2n$ and all large $n$
$$J_7(n,\delta;T_3,T_4)\ \ge\ n^{7/3+\epsilon}\ ?$$

## Description

The purely combinatorial residue of the $k=7$ route. [[S3271]] shows, unconditionally and for $M=|H_{\ge3}|=o(n^{7/3}/\log n)$, that the ambient-modified web is $\equiv1\pmod\varpi$ at every point of $\Lambda_7\setminus\{0^n\}$ outside three sets: the low-flat and low-triple union (capacity $o(\binom n7)$), the $5$-deep-hub locus $\mathrm{Ov}_5(H_{\ge3})\setminus U$, and the union of the *jump 4-cells*, i.e. $4$-subsets of deep-hub supports whose four sub-triples have ambient intersection dimension above $d_3^*=\Theta(\log n)$ while the $4$-fold intersection has dimension at most $a_N+26=O(\log n)$. The conjecture [[S3273]] says the last two sets cannot cover the rest of the layer; [[S3103]] is the earlier stratified form. This card strips the jump-cell part of all arithmetic: the flats are arbitrary, nothing is assumed about coefficients, valuations or phases, and the question is only how many flats are needed before low-dimensional $4$-fold cores with high triples cover a fixed fraction of the layer. A positive answer, applied to the family of deep-hub supports (repetitions allowed, since pieces may share a flat), removes the jump-cell term from [[S3273]] and leaves the $\mathrm{Ov}_5$ locus; for that use even $\delta=0$ (full coverage) suffices, since [[S3273]] only needs one uncovered point. A negative answer, a family of $n^{7/3}$ flats covering all of $\Lambda_7$ by jump cores, would show that the ambient slicing of [[S3271]] cannot close $k=7$ by counting alone and that the fourth piece of a cell must be charged arithmetically, as in the leader-pair absorption [[S3106]].

What is known. Every jump core has dimension at most $T_4$, so it contains at most $D_7(T_4)=(\log n)^{O(1)}$ layer points ([[S0065]]), and there are at most $\binom M4$ cells; hence $J_7(n,\delta)\ge\big(24(1-\delta)\binom n7/D_7(T_4)\big)^{1/4}=n^{7/4-o(1)}$. The gap between this counting floor $n^{7/4}$ and the needed $n^{7/3}$ is the content of the question: distinct cells must mostly share cores, or cells must be rare. In the coordinate-subcube model the answer is far above $n^{7/3}$ for full coverage but a positive fraction is cheap: split $[n]$ into four quarters $Q_i$, take in each quarter a covering design of $\lfloor T_4/4\rfloor$-subsets $R$ covering every $j$-subset of $Q_i$ (about $(n/T_4)^j$ members), and let $\mathcal F$ be the subcubes on $Q_i^c\cup R$. One flat per quarter gives triples of dimension about $n/4>T_3$ and a core of dimension at most $T_4$, the subcube on $R_a\cup R_b\cup R_c\cup R_d$, so $M=O((n/T_4)^j)$ flats cover every $7$-set with at most $j$ points in each quarter: about $15\%$ of $\Lambda_7$ at $j=2$ (parts $(2,2,2,1)$) with $n^{2+o(1)}$ flats, about $72\%$ at $j=3$ with $n^{3+o(1)}$, and all of it only at $j=7$ with $n^{7-o(1)}$. So in this model $J_7(n,\delta)\le n^{2+o(1)}$ for $\delta\ge0.85$, $\le n^{3+o(1)}$ for $\delta\ge0.29$, and $J_7(n,0)=n^{7-o(1)}$; the question is whether general flats, in particular the Young-symmetric flats that carry many layer points ([[S1640]], [[S2560]]), can do better than subcubes. The natural attack is a Johnson-type bound, in the style of [[S1640]](b), on the number of layer points in a $4$-fold intersection in terms of the free-cone, swap-class and code dimensions of the four flats ([[S2560]]), summed over the cells through a fixed flat. The general-$k$ form asks for the exponent $\lim\log J_k(n,\delta)/\log n$ as a function of $k$ and $\delta$; the counting floor is $k/4$, the subcube model gives $j$ for the fraction of $k$-sets with at most $j$ points per quarter, and the fixed-$k$ slicing route needs $k/3+\epsilon$ at $k=7$ ([[S3102]], [[S3104]]).

Origin: stated after reading Alon, Panigrahy and Yekhanin, "Deterministic approximation algorithms for the nearest codeword problem" (ECCC TR08-065), whose covering lemma expresses the radius-$d$ neighbourhood of a code as a union of few larger subspaces; the quantity above is the covering number in the opposite direction, few flats whose low-dimensional $4$-fold intersections exhaust a Hamming sphere.

## Evidence

None yet. No computation has been run; the subcube figures above are asymptotic multinomial fractions (a random $7$-set has at most $2$ points in each of four quarters with probability $5040/32768\approx0.154$, and at most $3$ with probability $1-4\Pr[\mathrm{Bin}(7,1/4)\ge4]\approx0.718$).

## History

- 2026-10-29 created by the coordinator (Claude, at Farrokh's request), outside any round; id S3568 is the next free id above S3567 (the round-32 blocks S3560-S3579 hold nothing above S3567 in `the working copies of route 16 (removed at close)/`).

- 2026-10-29 answered the same day, negatively: [[S3569]] gives $J_7(n,\delta)=O(n^2\log(1/\delta))$ and $J_7(n,0)=O(n^2\log n)$ by $O(\log n)$ random quarter partitions of coordinate subcubes (`attacks/round34-jump-cells/01-jump-cell-covering-construction.md`). The subcube figures in the Description ($n^{7-o(1)}$ for full coverage) assumed a single partition and are superseded. Status set to `deprecated`, `superseded_by: S3569`, following the convention for answered questions (as S0106 -> S0664, S0209 -> S0402). Open remainder: the exponent of $J_7$ in $[7/4,2]$, of no consequence for the program.
