---
id: S35342
aliases: [S35342]
kind: theorem
title: projection-separation rung - a vector supported on weights <= k with chi <= K has at most (k+1)K(K+1)...(K+k-1) points of weight k
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0031, S35340]
assumes: []
concludes: []
related: [S0030, S33280, S0311, S35346]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, support-rank, projection-separation, ladder, lower-bound]
lean:
statement_sha: 3b6b218c87c7630f
---

## Statement

For all $k\ge1$ and $K\ge0$, every $h\in\mathbb C^{2^n}$ (any $n$) supported in $\{x:|x|\le k\}$ with $\chi(h)\le K$ has
$$|\{x\in\mathrm{supp}\,h:|x|=k\}|\ \le\ (k+1)!\binom{K+k-1}{k}=(k+1)\,K(K+1)\cdots(K+k-1).$$
Hence $S_k(K)\le T_k(K)\le(k+1)K(K+1)\cdots(K+k-1)$ and $\beta_k\le k$ ([[S35340]]).

## Description

Proof by the projection-separation dichotomy of [[S0031]] with the top-layer support $\mu$ as potential. Either every term of an optimal decomposition is a basis point ($\mu\le K$), or a term is killed by $\frac12(1-P)$ for some Pauli $P=\omega X^uZ^v$, $u\ne0$. Fix to $0$ the coordinates $J'$ of $u$ (all of them if $|u|\le k$, any $k+1$ of them otherwise): the shifted part $h(y\oplus u)$ then lives below weight $k$ (or vanishes), so the new vector is again supported in weights $\le k$, has rank $\le K-1$, and keeps every top point avoiding $J'$ (with a factor $\frac12$). A coordinate lies in at most $T_{k-1}(K)$ top points (the slice $\langle1|_j$). So $T_k(K)\le\max(K,T_k(K-1)+(k+1)T_{k-1}(K))$, $T_0\equiv1$, solved by Pascal. At $k=1$ it is the weighted W bound $\lceil m/2\rceil$, sharp ([[S35346]]). For Dicke states it gives only linear bounds ($\binom n2\le3K(K+1)$, $\binom n3\le4K(K+1)(K+2)$), weaker than [[S33280]], and the method is capped there ([[S35358]]). Its use is the polynomial group lemma $N(K)\le96K^3$ ([[S35343]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.3 (Theorem 1.3).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
