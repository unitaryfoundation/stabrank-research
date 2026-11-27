---
id: S35305
aliases: [S35305]
kind: theorem
title: layer-2 junk budget - a covering term with J points of weight 6, 10, ... has even part of dimension <= log2(1+J) + 4; so binom(n,2) <= (|T|/2)(log2(1 + B/|T|) + 6)^2, and E-free terms hold at most 11 pairs
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34131]
assumes: []
concludes: []
related: [S34733, S35304, S35310, S0338, S1125]
proofs: [attacks/round53-pg/03-low-dimension-normal-form.md]
referees: [attacks/round53-pg/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, junk, counting, restricted-class]
lean:
statement_sha: d7b402598ccea37c
---

## Statement

Let $E^{(2)}_n=\{x\in\mathbb F_2^n:|x|\equiv2\ (\mathrm{mod}\ 4),\ |x|\ge6\}$. (a) If $s$ is a stabilizer state whose support $A$ contains a weight-2 point, $J=|A\cap E^{(2)}_n|$ and $A''=A\cap\{x:|x|\text{ even}\}$, then $\dim A''\le\log_2(1+J)+4$ and $|A\cap\{|x|=2\}|\le\frac12(\log_2(1+J)+6)^2$; if $J=0$ then $\dim A''\le4$ and $|A\cap\{|x|=2\}|\le11$. (b) For every finite set $T$ of stabilizer states with scalars $c_s$, $f=\sum_sc_ss$, $Y=\{y:|y|=2,\ f(y)\ne0\}$ and $B=\sum_{s\in T}|\operatorname{supp}s\cap E^{(2)}_n|$:
$$|Y|\le\frac{|T|}2\Big(\log_2\big(1+\tfrac B{|T|}\big)+6\Big)^2 ;$$
in particular $\binom n2\le\frac{|T|}2(\log_2(1+B/|T|)+6)^2$ whenever $\delta_{n,2}=\sum_{|x|=2}|x\rangle\in\operatorname{span}T$.

## Description

The second-layer twin of [[S34733]]. Proof of (a): $A''=y+V$ with $y$ a weight-2 point $\mathbf 1_\tau$ and $V$ an even code; on $V_\tau=\{v\in V:v_\tau=0\}$ (dimension $\ge\dim V-2$) the points $y+v$ of $E^{(2)}$ are the nonzero zeros of the quadratic form $|v|/2\bmod2$, at least $2^{\dim V_\tau-2}-1$ of them (as in [[S34131]]); a $3$-dimensional even code always has a nonzero doubly-even word, so $J=0$ forces $\dim V_\tau\le2$; a $D$-flat has at most $1+D+\binom D2$ points of weight $\le2$. (b): sum (a) and apply Jensen to the concave $(\log_2(1+J)+6)^2$. Example: the even vectors on a 5-set (4-flat, 10 pairs, no weight 6). Consequences: E$^{(2)}$-free decompositions of $\delta_{n,2}$ have $\ge\binom n2/11$ terms; bounded average junk gives $\Omega(n^2)$ ([[S35309]]); average junk $\le n^a$ gives $|T|\ge n^2/(2(a\log_2n+7)^2)$ ($n\ge2$).

## Evidence

`attacks/round53-pg/03-low-dimension-normal-form.md`, Section 1.1, Lemma B.

## History

- 2026-11-22 created in round 53 by line 03.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); cites cards not adopted: S35306, S35308; refereed by attacks/round53-pg/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
