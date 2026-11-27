---
id: S39908
aliases: [S39908]
kind: proposition
title: calibration of the gain - S4484 at k = 1 excludes only G(m) above min(2 ceil(m/2), 3 2^ceil(m/2) / (2 Q(m-1))), nothing in [1, floor(m/2)+2]; for m >= 5 no decomposition of W_m uses only symmetric phases; |fs(W_m) - fs(h_m)| <= 4 for the heavy part h_m = 1[|x| = 1 mod 4, |x| >= 5]
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S4484, S4481, S38645, S39601, S0030]
assumes: []
concludes: []
related: [S4532, S39901, S39902, S39903, S39526, S4488]
proofs: [attacks/round61-gain/01-formulation-small-cases.md]
referees: [attacks/round61-gain/05-referee-01.md]
superseded_by:
tags: [full-support, W-state, gain, barrier, mod-4, direct-sum, calibration, round61]
lean:
statement_sha: ea5caf5fb5242a9b
---

## Statement

For $m\ge2$:
(a) S4484 applied to $D^m_1=W_m$ yields exactly $G(m)\le2\lceil m/2\rceil$ and $G(m)\le\frac32\,2^{\lceil m/2\rceil}/Q(m-1)$ (and an additive clause implied by S4481(3)). For $m\ge4$ the first is no stronger than $G(m)\le\lfloor m/2\rfloor+2$ (S39601(a)), and for large $m$ the second is weaker than it.
(b) If $m\ge5$, $W_m$ is not in the span of the symmetric phases $i^{\ell|x|}(-1)^{b\binom{|x|}2}$.
(c) With $h_m=\mathbf 1[|x|\equiv1\ (\mathrm{mod}\ 4),\ |x|\ge5]$: $|\mathrm{fs}(W_m)-\mathrm{fs}(h_m)|\le4$. If $g$ agrees with $W_m$ at all weights $\le4$, a lower bound for $\mathrm{fs}(g)$ that holds for every such $g$ is at most 4.

## Description

Proofs.
- (a) Put $g=\mathrm{fs}(W_m)/Q(m)\in[\frac12G(m),G(m)]$. S4484(1) gives $g\le\chi(W_m)=\lceil m/2\rceil$ (S0030). S4484(2) at $k=1$ is S4481(3) divided by $Q(m-1)$. By S4532, $Q(m-1)\le7^{\lceil(m-1)/6\rceil}$, so the right side of the second bound is at least $2^{(1/2-\log_27/6)m-O(1)}\ge2^{0.03m-O(1)}$.
- (b) Symmetric phases are functions of $|x|$ mod 4 (L04 note §0), and $W_m$ separates weights 1 and 5.
- (c) $f_4=h_m+W_m$ with $\mathrm{fs}(f_4)\le4$ (S38645(a)), and $f_4$ agrees with $W_m$ at all weights $\le4$.

Meaning.
- S4484's direct-sum barrier says that a proof of $\mathrm{fs}(W_m)\ge gQ(m)$ reproves $\chi(W_m)\ge g$, which is free at $k=1$. So it does not block GAIN$_\eta$ for any $\eta\le1$. GAIN$_\eta$ with $\eta>1$ is false by S39601(a).
- Counting the $m$ isolated point problems as needing disjoint phase sets would give $G\ge m$, which is false for $m\ge5$. A direct-sum count must allow at least pairwise sharing, as the pair terms do.
- The whole gain lives on the weights $5,9,13,\dots$. Constructions must break $S_m$-symmetry (the full-support, $m\ge5$, PROVED case of S38645's SKETCH). Lower-bound arguments must read weight $\ge5$, as the pinning hyperplane $\{x_2+\dots+x_m=0\}$ does.
- For $m\le4$, $W_m=f_4$; this is the cause of $G(4)=1$.
- Ball analogue: $B_n$ agrees with $\frac12(1+(-1)^{e_2})$ on weights $\le3$, so lower bounds for $\beta(n)$ beyond 2 must read weight $\ge4$.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.5.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
