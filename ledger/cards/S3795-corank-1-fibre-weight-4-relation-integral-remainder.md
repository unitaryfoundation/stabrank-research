---
id: S3795
aliases: [S3795]
kind: lemma
title: Corank-1 fibre with a weight-4 relation and integral remainder gives a_max at most 6
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2462]
assumes: []
concludes: []
related: [S2904, S2465, S3792, S3794, S3400]
proofs: [attacks/round35-repair/W2-A-note.md#sec-10]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, corank-1, mod2-fibre]
lean:
statement_sha: 80db631bdba32d5d
---

## Statement

Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on $A\cong\mathbb F_2^d$, $\tau_l(0)=1$, with mod-2 fibre $K=\ker L\ni0$ as in S2462, and $V$ their span. Let $S=\pm(\tau_a+\tau_b-\tau_c-\tau_d)$ with $a,b,c,d$ distinct and $S|_K=0$. Suppose that for every $t=\sum c_l\tau_l\in L_V$ the vector $c'=c-\gamma w_0$ satisfies $\varpi^4c'\in R^M$, where $w_0$ is the coefficient vector of $S$ and $\gamma$ is chosen with $c'_a=0$. Then $a_{\max}(V)\le6$.

## Description

The weight-4 branch of S2904(2), corrected. What was wrong: the sealed proof says "either $\min v(S)\le2$ or $S\in\{0,\pm4,\pm4i\}$, where $\psi=\frac14S\in S(V)$". It skips $\min v(S)=3$, and $\psi$ need not be a stabilizer state: that step is copied from S2465 Subcase 2c, which R02 found false.

The repair is Lemma 9.1 of the note. It needs the remainder to be an $R$-combination of the $\tau_l$, so that it is constant modulo $\varpi$. So the hypothesis here is stronger than S3794's: it holds when $\epsilon(A_{M-1})\le4$. If $\varpi^4c'$ needs subflat character rays, this branch stays open, and that is the case the sealed S2904(2) cites S2162 for.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, sections 9, 10.
- `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md`, Theorem 3.2(1).
- `attacks/round35-repair/referee-R02.md`, S2465.

## History

- 2026-10-30 created in round 35 by agent W2-A, partial successor of S2904(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. Lemma 9.1 rechecked mod $\varpi$, $\varpi^2$. $L_1=4$ gives $m\le4$; cases $m\le2$, $m=3$, $m=4$ each give $\varpi^6t\in L_S(V)$; at $m=4$, $\psi=\pm\tau_a\mathbf 1_H\in\Sigma(V)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
