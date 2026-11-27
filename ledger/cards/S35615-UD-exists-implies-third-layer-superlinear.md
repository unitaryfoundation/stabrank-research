---
id: S35615
aliases: [S35615]
kind: theorem
title: UD-exists with exponent mu < 2/3 implies chi(D^n_3) >= c n^(3/(1+3 mu)), a superlinear third layer, by the covering count
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S35614]
concludes: [S33281]
related: [S35507, S35500, S35617, S35610]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, dimension, reduction]
lean:
statement_sha: ccc6ffdab37c6814
---

## Statement

If $\delta_{n,3}=\sum_{t\in T}c_tt$ with $K=|T|$ and some set $T_0\subseteq T$ of terms whose supports together contain at least half of the weight-3 strings satisfies $\dim(\operatorname{supp}t\cap\mathrm{Odd})\le CK^\mu$ for $t\in T_0$, with $CK^\mu\ge2$, then $K^{1+3\mu}\ge\frac3{8C^3}\binom n3$. In particular [[S35614]] with exponent $\mu<\frac23$ and constant $C$ implies $\chi(D^n_3)\ge c\,n^{3/(1+3\mu)}$ for large $n$, with $c=c(C,\mu)>0$, hence [[S33281]].

## Description

Covering: each weight-3 string in a support of $T_0$ is counted there, a flat of dimension $d$ holds at most $\beta(d)\le\frac{(d+1)^3}6$ weight-3 strings ($d\ge2$), so $\frac12\binom n3\le K\cdot\frac{8C^3K^{3\mu}}6$. Odd parts may be taken first (round 52 (N1)): they do not change the weight-3 points or increase $|T|$. Exponent $\frac65$ at $\mu=\frac12$, superlinear exactly for $\mu<\frac23$. Compare [[S35507]] (rms over all terms, through [[S35500]], superlinear for every exponent $<1$ in the $K$-form): the present form needs only covering terms, which is what the face lever can reach ([[S35617]]).

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 2.6 (Theorem 2.6(a)).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
