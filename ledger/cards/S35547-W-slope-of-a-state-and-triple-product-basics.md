---
id: S35547
aliases: [S35547]
kind: lemma
title: triple W product basics - monotone, subadditive, sandwiched by gamma and the additive bound; the W-slope lambda(phi) = lim chi(W_c (x) phi)/c exists and chi(W_a (x) W_b (x) W_c) >= c lambda(W_a (x) W_b)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030, S0317, S0350]
assumes: []
concludes: []
related: [S34138, S32804, S35549]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [W-state, product, slope, third-layer]
lean:
statement_sha: 1fa75233062450da
---

## Statement

Let $\Gamma(a,b,c)=\chi(W_a\otimes W_b\otimes W_c)$ and $\gamma(a,b)=\chi(W_a\otimes W_b)$. Then $\Gamma$ is symmetric, nondecreasing and subadditive in each argument, and
$$\max\{\gamma(a,b),\gamma(a,c),\gamma(b,c),\ \lceil\tfrac a2\rceil+\lceil\tfrac b2\rceil+\lceil\tfrac c2\rceil-2\}\le\Gamma(a,b,c)\le\gamma(a,b)\lceil\tfrac c2\rceil .$$
For every state $\phi$ the limit $\lambda(\phi)=\lim_{c\to\infty}\chi(W_c\otimes\phi)/c$ exists and equals $\inf_c\chi(W_c\otimes\phi)/c$; for $\phi=W_a\otimes W_b$ it satisfies $\max(\lambda(a),\lambda(b))\le\lambda(W_a\otimes W_b)\le\gamma(a,b)/2$, where $\lambda(a)$ is the slope of [[S0350]], and $\Gamma(a,b,c)\ge c\,\lambda(W_a\otimes W_b)$ for every $c$.

## Description

Monotonicity by $\langle0|$ on one qubit, subadditivity from $W_{c+c'}=W_c\otimes|0^{c'}\rangle+|0^c\rangle\otimes W_{c'}$, the lower bounds by restricting a block to a weight-one point and by [[S0317]] at $k=3$, the upper bound from the pairing decomposition of $W_c$ ([[S0030]]). The slope exists by Fekete's lemma (subadditivity in $c$ holds for any $\phi$). Consequence: polynomial growth $\lambda(W_m\otimes W_m)\ge m^\epsilon$ implies S34138 without any hypothesis on $\gamma(m,m)$. Today every known lower bound on a W-slope is $\frac12$ (even $\lambda(3)>\frac12$ is open, [[S32804]]).

## Evidence

`attacks/round53-pg/10-triple-product.md`, Lemma 1.1.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
