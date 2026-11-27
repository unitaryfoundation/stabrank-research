---
id: S38132
aliases: [S38132]
kind: proposition
title: the exact product value implies NS and R(1) - if chi(W_m^(x)3) >= ceil(m/2)^3 some optimal decomposition has mean third-block slice multiplicity at most 2, so the cubic product law implies NS(eta) for every eta < 1/5; exact product values at c and c-2 give pair-contraction drop equal to the two-step increment
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S37970]
assumes: []
concludes: []
related: [S37975, S37977, S37940, S37883, S0339, S0622, S37976]
proofs: [attacks/round57-layer-three/14-referee-10.md]
referees: []
superseded_by:
tags: [third-layer, W-state, product, slice-count, restatement-check]
lean:
statement_sha: 3f521c5c8bae0542
---

## Statement

(a) Let $m\ge2$ and $J_t=\{k\in C:\langle e_k|_Ct\ne0\}$ as in [[S37976]]. If $\chi(W_m^{\otimes3})\ge\lceil m/2\rceil^3$, then $W_m^{\otimes3}$ has an optimal decomposition $T$ with $\sum_{t\in T}|J_t|\le2|T|$. Consequently, if $\chi(W_m^{\otimes3})\ge\lceil m/2\rceil^3$ for all large $m$, then NS$(\eta)$ of [[S37976]] holds for every $\eta<\frac15$.
(b) Let $m\ge1$, $c\ge3$, $\phi_c=W_m\otimes W_m\otimes W_c$ and $K_c=\chi(\phi_c)$. If $K_c=\lceil m/2\rceil^2\lceil c/2\rceil$ and $K_{c-2}=\lceil m/2\rceil^2\lceil (c-2)/2\rceil$, then for every pair $\{i,j\}$ of the third block some optimal decomposition $T$ of $\phi_c$ has $|T|-\dim\operatorname{span}\{\langle00|_{ij}t:t\in T\}=K_c-K_{c-2}$; so the realizability ratio of [[S37975]] is $1$ at $c$.

## Description

Proof. (a) The tensor product of three decompositions of $W_m$ into $\lfloor m/2\rfloor$ pair states $|e_x\rangle+|e_y\rangle$ and, for odd $m$, one basis state ([[S0030]]) has $\lceil m/2\rceil^3$ terms; under the hypothesis it is optimal. Each $C$-factor is a pair state or a basis state, so $|J_t|\le2$. For $\eta<\frac15$ and large $m$, $2\le m^{1/5-\eta}$. (b) Take the product decomposition whose third-block matching contains $\{i,j\}$; it has $K_c$ terms, so it is optimal. Its $\lceil m/2\rceil^2$ terms with third-block factor $|e_i\rangle+|e_j\rangle$ are killed by $\langle00|_{ij}$; the other terms are supported in $x_i=x_j=0$, where the contraction acts as the identity, and their images have pairwise disjoint supports, hence are independent. So the drop is $\lceil m/2\rceil^2=K_c-K_{c-2}$.

Meaning (restatement checks of line 10). [[S37976]] says "no lower bound on $\chi$ implies NS", and [[S37975]] says R "is not implied by a lower bound". Both are false as worded: the sharp lower bounds (the product law at layer 3, the analogue of [[S0339]]) imply them, because they make the narrow product decomposition optimal. Correct form: NS lies between the cubic product law and the superquadratic bound it yields ([[S37977]]); no lower bound below the product value is known to imply NS or R, and a bound $\chi(W_m^{\otimes3})\ge m^{2+\delta}$ says nothing about the slices met by terms of optimal decompositions. NS remains a structural hypothesis and not the goal in disguise.

## Evidence

`attacks/round57-layer-three/14-referee-10.md`, Sections 1.6 and 1.7 (referee of line 10).

## History

- 2026-11-23 created in round 57 by the referee of line 10 (file 14), correcting restatement check (i) of S37976 and the corresponding sentence of S37975.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); open card S37976 moved from uses to related; proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
