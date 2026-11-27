---
id: S33091
aliases: [S33091]
kind: theorem
title: second layer across a cut - Schmidt ranks of the terms of any decomposition of D^(a+b)_2 sum to at least chi(D^a_2) + chi(D^b_2) - 1; superadditivity up to one for product decompositions; cross-CZ form sharp at (3,3)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0316, S33090, S32875]
related: [S32873, S32874, S0320, S32863]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: [attacks/round52-first-rungs/21-referee-12.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, superadditivity, bipartition, Schmidt-rank]
lean:
statement_sha: 4bf09fede0855685
---

## Statement

Let $a,b\ge2$, $[a+b]=A\sqcup B$ with $|A|=a$, $\delta_m=\sum_{|x|=2}|x\rangle$ on $m$ qubits, $\Pi^A_+=\frac12(1+Z^A)$, and for $K\in\mathbb F_2^{A\times B}$ let $D_K$ be the diagonal Clifford $(-1)^{x_A^TKx_B}$. Let $\mathrm{SR}$ be the Schmidt rank across $A|B$ ($\mathrm{SR}(0)=0$). For every finite set $T$ of stabilizer states with $\delta_{a+b}\in\operatorname{span}T$:
(a) $\sum_{s\in T}\mathrm{SR}(s)\ge\chi(D^a_2)+\chi(D^b_2)-1$; in particular $|T|\ge\chi(D^a_2)+\chi(D^b_2)-1$ if every $s\in T$ is a product across $A|B$;
(b) $\sum_{s\in T}\mathrm{SR}(D_K\Pi^A_+s)\ge\chi(D^a_2)+\chi(D^b_2)-2$ for every $K$, and this bound is attained at $a=b=3$.

## Description

(a) is [[S33090]] at $\delta_{a+b}=\delta_a\otimes|0\rangle+W_a\otimes W_b+|0\rangle\otimes\delta_b$ (Schmidt rank $3$), with $\chi(\operatorname{span}\{\delta_a,W_a,|0\rangle\})\ge\chi(D^a_2)+1$: a spanning set of size $\chi(D^a_2)$ would be an optimal decomposition of $\delta_a$, whose terms have even-weight support by [[S0316]], so it cannot span $W_a$. (b) is [[S33090]] at the direct sum $D_K\Pi^A_+\delta_{a+b}=\delta_a\otimes|0\rangle+|0\rangle\otimes\delta_b$ (Schmidt rank $2$; the cross form vanishes on both faces); equality at $(3,3)$ by the two product terms of [[S32875]] together with an optimal decomposition of $W_3\otimes W_3$ (odd$\times$odd supports, killed by $\Pi^A_+$), a five-term decomposition of $\delta_6$. Meaning: the complete merging of [[S32875]] cannot happen with product terms beyond saving $1$ (for $\delta_{a+b}$) or $2$ (for the direct sum), at any block size; so the superadditivity conjecture [[S32873]] holds in the product class for all $a,b\ge2$, and a violation by $C$ needs total Schmidt excess $\ge C-1$ across every split of type $(a,b)$ and $\ge C-2$ in every cross-CZ frame of the $(+,+)$-sectors. For full-support terms the frame-$K$ Schmidt rank is $2^{\operatorname{rank}(B_s+K)}$ on $E_a\times E_b$, $B_s$ the cross block of the phase; $S_n$-symmetric terms are products in every frame.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.2 (Corollary 2 and Remarks).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/21-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
