---
id: S38946
aliases: [S38946]
kind: proposition
title: an F_2^q edge colouring of K_m with no zero-sum 5-clique gives a 5-imitator of W_m of stabilizer rank at most 2^(q+1); Cayley colourings of F_2^n need n <= 2q+2, so this family built from them has rank at least sqrt(m)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38940, S38944]
assumes: []
concludes: []
related: [S38645, S38945, S38947, S38948]
proofs: [attacks/round59-bk-star/09-imitation-rank.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [W-state, imitation-rank, upper-bound, zero-sum, construction]
lean:
statement_sha: 6898908bb61043da
---

## Statement

(a) If $\chi:E(K_m)\to\mathbb F_2^q$ has $\sigma_\chi(S)=\sum_{e\subseteq S}\chi(e)\ne0$ for every 5-set $S$, then $\varphi_\chi(x)=[|x|\equiv1\ (\mathrm{mod}\ 4)]\cdot[\sum_{\{a,b\}\subseteq\mathrm{supp}\,x}\chi(ab)=0]$ agrees with $W_m$ at every $x$ with $|x|\le5$ and $\chi(\varphi_\chi)\le2^{q+1}$. Hence $\iota_5(m)\le2^{q+1}$ whenever $\mathrm{ZS}(q)\ge m$.
(b) If $\chi(ab)=g(a+b)$ on the vertex set $\mathbb F_2^n$ ($g:\mathbb F_2^n\setminus0\to\mathbb F_2^q$) has no zero-sum 5-clique, then $n\le2q+2$.

## Description

Proof. (a) $[\sigma=0]=2^{-q}\sum_w(-1)^{e(G_w[x])}$ is a sum of $2^q$ graph-state phases; $f_4=[|x|\equiv1\ (4)]$ has rank 2 (referee 08 R2, round 59); pointwise products of stabilizer functions are stabilizer functions. Values: units $1$, weights $0,2,3,4$ zero by $f_4$, 5-sets zero by zero-sum-freeness. (b) $\{0,u,v,w,u+v+w\}$ has colour sum $g(u)+g(v)+g(w)+g(u+v+w)$. A colour class of size $\ge(2^n-1)2^{-q}$ has $\ge|X|^4/2^n$ solutions of $x_1+x_2+x_3+x_4=0$, at most $3|X|^2$ of them degenerate, so for $n\ge2q+3$ there is a zero-sum 5-clique.

Reading. The end-homogeneous colourings (S38944) give rank $\approx m$, random ones $\approx m^5$, Cayley ones $\ge\sqrt m$. So (a) beats $\lceil m/2\rceil$ only if $\mathrm{ZS}(q)>2^{q+2}$ for some $q$, and gives polylogarithmic imitators iff $\mathrm{ZS}(q)\ge2^{2^{cq}}$ (Question S38948). SKETCH in the route file: hash products and block-measure families do not beat $\lceil m/2\rceil$ either. No imitator of rank $o(m)$ is known.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.5 Proposition 6 and the capped families.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
