---
id: S34462
aliases: [S34462]
kind: theorem
title: chi^(2)(W_5) = 5, hence chi^(2)(W_b) >= ceil(b/2)+2 for every b >= 4 and no robust family of excess one beyond b = 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33862, S34460, S34461]
related: [S33863, S33865, S34160, S34464]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [W-state, robust-rank, exact-values, lower-bound]
lean:
statement_sha: 6b1f7117033227e8
---

## Statement

$\chi^{(2)}(W_5)=5$. Consequently $\chi^{(2)}(W_b)\ge\lceil b/2\rceil+2$ for every $b\ge4$, i.e. no $b\ge4$ admits $\chi(W_b)+1$ stabilizer states with $W_b$ in the span of any $\chi(W_b)$ of them.

## Description

Line 59, Theorem 8. Upper bound $3+2$ from $W_5=W_3\otimes|00\rangle+|000\rangle\otimes W_2$. Lower bound: a $4$-member family would be a circuit spanning a $3$-dimensional $V\ni W_5$ in $\mathcal O_5$ ([[S34461]] (c)). Tools:
- each frame point lies in at least two supports;
- a hyperplane projector maps $W_5$ to $W_{|I|}\otimes|0\rangle$, so at most $4-\chi^{(2)}(W_{|I|})$ members lie in the opposite hyperplane;
- full-support states are determined by their values off the frame.

First $V\cap\mathbb C^{E}=\mathbb CW_5$. Then the junk parts of the four members are pairwise non-proportional in a $2$-dimensional space, so each junk point is missed by at most one member. Case I (a full-support member) uses Lemma A of line 49 and the ratio structure; Case II (no full member) is a count over the flats of $O_5$.

The consequences use the peel $D(b)\ge D(b-2)$ ([[S34460]]) and $D(4)=2$ ([[S33862]]). The result kills the point-pencil route to a slope below $\frac56$ ([[S34464]]).

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
