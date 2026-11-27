---
id: S35540
aliases: [S35540]
kind: theorem
title: junk localization for W products - chi(W_a (x) W_b (x) W_c) is within O(gamma + a + b + c) of the rank of the product of the weight-5,9,13,... indicators
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030, S34132]
assumes: []
concludes: []
related: [S34138, S0339, S0338, S34130, S0317]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [W-state, product, junk, barrier, third-layer]
lean:
statement_sha: e50058e63a18c4f2
---

## Statement

For $n\ge1$ let $E^{(1)}_n=\{x\in\mathbb F_2^n:|x|\equiv1\pmod4,\ |x|\ge5\}$, $J_n=\mathbf 1_{E^{(1)}_n}$, and $\gamma(a,b)=\chi(W_a\otimes W_b)$. For all $a,b,c\ge1$:

(a) $\big|\gamma(a,b)-\chi(J_a\otimes J_b)\big|\le2\lceil a/2\rceil+2\lceil b/2\rceil+8$;

(b) $\big|\chi(W_a\otimes W_b\otimes W_c)-\chi(J_a\otimes J_b\otimes J_c)\big|\le R(a,b,c):=8+2\sum_{\{x,y\}\subset\{a,b,c\}}\big(\gamma(x,y)+2\lceil x/2\rceil+2\lceil y/2\rceil+4\big)$, and $R(m,m,m)\le6\gamma(m,m)+12m+44$;

(c) for $k$ blocks of sizes $a_1,\dots,a_k$, $\big|\chi(\bigotimes_bW_{a_b})-\chi(\bigotimes_bJ_{a_b})\big|\le5^k\max_{|S|=k-1}\chi(\bigotimes_{b\in S}W_{a_b})$.

Moreover $W_a\otimes W_b\otimes W_c+J_a\otimes J_b\otimes J_c$ has rank at most $R(a,b,c)$ and agrees with $W_a\otimes W_b\otimes W_c$ at every string outside $E^{(1)}_a\times E^{(1)}_b\times E^{(1)}_c$.

## Description

With $\sigma_n=\mathbf 1_{\{|x|\equiv1\,(4)\}}$ (rank $\le2$, the identity of [[S34132]]) and $\delta_n=W_n-J_n=2W_n-\sigma_n$ one has $W=\frac12(\sigma+\delta)$, $J=\frac12(\sigma-\delta)$ in each block, and expanding
$\bigotimes W-(-1)^k\bigotimes J=2^{1-k}\sum_{S\subsetneq[k],\,|S|\not\equiv k\,(2)}\sigma^{\otimes([k]\setminus S)}\otimes\delta^{\otimes S}$
removes the all-$\delta$ term. Concretely $W^{\otimes2}-J^{\otimes2}=\frac12(\sigma\delta+\delta\sigma)$ and $W^{\otimes3}+J^{\otimes3}=\frac14(\sigma\sigma\sigma+\sigma\delta\delta+\delta\sigma\delta+\delta\delta\sigma)$. Ranks: $\chi(\delta_n)\le\lceil n/2\rceil+2$ ([[S0030]]), $\chi(\delta_x\otimes\delta_y)\le\gamma(x,y)+2\lceil x/2\rceil+2\lceil y/2\rceil+4$, and in general $\chi(\delta^{\otimes S})\le3^{|S|}\max_{|S'|=k-1}\chi(W^{\otimes S'})$ by restriction monotonicity.

Meaning. The sieve product $\sigma^{\otimes3}$ (rank $\le8$) differs from $W_m^{\otimes3}$ wherever some block weight is in $\{5,9,\dots\}$. This theorem localizes further: modulo $6\gamma(m,m)+O(m)$ terms, only the corner where all three block weights are heavy matters. Links $\langle e_v|_{B_b}$, codegree links, and every argument that only uses the target off that corner certify at most $6\gamma(m,m)+12m+44$. Hence in the open regime of [[S34138]] ($\gamma(m,m)\le m^{1+o(1)}$) the question is exactly the rank of $J_m^{\otimes3}$ (S35546, S35541), and superlinear $\gamma(m,m)$ is exactly superlinear $\chi(J_m^{\otimes2})$. Sanity checks at $a=b=5$, where $J_5=\delta_{11111}$, are in the proof file.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Section 1.2 (Theorem 1.2, Corollary 1.3).

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
