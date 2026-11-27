---
id: S37912
aliases: [S37912]
kind: theorem
title: the absolute sharing law SH-abs (S37911) implies chi(D^n_3) >= (c_0/192) n^(2+eps) for large n, hence S0622 at k = 3, with no second-layer input
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S33285, S0004]
assumes: [S37911]
concludes: [S0622]
related: [S37666, S37660, S37665, S37913, S0623]
proofs: [attacks/round57-layer-three/08-referee-01.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, product, sharing, reduction, super-quadratic]
lean:
statement_sha: 0b305cdcb83933f5
---

## Statement

If [[S37911]] holds with constants $\epsilon\in(0,1)$, $c_0$, $b_0$, then $\chi(D^n_3)\ge\frac{c_0}{192}n^{2+\epsilon}$ for all $n\ge\max(2b_0,16)$. Hence [[S0622]] holds at $k=3$ with exponent $2+\epsilon'$ for every $\epsilon'<\epsilon$.

## Description

Reduction card. Let $a=\lfloor n/2\rfloor\ge8$, $b=\lceil n/2\rceil\ge b_0$, $K_j=\chi(W_j\otimes D^b_2)$, $L=\lfloor a/4\rfloor$, $a_i=a-2i$ for $0\le i<L$. Then $a_i\ge a-2L+2>a/2\ge(b-1)/2$, so $\lceil b/2\rceil\le a_i\le a\le b$. S37911 at $(a_i,b)$ gives an optimal $T_i$ and a pair map $M_i$ at a pair of $A$ killing $\ge c_0b^{1+\epsilon}$ terms; [[S37661]](a) (with $\langle00|_p(W_{a_i}\otimes D^b_2)=W_{a_i-2}\otimes D^b_2$) gives $K_{a_i}\ge c_0b^{1+\epsilon}+K_{a_i-2}$. Telescoping, $K_a\ge Lc_0b^{1+\epsilon}$. With $L\ge a/8$ ($a\ge6$), $a\ge n/3$, $b\ge n/2$ and $2^{1+\epsilon}\le4$: $K_a\ge\frac{c_0}{96}n^{2+\epsilon}$. Finally $2\chi(D^n_3)\ge K_a$ by [[S33285]](1) ($1\le a\le n-2$). Unlike [[S37660]] and [[S37666]] it needs neither the second layer [[S37385]] nor a relative product law: the sharing itself carries the exponent. With [[S0623]] it gives the goal.

## Evidence

`attacks/round57-layer-three/08-referee-01.md`, Sections 1.3 and 3.

## History

- 2026-11-23 created in round 57 by the referee of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
