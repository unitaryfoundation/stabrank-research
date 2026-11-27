---
id: S40490
aliases: [S40490]
kind: proposition
title: vertex-switching reduction ZS(k) <= 1 + ZS_{K_4}(k), monochromatic K_{s,t} disjoint-palette lemma, and sharpened bound ZS(k) <= 2^(k(2^k-1)+2)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S38944]
assumes: []
concludes: []
related: [S38945, S38946, S38947, S38948]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [Ramsey, zero-sum, combinatorics, imitation-rank, round62]
lean:
statement_sha: fd7a1cfba954fafd
---

## Statement

With $\mathrm{ZS}(k)$ as in [[S38944]] (the largest $N$ admitting $\chi:E(K_N)\to\mathbb F_2^k$ with no $5$-clique of colour sum $0$), let $\mathrm{ZS}_{K_4}(k)$ be the largest $M$ admitting $\chi:E(K_M)\to\mathbb F_2^k$ with no $4$-clique of colour sum $0$. Then:
- (a) $\mathrm{ZS}(k)\le1+\mathrm{ZS}_{K_4}(k)$ for every $k\ge1$, with equality at $k=1$ ($\mathrm{ZS}_{K_4}(1)=5$, $\mathrm{ZS}(1)=6$);
- (b) if $\chi:E(K_M)\to\mathbb F_2^k$ has no zero-sum $K_4$ and $A,B\subseteq[M]$ are disjoint sets such that every cross-edge in $A\times B$ has the same colour $\gamma$, then $\chi(E(A))\cap\chi(E(B))=\emptyset$;
- (c) $\mathrm{ZS}_{K_4}(k)\le\big(3+\frac{2}{2^k-1}\big)2^{k(2^k-1)}-\frac{2}{2^k-1}$ and hence $\mathrm{ZS}(k)\le2^{k(2^k-1)+2}$ for every $k\ge1$.

## Description

Elementary structural sharpening of [[S38944]] toward Question ZS ([[S38948]]). Because every vertex in $K_5$ has even degree $4$, the $5$-clique sum is invariant under vertex switching $\chi(u,v)\mapsto\chi(u,v)+f(u)+f(v)$; switching to zero all edges incident to vertex $N$ reduces zero-sum-$K_5$-free colourings on $K_N$ to zero-sum-$K_4$-free colourings on $K_{N-1}$ (clause (a)). Clause (b) observes that the four cross-edges of any $2+2$ subset across a monochromatic $K_{s,t}$ cancel mod $2$, forcing the two sides to have disjoint internal colour palettes. Clause (c) eliminates one colour at each step via the largest fibre of $w\mapsto\chi(a,w)+\chi(b,w)$ for an edge $e=\{a,b\}$, giving $f(c)\le2+2^k f(c-1)$ with $f(1)=3$, which roughly takes the square root of [[S38944]]'s upper bound $2^{(k+1)(2^{k+1}+3)}$ (at $k=1$, $8$ vs $16384$). Whether $\mathrm{ZS}(k)\le2^{Ck}$ remains open ([[S38948]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.6 (Proposition 11).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
