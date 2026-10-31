---
id: S0111
aliases: [S0111]
kind: theorem
title: weakest exchange statement (W): one threshold T <= n^(3/5-eps), one rank-attaining decomposition with off-U depth <= (2/5)(T+1-a_N)-3, implies chi(D^n_5) >= n^(2+eps')
status: deprecated
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0041, S0100, S0101, S0302, S4180, S4234]
assumes: [S0112]
concludes: [S0045]
related: [S0045, S0056, S0057, S0112]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S4235
tags: [exact, 2-adic, exchange, reduction]
statement_sha: 6faddb7dbe968ebf
---

## Statement

Fix $\epsilon'>0$. Suppose (W): for all large $n$ there exist $T\le n^{3/5-\epsilon'}$ and a rank-attaining decomposition $(V,B)$ of $\mathbf 1_{\Lambda_5}$ whose off-$U_B$ system (route 10 Def 10.0) has a solution of depth $e^*_T(B)\le\frac25(T+1-a_N)-3$. Then $\chi(D^n_5)\ge n^{2+\epsilon}$ for every $\epsilon<5\epsilon'$ and all large $n$, hence $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ by [[S0043]]. Sufficient for (W): $e^{\min}(\mathbf 1_{\Lambda_5})\le\frac15n^{3/5-\epsilon'}$; or $e^{\min}(\mathbf 1_{\Lambda_5})\le CM^\theta$ with $\theta<3/10$; or $a_{\max}(V)\le CM^\theta$ for one rank-attaining span $V$; since $e^*_T(B)\le e_H(B,T)\le e(B,t)=e^{\min}(V,t)$ for a lattice-maximal $B$.

## Description

Prop 10.7b ([[S0056]]) in its weakest form: one threshold, one decomposition, depth measured on the kernel coset of the off-$U$ system. Proof: Cor 10.2 ([[S0054]]) makes all but $o(N)$ layer points deep for a cheap decomposition, while Lemma 10.0(b) bounds $\nu_T(y)$ by $e^*_T$. The conditional form "if $\chi\le n^{2+\epsilon}$ then (W)" is equivalent to the goal.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 6.1, Thm 6.2, Cor 6.3.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §10): Correct (contrapositive of Cor 10.2 with Lemma 10.0(b); the sufficient forms S1--S3 checked). Coordinator had verified independently. Status set to refereed.
- 2026-10-03 `uses` re-pointed from [[S0043]] to [[S0302]] (S0043 deprecated; the proof needs only $\chi(D^n_5)\le\chi(T^{\otimes m})$ with $m=O(n)$, which S0302 gives with $m=4n-4$). Reduction fields added: the second sufficient form is [[S0112]] implies [[S0045]].
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N85.md`): Overclaimed. (W) implies the goal, proved. But $e^{\min}\le CM^\theta$ and $a_{\max}\le CM^\theta$ are not shown sufficient for (W): Cor 6.3 proves "(W) at $n$, or $M\ge n^{2+\epsilon}$", which gives the goal, not (W). |
- 2026-10-31 Per attacks/round36-referee/referee-N85.md, S4180 is invoked for $e^{\min}(V,t)\le a_{\max}(V)$ in the third sufficient form; S0112 stays in assumes only.
- 2026-10-31 Overclaimed, attacks/round36-referee/referee-N85.md: two depth forms are shown to give the goal, not (W), for $\theta\ge3/25$. Replaced by S4235; attacks/round36-referee/Y7-report.md.
