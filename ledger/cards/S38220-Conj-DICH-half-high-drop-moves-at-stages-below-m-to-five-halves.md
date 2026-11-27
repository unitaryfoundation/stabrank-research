---
id: S38220
aliases: [S38220]
kind: conjecture
title: Conj DICH_1/2 (corrected S38096) - at every stage c in [ceil(m/2)+2, m] with chi(W_m x W_m x W_c) <= m^(5/2), some optimal decomposition has an admissible move of length r with drop at least c0 r m^(1+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941]
assumes: []
concludes: []
related: [S38096, S37942, S38221, S38222, S37940, S37883, S0622]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, sharing, move, existence-form, dichotomy, open]
lean:
statement_sha: be5e12eb5c42b223
---

## Statement

There are $\epsilon>0$ and $c_0>0$ such that for all large $m$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ and $\chi(W_m\otimes W_m\otimes W_c)\le m^{5/2}$, some optimal decomposition $T$ of $W_m\otimes W_m\otimes W_c$, some integer $r$ with $1\le r\le c-\lceil m/2\rceil$ and some admissible move $M$ of length $r$ at $c$ (in the sense of [[S37941]], with $\Phi=W_m\otimes W_m$) satisfy $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge c_0\,r\,m^{1+\epsilon}$.

## Description

Replaces [[S38096]], whose size threshold $m^{3-\delta}$ had $\delta$ quantified existentially: in that form the conjecture is equivalent to $\chi(W_m^{\otimes3})\ge m^{2+\epsilon'}$ for some $\epsilon'>0$ (if the latter holds, every stage has $\chi(W_m\otimes W_m\otimes W_c)\ge\chi(W_c^{\otimes3})\ge(m/2)^{2+\epsilon'}$, and $\delta=1-\epsilon'/2$ makes the hypothesis empty), so it failed the restatement check. Here the threshold is fixed at $m^{5/2}$; any fixed $\delta_0\in(0,1)$ in place of $\frac12$ gives the same reduction.

Meaning: the existence-form move-drop law ESM ([[S37942]]) is only asked for at stages where the product count $\approx\frac{m^2c}8$ is beaten by the factor $m^{1/2}$. It gives [[S0622]] at $k=3$ by [[S38221]].

Restatement check. (i) Implied by ESM (drop the size hypothesis). (ii) Not implied by the goal: if $\chi(W_m\otimes W_m\otimes W_c)\approx m^{2+\epsilon''}$ with $\epsilon''<\frac12$, [[S0622]] holds and the conjecture still demands a high-drop move in some optimal decomposition at every stage; it is implied by a lower bound only through the stage-wise bound $\chi(W_m\otimes W_m\otimes W_c)>m^{5/2}$, stronger than the goal. (iii) Vacuous where products are optimal up to $m^{1/2}$, in particular under the exact triple product law. (iv) Not touched by the spread and box decompositions [[S37940]], [[S37883]] ($\frac{m^3}8$ terms). (v) Untested: every known decomposition of $W_m^{\otimes3}$ beats the product count by at most a constant factor; code trees (iterated junk-code identities, [[S38222]]) have at least $\lceil m/2\rceil^{\log_25}$ terms, below $m^{5/2}$, so a code tree could meet the hypothesis, but its leaves are tensor products of decompositions with shared third-block terms. A proof must choose the decomposition (as for ESM) and may use the size hypothesis (the slice count $\sum_{t}(\pi_C(t)+1)\ge c\,\chi(W_m\otimes W_m)$ forces large average third-block projection only below $m^{1+\beta_2}$ terms, $\beta_2\ge\frac65$ the second-layer exponent; at $m^{5/2}$ it gives nothing, so a larger fixed $\delta_0>\frac45$ would make it usable at the price of a weaker target).

## Evidence

`attacks/round57-layer-three/17-referee-13.md`, Section 1.7 (restatement failure of S38096 and the fix); original form `attacks/round57-layer-three/13-beating-products.md`, Section 1.6.

## History

- 2026-11-23 created in round 57 by the referee of line 13 (file 17) as the corrected form of S38096.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
