---
id: S46461
aliases: [S46461]
kind: lemma
title: Friedrichs capture lemma - cap(A+B) <= 2(cap A + cap B)/mu(A,B), mu the squared sine of the Friedrichs angle
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: []
related: [S43461, S46464, S44260]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#03-referee-s46461]
superseded_by:
tags: [capture, conditioning]
lean:
statement_sha: 74b274a31aff8f6e
---

## Statement

Let $A,B$ be subspaces of a finite-dimensional Hilbert space, $v$ a unit vector and $\mathrm{cap}_W=\|P_Wv\|^2$. Let $B'=B\ominus(A\cap B)$ and $\mu(A,B)=\min\{\|P_{A^\perp}b\|^2:b\in B',\|b\|=1\}$ ($\mu=1$ if $B'=0$), the squared sine of the Friedrichs angle. Then
1. $\mathrm{cap}_{A+B}\le\dfrac{\mathrm{cap}_A+\mathrm{cap}_B}{1-\sqrt{1-\mu(A,B)}}\le\dfrac{2(\mathrm{cap}_A+\mathrm{cap}_B)}{\mu(A,B)}$;
2. $\sqrt{\mathrm{cap}_{A+B}}\le\sqrt{\mathrm{cap}_A}+\big(\sqrt{\mathrm{cap}_A}+\sqrt{\mathrm{cap}_B}\big)\mu(A,B)^{-1/2}$.

## Description

Part 1 is the capture form of the angle inequality $P_{A+B}\preceq(P_A+P_B)/(1-c)$ used inside the proof of [[S43461]], where it is not carded separately.

**Proof** (`README.md#01-agent-mixed`, Lemma 2.1).
- $A+B=A+B'$ and $A\cap B'=0$. Put $c=\max|\langle a|b\rangle|$ over unit $a\in A$, $b\in B'$; then $c^2=1-\mu$ and $c<1$.
- For $z=a+b$: $\|z\|^2\ge(1-c)(\|a\|^2+\|b\|^2)$ and $|\langle z|v\rangle|^2\le(\|a\|^2+\|b\|^2)(\mathrm{cap}_A+\mathrm{cap}_B)$. Finally $1-c\ge\mu/2$.
- Part 2: split $\langle z|v\rangle=\langle z|P_Av\rangle+\langle P_{A^\perp}b|v\rangle$ and use $\mu\|b\|^2\le\|P_{A^\perp}z\|^2\le1$.

The proof file also has an alignment refinement (Lemma 2.4), in which the $\mathrm{cap}_A$ term is multiplied by the overlap of $B'$ with the direction $P_Av$. It is refereed with this card but is not part of the Statement.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192).
- 2026-12-07 refereed by a fresh-context referee (`03-referee-S46461.md`): Correct. One typo, in Lemma 2.4 (it needs $V_2$ spanned by $k$ stabilizer states), which is outside the Statement. The referee pointed out that the same inequality appears in the proof of [[S43461]]; it is cited above. Status refereed.
