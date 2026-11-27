---
id: S35304
aliases: [S35304]
kind: theorem
title: junk budget for any target - a combination of |T| stabilizer states with total junk B on the weights 7, 11, ... is nonzero on at most (|T|/6)(log2(1 + B/|T|) + 6)^3 weight-3 points
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34733]
assumes: []
concludes: []
related: [S34554, S34739, S35211, S35305, S35310]
proofs: [attacks/round53-pg/03-low-dimension-normal-form.md]
referees: [attacks/round53-pg/07-referee-03.md]
superseded_by:
tags: [Dicke, third-layer, junk, counting, support-form]
lean:
statement_sha: 9b7a7ae73ada0b80
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (\mathrm{mod}\ 4),\ |x|\ge7\}$. For every $n$, every finite set $T$ of stabilizer states with scalars $c_s$, $f=\sum_{s\in T}c_ss$, $Y=\{y:|y|=3,\ f(y)\ne0\}$ and $B=\sum_{s\in T}|\operatorname{supp}s\cap E_n|$:
$$|Y|\ \le\ \frac{|T|}6\Big(\log_2\big(1+\tfrac B{|T|}\big)+6\Big)^3 .$$
In particular this holds with $Y=\operatorname{supp}\psi$ for every $T$ spanning a vector $\psi$ supported on the weight-3 strings, and with $Y=\{|y|=3\}$ for every $T$ with $\sum c_ss=\delta_{n,3}$ on $\{|x|\equiv3\ (4)\}$.

## Description

[[S34733]](b) with the target freed. Proof: each $y\in Y$ lies in the support of some term, so $|Y|$ is at most the sum of the weight-3 counts of the terms; [[S34733]](a) bounds the count of a term with junk $J$ by $\frac16v(J)$, $v(J)=(\log_2(1+J)+6)^3$, and Jensen for the concave $v$ finishes. Uses: the $M$-problem ([[S34554]]) and the support form of round 53 (vectors supported on $\Lambda_3$, PG [[S34739]], [[S35211]]). With the basis decomposition it shows that the junk-$L$ rank of a $\Lambda_3$-supported vector is its support size up to $(\log_2(1+L)+6)^3/6$ ([[S35310]]).

## Evidence

`attacks/round53-pg/03-low-dimension-normal-form.md`, Section 1.1, Lemma A.

## History

- 2026-11-22 created in round 53 by line 03.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
