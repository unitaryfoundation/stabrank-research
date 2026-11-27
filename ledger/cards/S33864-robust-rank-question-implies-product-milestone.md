---
id: S33864
aliases: [S33864]
kind: theorem
title: a robust rank of W_b above slope one (S33863) implies the product milestone lambda_0(a) > 1 (S33596)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33862]
assumes: [S33863]
concludes: [S33596]
related: [S33375]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, reduction, product-class, robust-rank]
lean:
statement_sha: 3f131787813e392c
---

## Statement

If $\liminf_b\chi^{(A)}(W_b)/b>1$ for some integer $A\ge1$ (the question [[S33863]]), then $\lambda_0(2A-1)=\lim_bP_0(2A-1,b)/b>1$, which answers [[S33596]] positively.

## Description

Line 41, Question 4 and Proposition 3 (b). The proof is one line: $\lceil(2A-1)/2\rceil=A$, so $P_0(2A-1,b)\ge\chi^{(A)}(W_b)$ by [[S33862]] (b). The implication is easy. Its value is that it moves the milestone to a one-sided statement about $W_b$ on the side whose dimension grows. The known caps on one-sided counting ([[S33440]], [[S33373]], [[S33861]]) do not apply to that side.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
