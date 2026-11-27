---
id: S33502
aliases: [S33502]
kind: theorem
title: full-support rank of the point indicator - Q(n) >= ceil(n/2) + 2 for every n >= 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S4522, S33501]
assumes: []
concludes: []
related: [S4518, S4523, S4532, S4476, S2385]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [full-support, lower-bound, small-n]
lean:
statement_sha: 5dbaf392cb0c3e0d
---

## Statement

Let $Q(n)$ be the least number of full-support stabilizer phases on $\mathbb F_2^n$ whose span contains $\delta_0$ ([[S4522]]). Then $Q(n)\ge\lceil n/2\rceil+2$ for every $n\ge3$.

## Description

One more than the refereed bound $\lceil n/2\rceil+1$ of [[S4518]] at every $n\ge3$; equal to the known values $Q(3)=Q(4)=4$ and to [[S4523]] at $n=5$, and gives $Q(6)\ge5$ against $E(6)\le7$ ([[S4532]]). Proof: $r$ full-support phases spanning $\delta_0$ give $n\le F(r)$ in the notation of [[S33501]], and $F(r)\le2r-4$ for $r\ge3$, $F(2)=2$. The only external input is $Q(3)=4$. The unrefereed [[S2385]] claims $Q(n)\ge n^2/(144\log_2 2n)$, which is stronger only from $n$ of order $10^3$ on. Used for the full-support class of W-gadgets ([[S33505]]).

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 1.4 (Corollary 8).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
