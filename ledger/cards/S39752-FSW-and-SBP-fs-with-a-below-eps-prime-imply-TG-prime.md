---
id: S39752
aliases: [S39752]
kind: theorem
title: reduction - FSW at exponent eps' (S39600) and the single-block marginal compression SBP^fs_a (S39751) with a < eps' imply TG-prime (S38190); dominates S39603
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39750]
assumes: [S39600, S39751]
concludes: [S38190]
related: [S39603, S39661, S39602, S39660, S39753, S38191, S38721, S39601]
proofs: [attacks/round60-skeleton-uncertainty/11-referee-06-cards.md]
referees: []
superseded_by:
tags: [reduction, W-tower, stall, full-support, round60]
lean:
statement_sha: 3f9dd7732ed6df08
---

## Statement

If [[S39600]] holds with some $\epsilon'>0$ and [[S39751]] holds with constants $(a,\delta,\epsilon,m_0)$ where $a<\epsilon'$, then for $\epsilon''=\min\{\epsilon,(\epsilon'-a)/2\}$ there is $m_0'$ such that the inequality of [[S38190]] holds with constants $(\delta,\epsilon'',m_0')$.

## Description

Proof.
1. A step with $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon''}\}$ satisfies the hypothesis of S39751 at $\epsilon\ge\epsilon''$. Take $T$ and $C_b$ from S39751. Since $T$ is optimal and the parity projection fixes the target, no term is killed, and every block marginal lies in $O$.
2. [[S39750]] with $C=C_b$ and $\Psi=W_m^{\otimes j}$ on the other blocks: $m^a|T|\ge\sum_tQ(c_{t,b})\ge\frac14\mathrm{fs}(W_m)\ge\frac14m^{2+\epsilon'}$ for $m$ large (S39600).
3. So $|T|\ge\frac14m^{2+\epsilon'-a}\ge\frac14m^{2+2\epsilon''}>m^{2+\epsilon''}$ once $m^{\epsilon''}>4$, contradicting $|T|=\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon''}$. Take $m_0'\ge m_0$ beyond these thresholds. $\epsilon''\in(0,1]$, as S38190 requires. $\square$

With S38191 this gives the goal S0023. No QUP or AND hypothesis and no deficit threshold. The exponent bookkeeping is only $a<\epsilon'$: the compression loss must be below the FSW excess.

Comparison.
- [[S39603]] (FSW $\wedge$ S39602 $\Rightarrow$ TG$'$) is the case where all blocks and the $X$-twists are priced and $a=o(1)$; S39602 implies S39751 at every $a>0$, so this card dominates it (up to the constant 2 between $\mathrm{fs}(W_m)$ and $F_1(m)$).
- [[S39661]] (S39660 $\wedge$ AND$_A$, $A>2+a+\epsilon$) is the parallel route through the slice: weaker compression (survival-weighted), stronger input ($Q(m-2)$ instead of $\mathrm{fs}(W_m)$). By [[S39753]] the two certificates agree within one power of $m$.
- Base-general form: S39750 holds for every base, so the same proof applies with any $\Psi$ in place of $W_m^{\otimes j}$; that form was not checked against S39264.

Restatement: TG$'$ implies S39751 vacuously, so given FSW the compression is TG$'$ itself (S38721). The route's independent content is FSW, which QUP implies and which otherwise needs a polynomial gain of $W_m$ over a point (S39601(e), S39526 at $J=1$).

## Evidence

`attacks/round60-skeleton-uncertainty/11-referee-06-cards.md` §2.1.

## History

- 2026-11-23 created in round 60 by referee 11 (of referee 06's cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
