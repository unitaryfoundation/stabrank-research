---
id: S37481
aliases: [S37481]
kind: theorem
title: LE_Y at W_a x W_b implies the NP-B existence form S37105 with p_* = 2 and every A, hence the second-layer milestone for every epsilon < 1/7
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001]
assumes: [S37342]
concludes: [S37105]
related: [S37343, S37480, S37106, S37062, S37063, S37344, S37170, S0339, S1125]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: [attacks/round56-milestone/07-referee-03.md]
superseded_by:
tags: [padding, reduction, W-state, second-layer, milestone]
lean:
statement_sha: 4b637f01758539e8
---

## Statement

If the statement of S37342 holds for every $\phi=W_a\otimes W_b$ ($a,b\ge1$) with $B_1,B_2$ its two blocks, then S37105 holds with $p_*=2$ and every $A\ge1$; with S37106 this gives $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ and $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $\epsilon<\frac17$ and all large $m,n$.

## Description

Part (b) of S37343, split off with S37480. Proof: $W_a\otimes W_b$ vanishes on $Y_{B_1}\cup Y_{B_2}$; LE$_Y$ gives one optimal $T$ ($|T|=\gamma(a,b)$) and one top $t$, independent of $r_0$, with no shared-Pauli padding of any size at each block with $\dim\pi_{B_i}(A_t)\ge2$; S37105 asks this only at blocks with $\dim\pi_B(A_t)\ge\max(p_*,r_0^A)\ge2$ and only for $|P|\le r_0$, and is existential in $(T,t)$. S37106 at $A=1$ gives $\epsilon<\min(\frac17,\frac12)$. Only the $W_a\otimes W_b$ instances of S37342 are used, and only at even shapes if the descent starts at even $m$.

Restatement check: not a restatement of S1125 (it posits a configuration in some optimal decomposition, no size hypothesis). But no lower bound on $\gamma$ short of the exact even-shape values of S0339 is known to imply the hypothesis: S0339 at even shapes makes the product decomposition optimal, every profile-minimal optimal decomposition an exact grid partition (S37103), every top term then has a private point and is padded by no sub-sum (S37200(a)), so LE and LE$_Y$ hold there (as S37170 for S37105); S0339 is quadratic. Value if the ULL route (S37025, exponent about $0.0718$) is completed: this route would give the larger exponent $\frac17$. Not norm-based itself; the conclusion uses S37106, NORM-BASED through S36823.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Section 1.5 (Proposition 6); refereed in `attacks/round56-milestone/07-referee-03.md` §1.6 (quantifier check against S37105, restatement caveat G5).

## History

- 2026-11-23 created by referee 07 of round 56 as the split of S37343(b) (fixes G5, G7 of `07-referee-03.md`).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
