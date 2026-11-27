---
id: S35541
aliases: [S35541]
kind: theorem
title: reduction - JP3 (superlinear rank of the triple product of weight-5,9,13,... indicators) implies S34138; conversely S34138 forces gamma(m,m) + chi(J_m^(x)3) superlinear
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35540]
assumes: [S35546]
concludes: [S34138]
related: [S0338, S33281]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [W-state, product, junk, reduction, third-layer]
lean:
statement_sha: 05f0fc685f6ee22e
---

## Statement

If S35546 holds, i.e. $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})\ge m^{1+\epsilon}$ for some $\epsilon>0$ and all large $m$, then $\chi(W_m^{\otimes3})\ge m^{1+\epsilon/2}$ for all large $m$, so S34138 holds.

## Description

Write $y=\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})$, $g=\gamma(m,m)$, $\Gamma=\chi(W_m^{\otimes3})$, $\rho=12m+44$. By S35540(b), $y-6g-\rho\le\Gamma\le y+6g+\rho$, and $\Gamma\ge g$ by restricting one block to a weight-one point. Then $7\max(g,y-6g-\rho)\ge y-\rho$, so $\Gamma\ge\max(g,\frac{y-\rho}7)\ge\frac{g+y-\rho}8$, which gives the statement for large $m$.

Converse (also proved in the file, Corollary 1.3(ii)): if $\Gamma\ge m^{1+\epsilon}$ then $6(g+y)\ge m^{1+\epsilon}-\rho$. So S34138 holds iff $\gamma(m,m)+\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})$ is superlinear, and in the regime $\gamma(m,m)\le m^{1+o(1)}$, the only one where S34138 is open, S34138 is equivalent to S35546. The layer-2 analogue (S35540(a)): $\gamma(m,m)\ge m^{1+\epsilon}$ iff $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes2})$ is superlinear.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Corollary 1.3(ii), (iii).

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
