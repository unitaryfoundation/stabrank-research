---
id: S35310
aliases: [S35310]
kind: theorem
title: normal-form collapse - the junk-L rank of a weight-3-supported vector is its support size up to (log2(1+L)+6)^3/6, so a low-junk normal form for D^n_3 or D^n_2 is equivalent to the lower bound it yields
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34554, S35304, S35305]
assumes: []
concludes: []
related: [S0622, S33281, S0351, S1125, S0338, S34739, S35211, S34731, S34733, S33280, S32860]
proofs: [attacks/round53-pg/03-low-dimension-normal-form.md]
referees: [attacks/round53-pg/07-referee-03.md]
superseded_by:
tags: [Dicke, third-layer, second-layer, junk, normal-form, barrier, equivalence]
lean:
statement_sha: 9f66587e962645f0
---

## Statement

For $k\in\{2,3\}$ let $E^{(k)}_n=\{x\in\mathbb F_2^n:|x|\equiv k\ (\mathrm{mod}\ 4),\ |x|\ge k+4\}$, $B_k(T)=\sum_{s\in T}|\operatorname{supp}s\cap E^{(k)}_n|$, and for a vector $\psi$ and $L\ge0$ let $\chi_k^{[L]}(\psi)=\min\{|T|:\psi\in\operatorname{span}T,\ B_k(T)\le L|T|\}$ over finite sets $T$ of stabilizer states. Put $e_3=3$, $e_2=2$, $c_3=6$, $c_2=2$.
(a) For every $n$, $L\ge0$ and every nonzero $\psi$ supported on $\{|x|=k\}$:
$$\frac{c_k\,|\operatorname{supp}\psi|}{(\log_2(1+L)+6)^{e_k}}\ \le\ \chi_k^{[L]}(\psi)\ \le\ |\operatorname{supp}\psi|,$$
and the upper bound is attained by a set $T$ with $B_k(T)=0$.
(b) For every $n$, $\delta\ge0$, $a\ge0$: if $\chi(D^n_k)\ge n^{-\delta}\binom nk$, then some $T$ spanning $\delta_{n,k}$ has $|T|\le n^\delta\chi(D^n_k)$ and $B_k(T)=0$; and if some $T$ spanning $\delta_{n,k}$ has $|T|\le n^\delta\chi(D^n_k)$ and $B_k(T)\le n^a|T|$, then $\chi(D^n_k)\ge c_k\binom nk/(n^\delta(a\log_2n+7)^{e_k})$. Both statements also hold for $k=3$ with $\chi_M(n)$ and $M$-decompositions in place of $\chi(D^n_3)$ and spanning sets.

## Description

The low-dimension normal form of round 53 collapses. The basis decomposition $\{|x\rangle:|x|=k\}$ has no junk, so every low-junk class contains a decomposition with $\binom nk$ terms, and the junk budget ([[S35304]], [[S35305]]) says no low-junk decomposition does better than that by more than a polylog. Consequences, with the conjectures as carded:
- [[S35300]] (or [[S35302]]) $\iff$ $\chi(D^n_3)\ge n^{2+\epsilon}$ for some $\epsilon>0$ ([[S0622]] at $k=3$); the same with $\delta<2$ $\iff$ [[S33281]]; bounded junk with $|T|\le C\chi$ $\iff$ [[S0351]].
- [[S35306]] $\iff$ [[S1125]]; [[S35308]] $\iff$ [[S0338]].
- LD with $\delta=2$ at layer 3 and $\delta=1$ at layer 2 hold unconditionally ([[S33280]], [[S32860]]).
- Support form: "every $\Lambda_3$-supported $g$ with $\chi(g)\le K$ has a decomposition with $K^{1+\delta}$ terms of junk $\le K^a$" is equivalent up to $K^{o(1)}$ to PG$(1+\delta)$ ([[S34739]], [[S35211]]).
- Meta-principle: any normal form into a class that contains the basis decomposition and has a near-cubic class bound (E-free, polynomial budget, covering terms of dimension $O(\log n)$, the classes of [[S34731]]) is equivalent, up to $n^{o(1)}$, to the bound it would give.
So a proof of a low-junk normal form must contain a proof of the bound; the local question that remains is the replacement cost of [[S35311]].

## Evidence

`attacks/round53-pg/03-low-dimension-normal-form.md`, Section 1.3, Theorem D and Corollary D'.

## History

- 2026-11-22 created in round 53 by line 03.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); cites cards not adopted: S35300, S35302, S35306, S35308, S35311; refereed by attacks/round53-pg/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
