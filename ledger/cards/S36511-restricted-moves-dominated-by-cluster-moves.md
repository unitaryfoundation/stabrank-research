---
id: S36511
aliases: [S36511]
kind: proposition
title: restrict then move - a restriction to zero followed by a group move is an extended group move, and its cluster certificate is at most the direct cluster certificate of radius r + 2|R|
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36240, S36330, S36510]
assumes: []
concludes: []
related: [S36173, S36331, S35821]
proofs: [attacks/round55-beyond-linear/02-random-restrictions.md]
referees: [attacks/round55-beyond-linear/08-referee-02.md]
superseded_by:
tags: [restriction, group-move, rate, barrier, second-layer, W-state]
lean:
statement_sha: 8d0d101a08025ebb
---

## Statement

Let $T$ be a decomposition of $W_a\otimes W_b$ (blocks $B_1,B_2$), $R\subseteq B_1\cup B_2$, $T^\rho$ the merged restriction of $T$ to $x_R=0$ (a decomposition of $W_{a'}\otimes W_{b'}$, $a'=a-|R\cap B_1|$, $b'=b-|R\cap B_2|$), $\mathrm{dead}=\#\{t\in T:\langle0_R|t=0\}$ and $\mathrm{merge}=|T|-|T^\rho|-\mathrm{dead}$. (a) For $P\subseteq B_1\setminus R$ nonempty and $(H,\varepsilon)$ on the qubits outside $R$ as in [[S36240]], $|T|\ge\mathrm{dead}+\mathrm{merge}+|T^\rho_{H,\varepsilon}|+\gamma(a'-|P|,b')$, and $u\in T$ contributes to $T^\rho_{H,\varepsilon}$ iff $\langle0_R|u\ne0$ and $(Q\otimes Z^w)u=-\varepsilon(Q)u$ for some $Q\in H$, $w\subseteq R$. (b) With $\kappa_r$ as in [[S36330]] and $\Delta_u=\dim\pi_R(V_u)$: $\kappa_r(t^\rho;T^\rho)\le\sum_{u\in T,\,u^\rho\ne0}\big(1-2^{-\max(0,r+\Delta_t+\Delta_u-\delta(t,u))}\big)\le\kappa_{r+2|R|}(t;T)$.

## Description

As a certificate, a random restriction adds to the Lagrangian cluster lever only a factor 2 in rate (the direct cluster move of radius $r'=r+2|R|$ uses $r'+1\le2(|R|+r+1)$ coordinates) and the substitution gain $\mathrm{dead}+\mathrm{merge}$; merging terms are within Lagrangian distance $2|R|$ of each other ([[S36510]](c)), so merges are near clusters. The undominated lever is the erased Pauli of (a): one $Q'$ kills all terms fixed by $Q'\otimes Z^{w_u}$ with $w_u$ depending on $u$; pigeonhole over $2^{|R|}$ tails dominates it up to a factor $2^{|R|}$. Proof: (a) [[S36240]] on $T^\rho$ plus [[S36510]](f); (b) [[S36510]](b) termwise, one $u$ per class. A restriction spends $(1-q)n$ coordinates once, so it can yield $\omega(n)$ only through superlinear substitution gains or through structure that is hereditary under the moves that follow (route file 1.6(c)).

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 1.2 (Proposition B) and 1.6(c).

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
