---
id: S36631
aliases: [S36631]
kind: proposition
title: product configurations need quadratic size - a multiset of product stabilizer states that survives every row-type bra <1| (x) b on B at least ceil(m/2) times has at least (125/256) m ceil(m/2) members
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0030]
assumes: []
concludes: []
related: [S36590, S36593, S36633, S36594]
proofs: [attacks/round55-beyond-linear/05-referee-04.md]
referees: []
superseded_by:
tags: [second-layer, W-state, survival-count, product-states, round55]
lean:
statement_sha: 5d7b41f4a442c7ac
---

## Statement

Let $|A|=|B|=m$ and let $P$ be a finite multiset of product stabilizer states on $A\cup B$ such that for every $x_0\in B$ and every $b\in\{\langle0|,\langle+|,\langle-|,\langle+i|,\langle-i|\}^{B\setminus\{x_0\}}$ at least $\lceil m/2\rceil$ members $p\in P$ satisfy $(\langle1|_{x_0}\otimes\langle b|)\,p\ne0$. Then $|P|\ge\frac{125}{256}\,m\lceil m/2\rceil$.

## Description

The hypothesis is a family of survival counts for $W_A\otimes W_B$: $(\langle1|_{x_0}\otimes\langle b|)(W_A\otimes W_B)=\kappa W_A$ with $\kappa\ne0$, of rank $\lceil m/2\rceil$ by [[S0030]]. So every decomposition of $W_A\otimes W_B$ satisfies it, and so does every configuration admissible in the sense of Q-SK ([[S36593]], corrected [[S36633]]). Proof: for $p=\bigotimes\phi_x$ let $N(p)$ be the set of $y\in B$ with $\phi_y\ne|0\rangle$. The letter $|0\rangle$ is orthogonal to no bra of the alphabet, and every other single-qubit stabilizer state is orthogonal to exactly one. So for uniform $b$ the expected number of survivors at $x_0$ is $\sum_p\mathbf 1[x_0\in N(p)](4/5)^{|N(p)|-1}\ge\lceil m/2\rceil$. Summing over $x_0$, $\sum_pt_p(4/5)^{t_p-1}\ge m\lceil m/2\rceil$ with $t_p=|N(p)|$, and $t(4/5)^{t-1}\le256/125$ (maximum at $t=4,5$).

Role: product configurations are shallow (every image under $\mathcal M(1,3)$ has Schmidt exponent $\le1$ at every cut), so after doubling, PMK ([[S36630]]) holds for them automatically and admissibility reduces to survival. So Q-SK holds with exponent $1$ on product configurations. The same count gives $O(1)$ per member, hence $\Omega(m^2)$ members, for $X$-basis GHZ states $(|+\rangle^{\otimes Y}-|-\rangle^{\otimes Y})\otimes|0\rangle$. This contrasts with [[S36590]], where $O(m)$ random (near-maximally entangled) states meet every survival count. The quantity that matters is survival under deep bras per free coordinate, the subject of SE ([[S36594]]).

## Evidence

`attacks/round55-beyond-linear/05-referee-04.md`, Section 1.5(d), Proposition R1.

## History

- 2026-11-22 created in round 55 by the referee of line 04 (file 05).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
