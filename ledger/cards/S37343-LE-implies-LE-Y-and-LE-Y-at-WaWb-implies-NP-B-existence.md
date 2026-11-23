---
id: S37343
aliases: [S37343]
kind: theorem
title: LE implies LE_Y, and LE_Y at W_a x W_b implies the NP-B existence form S37105 with p_* = 2 and every A, hence the second-layer milestone for epsilon < 1/7
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001]
assumes: [S37342]
concludes: [S37105]
related: [S37062, S37063, S37106, S37344, S1125]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: []
superseded_by: S37481
tags: [padding, reduction, W-state, second-layer, milestone]
lean:
statement_sha: c0365770f4b78ca6
---

## Statement

(a) If the statement of S37062 (LE) holds for a vector $\phi$ vanishing on $Y_{B_1}\cup Y_{B_2}$, then the statement of S37342 (LE$_Y$) holds for $\phi$. (b) If S37342 holds for every $\phi=W_a\otimes W_b$ with $B_1,B_2$ its two blocks, then S37105 holds with $p_*=2$ and every $A\ge1$; with S37106 this gives $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ and $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $\epsilon<\frac17$ and large $m,n$.

## Description

(a) LE supplies $T,t$ with no padding sub-sum at all. (b) $W_a\otimes W_b$ vanishes on $Y_{B_1}\cup Y_{B_2}$; the $T,t$ of LE$_Y$ exclude every $P$ (any size $r_0$) at each block with $\dim\pi_{B_i}(A_t)\ge2$, in particular at each block with $\dim\pi_{B_i}(A_t)\ge\max(2,r_0^A)$; S37105 is existential in $(T,t)$; S37106 at $A=1$ gives $\epsilon<\min(\frac17,\frac12)$. Pure specialization, as S37063. Only the $W_a\otimes W_b$ instances of S37342 are used in (b).

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Section 1.5 (Proposition 6).

## History

- 2026-11-23 created in round 56 by line 03.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); deprecated in favour of S37481 (referee).
