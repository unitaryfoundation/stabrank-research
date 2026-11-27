---
id: S35752
aliases: [S35752]
kind: proposition
title: UDmin (S35656) is false for every gamma < 1/3, and for gamma = 1/3 with C < 6^(1/3) - lift one basis term of the trivial decomposition of D^n_3 to the odd hyperplane
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35655]
assumes: []
concludes: []
related: [S35656, S35659, S35750, S35651]
proofs: [attacks/round53-pg/16-referee-13.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, staircase, adversary, refutation]
lean:
statement_sha: 408a0a34bdcb4ae7
---

## Statement

Let $\tau=\{1,2,3\}$. For every $n\ge5$ there is a set $T$ of $\binom n3+n-1<n^3/6$ pairwise non-proportional stabilizer states with odd-weight supports and $\delta_{n,3}=\sum_{t\in T}c_tt$, all $c_t\in\{\pm1\}$, in which the only state whose support contains $\mathbf 1_\tau$ is $\mathbf 1_{\mathrm{Odd}}$, of support dimension $n-1$. Consequently UDmin$(\gamma,C)$ ([[S35656]]) is false for every $\gamma<\frac13$ and every $C$, and for $\gamma=\frac13$ and every $C<6^{1/3}$.

## Description

Start from the basis decomposition $\sum_{|y|=3}|y\rangle$ and replace $|\mathbf 1_\tau\rangle$ by its staircase lift to $\mathrm{Odd}$ ([[S35655]](a),(b)): $|\mathbf 1_\tau\rangle=\mathbf 1_{\mathrm{Odd}}-\sum_{j=1}^{n-1}\mathbf 1_{F'_j}$, with the basis of the even-weight code chosen so that $w_1=e_4+e_5$ (then the point piece $F'_1=\{\mathbf 1_\tau+w_1\}$ has weight $5$ and merges with nothing). The pieces have distinct dimensions $0,\dots,n-2$, partition $\mathrm{Odd}\setminus\{\mathbf 1_\tau\}$ and avoid $\mathbf 1_\tau$; on every other weight-3 point the sum is $1-1+1=1$. $|T|=\binom n3+n-1$, and $\binom n3+n-1<n^3/6$ because $-3n^2+8n-6<0$. UDmin needs $n-1\le C|T|^\gamma<C(n^3/6)^\gamma$ at $\tau$, which fails for large $n$ in the stated ranges.

Meaning: the useful range of UDmin is $\frac13\le\gamma<\frac23$ (above $\frac23$ it gives nothing through [[S35658]]). For $\gamma<\frac13$ the same refutation follows from Proposition 1.6(a) of line 13 ([[S35659]](b)) applied to the basis decomposition, in which every triple is covered once (at $\gamma=\frac13$ that route needs $C<3^{1/3}$). Nothing is known against UDmin at $\gamma=\frac12$: a violation there needs a decomposition with fewer than $(n/C)^2$ terms in which some triple has few covering terms.

## Evidence

`attacks/round53-pg/16-referee-13.md`, Section 1, verdict on S35656.

## History

- 2026-11-22 created in round 53 by referee line 16 (review of line 13).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
