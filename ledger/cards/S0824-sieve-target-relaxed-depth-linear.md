---
id: S0824
aliases: [S0824]
kind: theorem
title: the sieve target has relaxed depth 0 at dimension floor((n+1)/2) and not below floor((n-1)/2) (answers S0751)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0182, S0741, S0820, S0821, S0822]
related: [S0751, S0403, S0743, S0746]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [relaxed, sieve, 0/1-target, round29]
statement_sha: 6d1a4de4a8887205
---

## Statement

Let $n\ge3$, $t_2=\mathbf 1_{\{x\in\mathbb F_2^n:|x|\equiv1\ (4)\}}$ and $r=\lfloor\frac{n-1}2\rfloor$. Then $r\le\chi_R(t_2)\le r+1$. Hence $e^{(K)}(t_2)=0$ for $K\ge\lfloor\frac{n+1}2\rfloor$, $e^{(K)}(t_2)\ge1$ for $K<r$, and for $n\ge7$, $e^{(K)}(t_2)=2$ for $2\le K<r/2$.

## Description

$t_2=\mathbf 1_{\{e_2=0\}}$ on the odd coset $O$, and the polar form of $e_2$ on $\mathrm{dir}\,O$ is the dot product on even-weight vectors, of rank $n-1$ or $n-2$; apply [[S0822]] and [[S0821]]; the value $2$ is [[S0182]]. Answers [[S0751]] (route 07 Question 6.2) **yes**, with linear $K$, optimal up to one state: the depth $2$ of the sieve pair is removable at polynomial (linear) cost, depth $1$ needs $\ge r/2$ states. Exact check `uv run --with numpy python scripts/r29_11_ladder.py 12 200 1` ($n=5..12$). The range $2\le K<r/2$ of the last clause is empty for $n\le10$ and non-empty from $n=11$ on.

## Evidence

`attacks/round29-depth/11-enlargement.md` Corollary B5.3, Computed B5.4.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Sections 5, 12): polar form and half-rank on the odd coset, all three ranges re-derived; independent check `uv run --with numpy python scripts/r29_18_sieve.py 12 20 1` (ladder of $r+1$ stabilizer terms equals $t_2$ for $n=5..12$; at $n=7$, $t_2$ is not a sum of $2$ flat indicators mod $2$, so $\chi_R(t_2)\ge3=r$ there). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
