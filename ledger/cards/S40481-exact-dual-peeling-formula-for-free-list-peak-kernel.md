---
id: S40481
aliases: [S40481]
kind: proposition
title: exact dual peeling formula for the peak kernel of a free list on independent phase blocks
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S4460]
assumes: []
concludes: []
related: [S4582, S4464, S4564, S40480]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [free-lists, peak-kernel, duality, quadratic-phases, round62]
lean:
statement_sha: 978a2651e4fcf264
---

## Statement

Let $p_1,\dots,p_m$ be nonconstant $\mathbb Z_4$-quadratic phases on independent finite blocks $Y_1,\dots,Y_m$, normalised at $x_0$, $S\subseteq\{0,1\}^m$, $\phi_t=\prod_{i=1}^m p_i^{t_i}$, $S_b=\{t'\in\{0,1\}^{m-1}:(t',b)\in S\}$ ($b\in\{0,1\}$), $\mu=\mathbb E_{Y_m}p_m$ ($|\mu|<1$), $\kappa(p_m)=|1-\mu|^2/(1-|\mu|^2)$, and $Y'=Y_1\times\dots\times Y_{m-1}$. With $K_S=K_{\mathrm{span}(\phi_t:t\in S)}(x_0)$ ([[S4460]]) and $K_\emptyset=0$,
$$K_S=\min\left\{\frac{\|a\|_2^2+\|c\|_2^2-2\mathrm{Re}(\bar\mu\langle c,a\rangle)}{1-|\mu|^2}:\ a,c\in L^2(Y'),\ \langle a,\phi_{t'}\rangle=1\ \forall t'\in S_0,\ \langle c,\phi_{t'}\rangle=1\ \forall t'\in S_1\right\},$$
where an empty $S_b$ leaves the corresponding variable unconstrained. Consequently:
1. if $\mu=0$, then $K_S=K_{S_0}+K_{S_1}$;
2. if $S_1\subseteq S_0$, then $K_S=K_{S_0}+\kappa(p_m)K_{S_1}$;
3. for every $S\subseteq\{0,1\}^m$, $K_S\le\frac{1}{1-|\mu|}(K_{S_0}+K_{S_1})$.

## Description

Exact variational formula for peeling one independent phase block from a free list, proved via the dual characterization of the reproducing kernel [[S4460]](d) and Gram-Schmidt $(1, (p_m-\mu)/\sqrt{1-|\mu|^2})$ on $Y_m$. Clause (1) immediately yields counterexamples to [[S4582]] whenever $S_0\cap S_1=\emptyset$ and $K_{S_0}+K_{S_1}>K_{S_0\cup S_1}$ (see [[S40480]](c)); clause (2) recovers the exact down-set step of [[S4464]](2); clause (3) follows by Cauchy–Schwarz on optimal dual witnesses for $S_0$ and $S_1$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.1 (Proposition 2).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
