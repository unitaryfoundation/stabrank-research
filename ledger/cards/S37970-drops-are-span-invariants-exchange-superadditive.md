---
id: S37970
aliases: [S37970]
kind: theorem
title: drops are span invariants and exchange is superadditive - for an optimal decomposition the drop of a move is dim(span T cap ker M); D_M(psi) >= D_M(u) + D_M(psi - u) over optimal summands u; local exchanges move a drop by at most the exchanged size
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0141, S0401, S37941]
assumes: []
concludes: []
related: [S0142, S4221, S0101, S0122, S37942, S37881, S0337]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [exchange, move, drop, optimal-decomposition, structure]
lean:
statement_sha: 0506079daaea4556
---

## Statement

Let $\psi\ne0$ and let $M$ be a linear map sending stabilizer states to multiples of stabilizer states or $0$. For a finite set $T$ of stabilizer states put $\operatorname{dr}_M(T)=|T|-\dim\operatorname{span}\{Mt:t\in T\}$. Let $\mathcal O(\psi)=\{u:\chi(u)+\chi(\psi-u)=\chi(\psi)\}$ (with $\chi(0)=0$) and $D_M(v)=\max\operatorname{dr}_M(T)$ over optimal decompositions $T$ of $v$ ($D_M(0)=0$). Let $T$ be an optimal decomposition of $\psi$ and $\psi=\sum_{t\in T}\alpha_tt$.
(a) $T$ is linearly independent, all $\alpha_t\ne0$, and $\operatorname{dr}_M(T)=\dim(\operatorname{span}T\cap\ker M)$; it depends only on $\operatorname{span}T$.
(b) For every partition $T=U_1\sqcup\dots\sqcup U_k$: $\sum_l\operatorname{dr}_M(U_l)\le\operatorname{dr}_M(T)\le\operatorname{dr}_M(U_1)+|T\setminus U_1|$.
(c) $\mathcal O(\psi)$ is the set of sub-sums $\sum_{t\in U}\alpha_tt$, $U\subseteq T$, over all optimal $T$; for $u\in\mathcal O(\psi)$ the union of optimal decompositions of $u$ and of $\psi-u$ is an optimal decomposition of $\psi$.
(d) $D_M(\psi)\ge D_M(u)+D_M(\psi-u)$ for every $u\in\mathcal O(\psi)$, and $D_M(v)\le\chi(v)-\chi(Mv)$.
(e) If $U\subseteq T$ and $U'$ is an optimal decomposition of the sub-sum over $U$, then $T'=(T\setminus U)\cup U'$ is optimal and $|\operatorname{dr}_M(T')-\operatorname{dr}_M(T)|\le|U|$.
(f) If $u\in\mathcal O(\psi)$ is supported in an affine flat $F$ and $Ms=0$ for every stabilizer state supported in $F$, then $D_M(\psi)\ge\chi(u)$.

## Description

Proof in `10-exchange-sharing.md` Section 1.1: (a) a dependent or zero-coefficient $T$ could be shortened; rank-nullity. (b) $\operatorname{span}T$ is the direct sum of the $\operatorname{span}U_l$. (c) sub-web minimality [[S0141]]; a repeated ray would shorten the union. (d) from (b), (c) and the move lemma of [[S37941]]. (e) both drops lie in $[\operatorname{dr}(T\setminus U),\operatorname{dr}(T\setminus U)+|U|]$. (f) every piece lies in $F$ ([[S0401]]).

Consequences for the round-57 targets ESM ([[S37942]]) and SH$_\exists$ ([[S37881]]): re-basing inside a fixed span (lattice re-basing [[S0101]], exchanges among the rays of a 2-dimensional span [[S0122]]) never changes a drop; exchange only transports drops from optimal summands to the whole, it never creates one; since $D_M(\phi_c)\le\chi(\phi_c)-\chi(M\phi_c)$, every exchange proof of ESM proves the increment law at that stage. Raising a drop by $g$ through exchanges of sub-webs of size $\le s$ takes $\ge g/s$ steps.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 1.1 and 2.1.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
