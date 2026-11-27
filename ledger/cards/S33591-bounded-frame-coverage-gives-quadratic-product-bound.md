---
id: S33591
aliases: [S33591]
kind: proposition
title: bounded frame coverage - a product decomposition of W_a (x) W_b whose L-factors each contain at most t weight-one strings has at least a ceil(b/2)/t terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0301]
related: [S33375, S33590, S0339]
proofs: [attacks/round52-first-rungs/32-two-sided-products.md]
referees: [attacks/round52-first-rungs/37-referee-32.md]
superseded_by:
tags: [W-state, lower-bound, product-class]
lean:
statement_sha: 7c4acd34f32c7b2a
---

## Statement

Let $T=\{c_ju_j\otimes v_j\}$ be a decomposition of $W_a\otimes W_b$ with stabilizer states $u_j$ on the $a$ qubits $L$ and $v_j$ on the $b$ qubits $R$, and let $t=\max_j|\operatorname{supp}(u_j)\cap\{e_1,\dots,e_a\}|$. Then $|T|\ge a\lceil b/2\rceil/t$. In particular, if every $u_j$ has support of affine dimension at most $d$, then $|T|\ge a\lceil b/2\rceil/(d+1)$. The same holds with $L$ and $R$ exchanged.

## Description

Line 32, Proposition 2. The bra $\langle e_i|$ on $L$ maps the target to $W_b$ and keeps exactly the terms with $e_i\in\operatorname{supp}u_j$, so at least $\lceil b/2\rceil$ of them ([[S0030]]); sum over $i$. A support flat meets the affinely independent frame in at most $\dim+1$ points. So in the product class a quadratic lower bound fails only through terms covering unboundedly many frame rows on both sides, which carry junk (the affine hull of $t\ge3$ frame points has $2^{t-1}-t$ junk points). On the block decompositions of [[S0319]] one has $t=3$ and the bound is about $ab/6$.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/37-referee-32.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
