---
id: S35440
aliases: [S35440]
kind: theorem
title: replacement cost (corrected S35311) - with nonzero coefficients, trading a union G of E-components for low-junk pieces, rest fixed, costs between 6 N_G/(log2(1+L)+6)^3 and N_G terms; replacing one term alone never removes its junk
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34131, S34554, S34732, S34733, S35304]
assumes: []
concludes: []
related: [S35310, S34730, S34739, S35211, S34734]
proofs: [attacks/round53-pg/03-low-dimension-normal-form.md, attacks/round53-pg/07-referee-03.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, normal-form, cancelling-group, correction]
lean:
statement_sha: 8b23457919a91653
---

## Statement

Let $M=\{x\in\mathbb F_2^n:|x|\equiv3\ (4)\}$, $\Lambda_3=\{|x|=3\}$, $E=M\setminus\Lambda_3$, and let $T$ be a finite set of stabilizer states with scalars $c_s\ne0$ ($s\in T$) such that $\sum_{s\in T}c_ss=\delta_{n,3}$ on $M$. Let $G\subseteq T$ be a union of $E$-components of $T$ (components of the graph joining $s,s'$ when $\operatorname{supp}s\cap\operatorname{supp}s'\cap E\ne\emptyset$), $f_G=\sum_{s\in G}c_ss$, $N_G=|\{y\in\Lambda_3:f_G(y)\ne0\}|$, and $B(R)=\sum_{s\in R}|\operatorname{supp}s\cap E|$.
(a) $f_G=0$ on $E$, and $(T\setminus G)\cup\{|y\rangle:y\in\Lambda_3,f_G(y)\ne0\}$, with coefficients $f_G(y)$ on the new terms and $c_s$ on $T\setminus G$, again sums to $\delta_{n,3}$ on $M$.
(b) If a nonempty finite set $R$ of stabilizer states with scalars is such that $\sum_{s\in T\setminus G}c_ss+\sum_{r\in R}c_rr=\delta_{n,3}$ on $M$, then $6N_G\le|R|\,(\log_2(1+B(R)/|R|)+6)^3$. If $R=\emptyset$ is such a set, then $N_G=0$.
(c) If $s\in T$ and a finite set $R$ with scalars satisfies $\sum_{t\in T\setminus\{s\}}c_tt+\sum_{r\in R}c_rr=\delta_{n,3}$ on $M$, then $B(R)\ge|\operatorname{supp}s\cap E|$. This is at least $2^{d-5}-1$ when $\operatorname{supp}s\cap\{|x|\text{ odd}\}$ has dimension $d$ and $\operatorname{supp}s$ contains a weight-3 point.
(d) $\sum_CN_C\ge\binom n3$ over the $E$-components $C$ of $T$. For every $\lambda>0$, the components with $N_C>\lambda|C|$ satisfy $\sum_{N_C>\lambda|C|}N_C\ge\binom n3-\lambda|T|$, and their union $G'$ satisfies $N_{G'}\ge\binom n3-\lambda|T|$.

## Description

This is S35311 with its one defect removed. In S35311 the coefficients may vanish, and then (c) fails: if $c_s=0$ and $s$ meets $E$, the empty set $R$ replaces $s$ with $B(R)=0$. Nonzero coefficients make $f_R=c_ss\ne0$ on $\operatorname{supp}s\cap M$, so every point of $\operatorname{supp}s\cap E$ lies in a support of $R$. Part (b) now states the case $R=\emptyset$ separately. Part (d) adds the bound for the union $G'$. This bound is what the cost estimate "replacing all components of efficiency $>\lambda$ at average junk $\le n^a$ costs $\ge6(\binom n3-\lambda|T|)/(a\log_2n+7)^3$ terms" needs, because components can cancel each other on $\Lambda_3$.

Proofs.
- (a) For $x\in E$ the terms through $x$ lie in one component, so $f_G(x)$ is $0$ or $\delta_{n,3}(x)=0$.
- (b) $f_R=f_G$ on $M$; apply [[S35304]].
- (c) The point argument above, with [[S34131]] in the sharp form of [[S34733]](a).
- (d) $\sum_Cf_C(y)=1$ at each triple. For the union, $f_{G'}=1-f_{G_{\rm low}}$ on $\Lambda_3$, and $\operatorname{supp}f_{G_{\rm low}}\cap\Lambda_3$ has at most $\sum_{\rm low}N_C\le\lambda|T|$ points.

Meaning, as in S35311: up to a polylog, the local cost of a low-junk normal form is the triple count of the cancelling groups. The quantity governing it is $N(K)/K$ (PG, [[S34739]], [[S35211]]).

## Evidence

`attacks/round53-pg/03-low-dimension-normal-form.md`, Section 1.4, Theorem E; `attacks/round53-pg/07-referee-03.md`, Section 2.5 (the counterexample to S35311(c) and the union bound).

## History

- 2026-11-22 created in round 53 by referee 07 (review of line 03) as the corrected form of S35311. If S35311 is adopted, it should be deprecated with `superseded_by: S35440`. Since S35311 has not been built, the coordinator may instead put these hypotheses into S35311 before its first build and drop this card.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); cites cards not adopted: S35311; proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
