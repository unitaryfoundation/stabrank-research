---
id: S35269
aliases: [S35269]
kind: theorem
title: reduction - PG_2 (S_2(K) <= C K^b, b < 2) is equivalent to its dense form and implies PG(1+b) for N(K), answering S34739, and the superlinear second layer S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35470, S35261]
assumes: [S35268]
concludes: [S34739, S1125]
related: [S35211, S34740, S0338]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [support-rank, second-layer, third-layer, reduction, polynomial-group-lemma]
lean:
statement_sha: ed3bea0200eba5bc
---

## Statement

With $S_k(K)$ and $N(K)$ as in [[S35260]]: (a) if $S_2(K)\le CK^b$ for all $K$, then $S_3(K)\le6CK^{1+b}$, $N(K)\le6C\,2^{1+b}K^{1+b}$ and $\chi(D^n_2)\ge(\binom n2/C)^{1/b}$. (b) There are $b<2$, $C$ with $S_2(K)\le CK^b$ for all $K$ iff there are $\delta>0$ and $n_0$ such that every nonzero $g$ supported on $\{|x|=2\}$ with $n_{\rm act}\ge n_0$ active coordinates and $|\operatorname{supp}g|\ge n_{\rm act}^{2-\delta}$ has $\chi(g)\ge n_{\rm act}^{1+\delta}$.

## Description

(a) The step $S_3(K)\le6K\,S_2(K)$ of [[S35260]] (maximum matching of $\le6K$ vertices, each link a weight-2 vector of rank $\le K$), then $N(K)\le S_3(2K)$; and $D^n_2$ has support $\binom n2$. So a yes to [[S35268]] answers [[S34739]] with $\beta=1+b<3$ and gives [[S1125]]; with $\sigma_2<\infty$ ($b=1$) it is $N(K)\le24\sigma_2K^2$. The transfer loses a full factor $K$ and can never reach [[S35211]] ($\beta<\frac32$ would need $b<\frac12$).

(b) ($\Leftarrow$) $n_{\rm act}\le6\chi(g)$ by [[S35261]]; a dense $g$ has $|\operatorname{supp}g|\le n_{\rm act}^2\le\chi^{2/(1+\delta)}$, a sparse one $|\operatorname{supp}g|<(6\chi)^{2-\delta}$. ($\Rightarrow$) choose $\delta>0$ with $(2-\delta)/b>1+2\delta$; a dense $g$ has $n_{\rm act}^{2-\delta}\le|\operatorname{supp}g|\le C\chi(g)^b$, so $\chi(g)\ge(n_{\rm act}^{2-\delta}/C)^{1/b}\ge n_{\rm act}^{1+\delta}$ for large $n_{\rm act}$.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Theorem 1.8 and Corollary 1.12.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): [[S35268]] is deprecated, so this reduction no longer bears on an open card.
