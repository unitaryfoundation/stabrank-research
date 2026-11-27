---
id: S1668
aliases: [S1668]
kind: theorem
title: a decomposition of 1_{Lambda_k} whose negative pieces are jointly Young-symmetric has M >= N / D_k(a_N + O_k(sigma log sigma)); cheap top classes are far from symmetric
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0100, S0620, S1663, S1664, S1667, S4180]
related: [S1662, S1669, S1670, S1671, S0624, S0727, S1160, S0667, S1620]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md, attacks/round36-referee/referee-N86.md]
superseded_by:
tags: [Dicke, symmetry, exchange, 2-adic, general-k]
statement_sha: 674baa78d3c6c489
---

## Statement

Let $k\ge2$, $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ be any exact decomposition, $W$ its negative pieces, $Y$ a Young subgroup and $W'_Y\subseteq W$ the negative pieces that are not $Y$-invariant (as functions). With $d=\sigma(Y)+|W'_Y|$:
$$N\le M\cdot D_k\big(a_N-1+\lceil\tfrac k2(3+d\log_2d)\rceil\big).$$
Consequently, with $e_*(n,M)=\frac2k\big(\frac n{kM^{1/k}}-k\log_2n-2\big)-3$ and $d_*=\min\{d\ge1:d\log_2d\ge e_*\}$: every decomposition with $M$ pieces has $|W'_Y|\ge d_*-\sigma(Y)$ for every Young subgroup $Y$. For $k\ge3$, $0<\epsilon<k-2$, $M\le n^{2+\epsilon}$ and $n$ large, $d_*\ge n^{1-(2+\epsilon)/k}/(C_k\log n)$; in particular the negative pieces are not jointly $\mathrm{Sym}(\Omega)$-invariant for any $\Omega$ with $|[n]\setminus\Omega|\le(1-\frac{2+\epsilon}k)\log_2n-\log_2\log_2n-C_k$.

## Description

$V_W\subseteq\mathcal S_Y+\mathrm{span}(W'_Y)$ by [[S1664]](b), so $\dim V_W\le d$; then [[S1667]] ($e^{\min}(V,t)\le a_{\max}(V_W)\le d\log_2d$) and [[S0620]] for $V$ ($\dim V\le M$). The point: joint symmetry of the top class caps the dimension of the top span independently of the number of negative pieces. A jointly symmetric top class on a block of size $n-O(1)$ gives $M\ge(n/k)^k/(k\log_2n+O_k(1))^k$, i.e. near-dimension rank, and for the sharp constant at $Y=S_n$ see [[S1669]] ($e^{\min}\le2$). This is the useful form of route 03's target lemma; the "one small-orbit piece" form is useless ([[S1670]]). Known witnesses: up to $n=8$ the top class is a jointly symmetric sieve pair ([[S1661]], the shape of [[S1160]]), at $n=9,10$ it is not. The bound $a_{\max}(V_W)\le6\cdot2^c\log_2(6\cdot2^c)$ for $c$ moving coordinates is exponential in $c$; the known lower bound is linear: a two-strand chain on $c$ coordinates embedded as $V\otimes\delta_{0^\Omega}$ is jointly $\Omega$-symmetric with $a_{\max}\ge2c-2\lceil\log_2c\rceil-4$ ([[S0667]]). So the theorem needs $c=O(\log n)$; with a linear bound on symmetric spans it would allow $c$ up to about $n^{1-(2+\epsilon)/k}$. The positive-answer form is the question [[S1662]], which implies the goal ([[S1671]]).

## Evidence

Route file Theorem 4.2 and Corollary 4.3; Section 6.3 for the witness data.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 7): $\dim V_W\le\sigma(Y)+|W'_Y|$, monotonicity of $d\log_2d$ and of $e_*$, the asymptotics of $d_*$ and the $\log_2n$ threshold re-derived. Correct after a Statement fix made before the first build: old "Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ be any exact decomposition, $W$ its negative pieces, $Y$ a Young subgroup and $W'_Y\subseteq W$ the negative pieces that are not $Y$-invariant." new "Let $k\ge2$, $\mathbf 1_{\Lambda_k}=\dots$ the negative pieces that are not $Y$-invariant (as functions)." ([[S0620]] needs $k\ge2$; [[S1664]](b) is about function invariance, and with blocks of size 2 a ray can be fixed up to sign, such pieces count in $W'_Y$). Related: [[S1620]] (route 01's bounded-depth reduction, the same inversion of [[S0620]]). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $a_{\max}(V)\le M\log_2M$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N86.md`): Correct. $V_W\subseteq\mathcal S_Y+\mathrm{span}(W'_Y)$ by S1664(b), then S1667; S0620's second display gives $d\log_2d\ge e_*$; the asymptotics and the $\mathrm{Sym}(\Omega)$ clause re-derived with one constant $C_k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
