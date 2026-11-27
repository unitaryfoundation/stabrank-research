---
id: S1928
aliases: [S1928]
kind: question
title: must a layer decomposition with n^(2+eps) terms have deep multiplicity tending to infinity on (n/log n)^k points, and is multiplicity nearly free in spans
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0100]
related: [S1922, S1926, S1726, S1142, S1724, S0832, S0125, S0375]
proofs: []
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [question, Dicke, multiplicity, round30]
statement_sha: 21280eae6d8fbed6
---

## Statement

(a) Fix $k\ge3$ and $0<\epsilon<k-2$. Is there $f(n)\to\infty$ such that every decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $M\le n^{2+\epsilon}$ has at least $(n/\log_2n)^k/2$ points lying in more than $f(n)$ of the $A_l$ with $v_\varpi(b_l)<0$? (b) For a stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ let $\mu^{\min}_W(V)$ be the least $\mu$ such that some stabilizer basis of $V$ has, in its expansion of $\mathbf 1_{\Lambda_k}$, all but at most $(n/\log_2n)^k/2$ points lying in at most $\mu$ deep pieces (pieces with $v_\varpi(b_l)<0$). Are there spans of dimension $\chi(D^n_k)+O_k(n^{k-1})$ with $\mu^{\min}_W(V)\to\infty$?

## Description

(a) is what the atom count cannot reach: [[S1922]] forces only more than $k/(3+\epsilon)-1$ deep pieces at many points, and its losses (ladder factor for quadric level sets, $\binom M{\le\mu}$ intersection patterns) are intrinsic to the atom method. The restriction $\epsilon<k-2$ is needed (for $\epsilon\ge k-2$ the point-state decomposition has no deep pieces). A positive answer at fixed $k$ is implied vacuously by [[S0622]] at that $k$ for every $\epsilon$ below S0622's exponent; a proof avoiding the goal would need an atom-cost bound of degree $o(\mu)$ in $M$, i.e. the multiplicity form [[S1726]] (which would make multiplicity irrelevant altogether). (b) is the multiplicity analogue of "depth is nearly free" ([[S1142]]); S1142's gadgets keep the deep multiplicity $\le3$, and a rigid tower gadget (S0125, S0375) in a small region raises it only on few points, so (b) is open. A positive answer to (b) would show that, like depth, multiplicity can only be constrained over rank-attaining spans, which is how [[S1926]] is posed.

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Sections 4.3 to 4.5.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct after wording fixes by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 8). Changes before the first build: (a) now fixes $0<\epsilon<k-2$, since $\epsilon$ was unquantified and the question is trivially negative for $\epsilon\ge k-2$; (b) defines $\mu^{\min}_W(V)$ unambiguously, as the least $\mu$ attained by some basis off an exceptional set; the Description's "vacuously by S0622" is qualified by S0622's exponent. Status stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
