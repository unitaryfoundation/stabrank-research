---
id: S33834
aliases: [S33834]
kind: lemma
title: direction packing - in a decomposition of W_m with excess K, the terms whose direction space contains a given v have sum of 2^(-dim) at most 2(K+1); at excess 0 every squared Gram row is at most 2 plus a point-partner term
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33065, S33530]
assumes: []
concludes: []
related: [S33534, S33833, S33537]
proofs: [attacks/round52-first-rungs/40-coefficient-bound-W.md]
referees: [attacks/round52-first-rungs/45-referee-40.md]
superseded_by:
tags: [W-state, structure, gram, NORM-BASED]
lean:
statement_sha: 338941fbc0347f96
---

## Statement

Let $S$ be a set of stabilizer states on $m\ge3$ qubits with $W_m\in\operatorname{span}S$ and $K=|S|-\lceil m/2\rceil$; write $d_t$, $V_t$ for the dimension and direction space of the support $A_t$ of $t$. (a) For every $v\ne0$, $\sum_{t\in S:\,v\in V_t}2^{-d_t}\le2(K+1)$. (b) If $K=0$, let $P(t)$ be the set of $t'\ne t$ with $\langle t,t'\rangle\ne0$ and $\beta_{tt'}=\dim(A_t\cap A_{t'})$. Then $\sum_{t'\in P(t)}(2^{\beta_{tt'}}-1)2^{-d_{t'}}\le2(2^{d_t}-1)(1-2^{-d_t})$, and
$$\sum_{t'\in P(t)}\frac{|\langle t,t'\rangle|^2}{\|t\|^2\|t'\|^2}\ \le\ 2(1-2^{-d_t})^2+2^{-d_t}\sum_{t'\in P(t)}2^{-d_{t'}} .$$

## Description

Lemma 6 of the route file. (a): for $v\in V_t$ the $Z$-parts $b$ with $(v,b)$ in the Lagrangian of $t$ form a coset of $V_t^\perp$, and by [[S33065]](i) each $b$ is used by at most $K+1$ terms per sign. (b): non-orthogonal terms at excess $0$ share no Pauli with nonzero $X$-part ([[S33530]](b)), so their cosets avoid that of $t$; sum over $v\in V_t\setminus0$ and use the exact overlap $2^{\beta-d_t-d_{t'}}$. (a) contains [[S33065]](ii). (b) is the $\ell^2$ companion of [[S33534]] for the good partners: when $d_t+\min_sd_s\ge\log_2m$ the squared row is $<3$, so $t$ has at most $3\cdot2^\kappa$ partners of normalized overlap $\ge2^{-\kappa/2}$. It does not bound the operator norm of the Gram matrix, which is what [[S33537]] needs: the open case is many small overlaps adding up coherently.

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/45-referee-40.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
