---
id: S35353
aliases: [S35353]
kind: theorem
title: reduction - PG_k with beta < k/2 at some layer k >= 3 implies chi(D^n_k) >= n^(2+eps), i.e. S0622, hence the goal
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35345, S0623]
assumes: [S35352]
concludes: [S0622]
related: [S35212, S35211, S0023, S35341]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, reduction, ladder, general-k, goal-chain]
lean:
statement_sha: 9270008fda4ae964
---

## Statement

If for some $k\ge3$, $\beta<\frac k2$ and $C$, every nonzero $g$ supported on the weight-$k$ layer satisfies $|\mathrm{supp}\,g|\le C\chi(g)^\beta$ ([[S35352]]), then $\chi(D^n_k)\ge\big(n^k/(k^kC)\big)^{1/\beta}$ for all $n\ge k$; hence for every $\epsilon<\frac k\beta-2$, $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$, which is [[S0622]], and by [[S0623]] $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and large $m$.

## Description

Apply the hypothesis to $\delta_{n,k}$ ([[S35345]](3)) with $\binom nk\ge(n/k)^k$; $\frac k\beta>2$. At $k=3$ this is [[S35212]] in support form (via [[S35341]]). The same holds with the group function $N_k$ (combinations vanishing on $\{|x|\equiv k\ (4)\}\setminus\Lambda_k$).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R4).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
