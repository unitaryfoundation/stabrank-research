---
id: S37784
aliases: [S37784]
kind: theorem
title: the c-separability route contradicts the product conjecture - S0336 and S0339 cannot both hold; universal drop laws with drop above m/2 at layer 3 force Gamma(2^r) < 8^(r-1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S37940]
assumes: []
concludes: []
related: [S0336, S0339, S0338, S0355, S37785, S37782]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: [attacks/round57-layer-three/09-referee-04.md]
superseded_by:
tags: [W-state, barrier, route-kill, product, separability, second-layer, third-layer]
lean:
statement_sha: d9c878a2b3104c38
---

## Statement

(a) Let $c>0$, $a_0\ge1$, and suppose every optimal decomposition of $W_a\otimes W_b$ with $a,b\ge a_0$ is $c$-separable in the sense of [[S0337]]. Then $\chi(W_{2^r}\otimes W_{2^r})<4^{r-1}$ for every $r\ge3$ with $2^r\ge a_0$ and $c\,2^r>1$. In particular the question [[S0336]] (answered yes) and the conjecture [[S0339]] are incompatible.
(b) Let $f(m)>m/2$. If for infinitely many $r\ge3$ every optimal decomposition of $W_{2^r}^{\otimes3}$ has, for some block, a Pauli projector $\frac12(I+\epsilon Q)$ ($Q$ with at least two $X$-ones in that block) of drop at least $f(2^r)$, then $\chi(W_{2^r}^{\otimes3})<8^{r-1}$ for those $r$.

## Description

Proof: if $\chi(W_{2^r}\otimes W_{2^r})=4^{r-1}$ (the value [[S0339]] forces, the product decomposition giving $\le$), the spread decomposition of [[S37783]](a) has $4^{r-1}$ terms, hence is optimal, and every block projector has drop $\le1<c\,2^r$: it is not $c$-separable. (b) is the same with [[S37783]](b), (c).

So [[S0336]], the route to [[S0338]] through [[S0337]] and [[S0355]] ("every optimal decomposition loses $cb$ terms two rows at a time"), can only be true if the product decomposition is not optimal at every large power-of-two shape, i.e. if [[S0339]] fails there. The S0336 data ($c=\frac12$ at $(4,4)$) stop at $r=2$, where $\mathbb F_2^2$ has no rainbow perfect matching; at $(8,8)$ either $\gamma(8,8)<16$ or $c\le\frac18$. The same applies to every universal "one move per two coordinates" law asking for $\omega(1)$ terms at layer 2 or $\omega(m)$ at layer 3, including laws on fixed terms only (fixed counts are at most the drop). Sharing must be obtained in existence form ([[S37785]]).

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.4 (Corollary E).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/09-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
