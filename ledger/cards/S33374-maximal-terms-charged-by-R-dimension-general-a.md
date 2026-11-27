---
id: S33374
aliases: [S33374]
kind: theorem
title: Proposition B at general a - sum over maximally entangled terms of 2^(-dim R-support) <= (10 - 2^(4-a)) (|T| - chi(phi)); constant 8 at a = 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S32801, S33372]
related: [S32802, S32830, S32831, S32940]
proofs: [attacks/round52-first-rungs/18-theorem-A-general-a.md]
referees: [attacks/round52-first-rungs/26-referee-18.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: ce4232dcf8d3c84d
---

## Statement

In the setting of [[S33372]] ($a\ge3$), let $T_{\max}$ be the set of $s\in T$ whose reduced state on $L$ has rank $2^{a-1}$, and for $s\in T_{\max}$ let $\tilde d_s$ be the dimension of its $R$-support (the affine flat of $y$ with $(\mathbb 1\otimes\langle y|)s\ne0$). Then $\sum_{s\in T_{\max}}2^{-\tilde d_s}\le(10-2^{4-a})(|T|-\chi(\phi))$. If moreover $a\ge4$ and $\tilde d_s\le d$ for all $s\in T_{\max}$, then $|T|\ge\frac K{K-1}\chi(\phi)$ with $K=a(2^{a-1}+1)+(10-2^{4-a})2^d$.

## Description

Route file Section 1.6. Functionals: for each nonzero even $h\in\mathbb F_2^a$, $s\mapsto s_{e_k}+\omega Z^cs_{e_k+h}$ with $e_k+h$ a junk point (weight $\ge3$), and $s\mapsto(\langle e_i|+\langle e_l|)(\mathbb 1+\epsilon Z_l\otimes Z^\alpha)s$, as in line 01's [[S32802]]. The anatomy of [[S32801]] holds at every $a$: a maximal term is aligned along every $h$ in the kernel of its translation map $\bar a_s$ (kill probability $2^{-d_s-2}$) or $L$-classical (probability $\ge2^{-\tilde d_s-1}$). The gain over [[S32802]] ($8$ instead of $14$ at $a=3$) comes from summing over all $h\in\ker\bar a_s$ and using $\tilde d_s=d_s+\operatorname{rank}\bar a_s$. Since $\tilde d_s\ge a-1$, the class bound weakens with $a$: bounded $R$-dimension does not give a growing gain. With [[S33372]]: if $\lambda(a)=\frac12$ then every optimal decomposition of $\psi_{a,b}$ has $|T\setminus T_{\max}|+\sum_{T_{\max}}2^{-\tilde d_s}=o(b)$ ($a\ge4$), the general-$a$ form of the obstruction [[S32831]].

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Section 1.6 and Section 2 (last paragraph).

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/26-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
