---
id: S4477
aliases: [S4477]
kind: proposition
title: The single-core quadric pattern has at most 8 petals, by the minimum distance of RM(2,n), so its depth is at most 6
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S0544, S4471]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T06.md]
superseded_by:
tags: [round39, full-support, reed-muller, example, barrier]
lean:
statement_sha: 668e724b6b8de58b
---

## Statement

Let $q_1,\dots,q_k$, $k\ge2$, have degree at most 2 on $\mathbb F_2^n$, such that at every $x$ the set $\{j:q_j(x)=0\}$ is $[k]$ or a singleton, with $F_0=\bigcap_j\{q_j=0\}\ne\emptyset$ and each $F_j=\{q_j=0\}\setminus F_0$ non-empty. Then $k\le8$, and
$$\mathbf 1_{F_0}=\frac{k-2+\sum_j(-1)^{q_j}}{2(k-1)}$$
has depth $2+2v_2(k-1)\le6$, with equality only at $k=5$.

## Description

$q_a+q_b$ is a non-zero word of $\mathrm{RM}(2,n)$ with support $F_a\sqcup F_b$, so $|F_a|+|F_b|\ge2^{n-2}$. At most one petal has fewer than $2^{n-3}$ points, so $(k-1)2^{n-3}<2^n$. The value $k=5$ occurs at S4471. So the gap of length 4 there does not lengthen along this pattern. This is the one place where the distance of the phases as a code enters the chain. Whether Smith gaps of length more than 4 exist for Clifford phases stays open.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 2, Proposition 2.4.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T06.md`): Correct. Atoms partition the cube, $q_a+q_b$ has support $F_a\sqcup F_b$, RM(2,n) distance gives $k\le8$; identity and depth table $2,4,2,6,2,4,2$ recomputed for $k=2,\dots,8$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
