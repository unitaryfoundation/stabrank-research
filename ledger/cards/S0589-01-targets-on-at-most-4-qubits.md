---
id: S0589
aliases: [S0589]
kind: computation
title: 0/1 targets on at most 4 qubits - chi <= 3 always; e_min = 2 exactly for u' tensor u' and 1_{|x|<=2}, else 0
status: deprecated
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0100, S0101, S0180, S0181]
related: [S0183, S0583, S0584, S0585, S0588]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by: S1860
tags: [exact, computation, 0/1-target, exchange, classification]
statement_sha: 694ad0aac5380959
---

## Statement

Every nonzero $t\in\{0,1\}^{2^n}$ with $n\le4$ has $\chi(t)\le3$. Under $AGL(4,2)$ there are $32$ classes of subsets of $\mathbb F_2^4$, of which $11$ have $\chi(\mathbf 1_S)=3$ (sizes $5,7,7,8,9,9,10,11,11,12,13$) and the rest $\chi\le2$. Exactly two classes have $e^{\min}(\mathbf 1_S)=2$: $S=\{x_0x_1=0=x_2x_3\}$ ($u'\otimes u'$, two rank-attaining spans) and $S=\{|x|\le2\}$ (a unique rank-attaining span, $\mathrm{span}(\mathbf 1,(-1)^{e_1+e_2},\delta_{0000})$, with $\mathbf 1_S=\frac12(\mathbf 1-(-1)^{e_1+e_2})+\delta_{0000}$); every other $0/1$ target on $\le4$ qubits has $e^{\min}=0$. Every rank-attaining span $V$ of every such target has $e^{\min}(V,t)\le2$. On $3$ qubits every $0/1$ target has $\chi\le2$ and $e^{\min}=0$.

## Description

Exact enumeration: $\chi\le2$ by the combinatorial criterion of [[S0180]]/[[S0181]] (flat difference, symmetric difference of incomparable flats, or degree-2 indicator on the affine hull); for the 11 remaining classes every $3$-dimensional stabilizer span containing $t$ is found by grouping the 36720 four-qubit rays by their exact image modulo $\mathrm{span}(t,s_1)$, with $s_1$ over orbit representatives of the rays meeting $S$ under the setwise stabiliser of $S$; depths are orders in $L_V/L_S(V)$ via Smith forms over $R$. The table of all classes (spans found, $|\Sigma(V)|$, $a_{\max}$, depths) is in the route file. Consequences: $A_{01}(3)\ge2$ ([[S0584]]) has two independent witnesses; a $0/1$ target of rank $4$ needs at least $5$ qubits, so $A_{01}(4)$ ([[S0588]]) cannot be probed below $5$ qubits; $|\Sigma(V)|\in\{2,3,4,5,7\}$ for the spans met.

## Evidence

`attacks/round28-amax/03-target-relative.md` §2.2, 2.3, 2.5; scripts `scripts/r28_03_spans.py`, `scripts/r28_03_classes4.py`, `scripts/r28_03_n4.py`; logs `attacks/round28-amax/logs/r28_03_n3.log`, `r28_03_classes4.log`, `r28_03_n4.log`.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): independent classification (`scripts/r28_06_classify.py`, log `attacks/round28-amax/data/r28_06_classify.log`): 32 $AGL(4,2)$-orbits, $\chi$ of every class decided exactly without the combinatorial criterion, all $3$-spans of the 11 classes with $\chi=3$ enumerated without symmetry reduction; exactly $u'\otimes u'$ and $\{|x|\le2\}$ have $e^{\min}=2$, all spans have depth $\le2$; 3-qubit clause checked by hand.
- 2026-10-10 deprecated and superseded by [[S1860]] (round 30 routes 08 and 13): the chi=2 class of the 10-point quadric 1_{Lambda_2 u Lambda_3} on F_2^4 also has e_min = 2 ([[S1760]]), giving three classes with e_min = 2 instead of two.
