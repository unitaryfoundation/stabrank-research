---
id: S0747
aliases: [S0747]
kind: theorem
title: reduction - the universal enlargement law S0746 implies the layer enlargement law S0745
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0100, S0101]
assumes: [S0746]
concludes: [S0745]
related: [S0744, S0740]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [reduction, exchange, relaxed]
statement_sha: 80c27793869a460c
---

## Statement

If [[S0746]] holds with constants $(C,\delta)$, put $\delta'=\min(\delta,1)$. Then [[S0745]] has a positive answer with parameters $(k,C,\delta'/2)$ for every integer $k>6C/\delta'$.

## Description

Route 07 of round 29, §8. Apply [[S0746]] to a rank-attaining span $V$ of $t=\mathbf 1_{\Lambda_k}$ ($\dim V=\chi(D^n_k)$, $t\in L_V$). This gives $V'\ni t$ with $\dim V'\le(n\chi)^C$ and $e^{\min}(V',t)\le n^{1-\delta}\le n^{1-\delta'}$. A lattice-maximal basis of $V'$ ([[S0101]]) is a representation with at most $(n\chi)^C$ pieces in total, all of valuation $\ge-n^{1-\delta'}$. With $T=\lfloor n^{1-\delta'/2}\rfloor$, for large $n$ we have $n^{1-\delta'}\le\frac2k(T+1-a_N)-3$. So items 1 and 2 of [[S0745]] hold with $\delta'/2\in(0,1)$, and $k\cdot\delta'/2>3C$, $k\ge7$. The passage to $\delta'=\min(\delta,1)$ keeps S0745's requirement $\delta\in(0,1)$. Together with [[S0744]]: S0746 implies the goal.

## Evidence

`attacks/round29-depth/07-target-lever.md` §8, proof of S0747.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): Statement uses $\delta'=\min(\delta,1)$ so that the parameter $\delta'/2$ lies in $(0,1)$ as S0745 requires.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
