---
id: S34280
aliases: [S34280]
kind: proposition
title: P_0(4,b) >= ceil(b/2) + 3 for every b >= 5, so P_0(4,7) and P_0(4,8) lie in {7,8}
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33590, S33865, S33866, S34160]
related: [S34161, S32941, S0339, S33594, S33596]
proofs: [attacks/round52-first-rungs/53-referee-S34160.md]
referees: [attacks/round52-first-rungs/57-referee-S34280.md]
superseded_by:
tags: [W-state, product-class, exact-values, lower-bound]
lean:
statement_sha: 8fa9613e2fba9b77
---

## Statement

With $P_0(a,b)$ the least number of products $u\otimes v$ of stabilizer states on $a$ and $b$ qubits whose span contains $W_a\otimes W_b$ ([[S33590]]): for every $b\ge5$, $P_0(4,b)\ge\lceil b/2\rceil+3$. In particular $P_0(4,7)\in\{7,8\}$ and $P_0(4,8)\in\{7,8\}$.

## Description

The argument of [[S33866]] (b) plus L5 ([[S34160]]) works for every $B=\lceil b/2\rceil\ge3$, not only for $b\in\{5,6\}$. Let $T$ be a product decomposition with $|T|=B+2$, reduced to the odd sectors.
- Hyperplane counting on the $W_4$ side: any three $L$-factors span a space containing $W_4$ ([[S33866]] (a)).
- With [[S33865]] (a plane through $W_4$ holds at most two stabilizer states), the $L$-factors are pairwise non-proportional and any three are independent. This needs only $|T|\ge5$.
- Sylvester: $\operatorname{rank}\Lambda+\operatorname{rank}M\le|T|+1=B+3$, and $\operatorname{rank}M\ge\chi(W_b)=B$ ([[S0030]]), so the $L$-factors span a $3$-dimensional space through $W_4$.
- Any five of them contradict L5.

So $|T|\ge B+3$. Upper bound $8$ at $b=7,8$: $(\pi_{12}+\pi_{34})\otimes W_b$ with $W_b$ written as four pairings or singletons.

Bearing:
- At $b=5,6$ it is [[S34161]].
- It beats the bound $P_0(4,b)\ge P_0(3,b)\ge\lceil\frac{14}{11}\lceil b/2\rceil\rceil$ from [[S32941]] exactly for $b\in\{7,\dots,14\}$. It ties for $b\in\{15,\dots,22\}$ and loses from $b=23$ on.
- At $(4,7)$ it gives $P_0\ge7=ab/4$, which is [[S0339]] in the product class. At $(4,8)$ it gives $7<8$.
- It gives no slope ($B+3$ has slope $\frac12$) and says nothing about $\gamma(4,b)$.
- The method stops at $|T|=B+3$, where only "any four factors span $W_4$" and $\operatorname{rank}\Lambda\le4$ survive.

## Evidence

`attacks/round52-first-rungs/53-referee-S34160.md`, Section 3.1 (proof and comparison).

## History

- 2026-11-22 created in round 52 by referee line 53 while refereeing S34160/S34161; unrefereed (needs a referee other than line 53).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/57-referee-S34280.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
