---
id: S37971
aliases: [S37971]
kind: theorem
title: optimal-summand forms - the most terms fixed by +-Q over optimal decompositions equals the largest chi of a Q-symmetric optimal summand; so SH-exists is exactly a large X-symmetric optimal summand, a Z_iZ_j-antisymmetric optimal summand of rank g gives a pair move killing g terms, and a product optimal summand v (x) tau gives drop d chi(v)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S4223, S0401, S37970]
assumes: []
concludes: []
related: [S37881, S37942, S37941, S4221, S0141]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [exchange, sharing, Pauli-projection, optimal-decomposition, third-layer, reformulation]
lean:
statement_sha: 3b2780aa60316398
---

## Statement

Let $\psi\ne0$, $Q\ne\pm I$ a Hermitian Pauli operator, and $\mathcal O(\psi)$ as in [[S37970]].
(a) The maximum over optimal decompositions $T$ of $\psi$ and $\epsilon=\pm1$ of $|\{t\in T:\epsilon Qt=t\}|$ equals $\max\{\chi(u):u\in\mathcal O(\psi),\,Qu=\pm u\}$.
(b) Let $\phi_c=W_m\otimes W_m\otimes W_c$ with third block $C$ and $\{i,j\}\subseteq C$. If $u\in\mathcal O(\phi_c)$ and $Z_iZ_ju=-u$, some optimal decomposition of $\phi_c$ has at least $\chi(u)$ terms $t$ with $\langle00|_{ij}t=0$, so the length-2 move $\langle00|_{ij}$ (which maps $\phi_c$ to $\phi_{c-2}$) has drop $\ge\chi(u)$ on it. Conversely the terms of an optimal decomposition supported in $\{x_i\ne x_j\}$ sum to such a $u$. The same holds with $Z_iu=-u$ and the length-1 move $\langle0|_i$.
(c) If $u=v\otimes\tau\in\mathcal O(\phi_c)$, $v$ on the first two blocks, $\tau$ on $C$, $\chi(u)=\chi(v)\chi(\tau)$, and some optimal decomposition of $\tau$ has drop $d$ under a map $N$ acting on $C$, then some optimal decomposition of $\phi_c$ has drop $\ge d\,\chi(v)$ under $I\otimes N$.

## Description

Proof (`10-exchange-sharing.md` Section 1.2). (a) The fixed set of $\epsilon Q$ in $T$ sums to an $\epsilon Q$-fixed optimal summand of rank equal to its size ([[S37970]](c)); conversely every piece of every optimal decomposition of a $Q$-eigenvector $u$ is a $Q$-eigenvector with the same sign ([[S4223]]), and it extends to an optimal decomposition of $\psi$ ([[S37970]](c)). (b) $u$ lies in the flat $\{x_i+x_j=1\}$, killed by $\langle00|_{ij}$; [[S0401]] via [[S37970]](f). (c) Take a tensor product of optimal decompositions; the kernel of $I\otimes N$ on $V_P\otimes V_R$ is $V_P\otimes(V_R\cap\ker N)$.

So SH$_\exists(\theta)$ ([[S37881]]) holds with constant $c_0$ iff every shape has an $X$-type single-block-symmetric optimal summand of rank $\ge c_0m^\theta$, and the kill form of ESM ([[S37942]]) follows from a $Z_iZ_j$-antisymmetric optimal summand of rank $\ge 2c_0m^{1+\epsilon}$. Chain: product summand $\Rightarrow$ $Z$-antisymmetric summand $\Rightarrow$ kill-ESM $\Rightarrow$ ESM $\Rightarrow$ increment law along a walk. All hold, with rank $\gamma(m,m)$, wherever the split or the product decomposition is optimal (the summand $\Phi\otimes\psi_{ij}\otimes|0^{c-2}\rangle$, symmetric under both $X_iX_j$ and $-Z_iZ_j$). The target $\phi_c$ itself has no single-block symmetry with an $X$-part, so (a) never applies with $u=\phi_c$.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 1.2.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
