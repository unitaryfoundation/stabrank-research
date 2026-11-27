---
id: S35264
aliases: [S35264]
kind: theorem
title: reduction - PG below 3/2 (S35211) implies chi(W_m (x) W_m (x) W_m) >= c m^(2+eps) and gamma(m,m) >= c m^(4/3+eps)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S35211]
concludes: [S35263]
related: [S34739, S1125, S0320, S0338, S35265]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [W-state, third-layer, reduction, goal-chain, support-rank]
lean:
statement_sha: db0cecadd15d7ec2
---

## Statement

If there are $\beta<\frac32$ and $C_0$ with $N(K)\le C_0K^\beta$ for all $K$ (the statement of [[S35211]]), then for all $m\ge1$, $\chi(W_m^{\otimes3})\ge(m^3/C_0)^{1/\beta}$ and $\chi(W_m\otimes W_m)\ge(m^2/C_0)^{1/\beta}$, where $\frac3\beta>2$ and $\frac2\beta>\frac43$.

## Description

Proof. A vector supported on weight 3 vanishes on $E_n$, so if its rank is $K$ its support is at most $N(K)$. Apply this to $W_m\otimes W_m\otimes W_m$ on three disjoint blocks (support $m^3$) and to $W_m\otimes W_m\otimes|1\rangle$ (support $m^2$, rank $\chi(W_m\otimes W_m)$).

So S35211 implies [[S35263]], and also a superlinear $\gamma(m,m)$, which gives $\chi(D^{2m}_2)\ge\gamma(m,m)\ge c\,m^{4/3+\varepsilon}$ by [[S0320]], i.e. [[S1125]]. Contrapositive (the adversary's thresholds): $\gamma(m,m)=O(m^{4/3})$ or $\chi(W_m^{\otimes3})=O(m^2)$ refutes S35211. Current upper bounds are $m^2/4$ and $m^3/8$.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Proposition 1.10(b), (d).

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
