---
id: S38130
aliases: [S38130]
kind: proposition
title: kill form of ESM equals a Z-antisymmetric optimal summand up to a factor 3 - the most terms of an optimal decomposition of W_m (x) W_m (x) W_c killed by <00|_ij lies between max(s(Z_i), s(Z_iZ_j)) and 2 s(Z_i) + s(Z_iZ_j), s(P) the largest rank of a P-antisymmetric optimal summand
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S4223, S37970]
assumes: []
concludes: []
related: [S37971, S37942, S37941, S0401, S37974, S38131]
proofs: [attacks/round57-layer-three/14-referee-10.md]
referees: []
superseded_by:
tags: [third-layer, W-state, exchange, move, optimal-decomposition, existence-form, reformulation]
lean:
statement_sha: ded2f699365c3146
---

## Statement

Let $m\ge1$, $c\ge2$, $\phi_c=W_m\otimes W_m\otimes W_c$ on blocks $A,B,C$ with $|C|=c$, $\mathcal O(\phi_c)$ the set of optimal summands of [[S37970]], and $\{i,j\}\subseteq C$. For a Hermitian Pauli operator $P\ne\pm I$ put $s(P)=\max\{\chi(u):u\in\mathcal O(\phi_c),\ Pu=-u\}$, and let $k_{ij}$ be the largest number of terms $t$ with $\langle00|_{ij}t=0$ in an optimal decomposition of $\phi_c$. Then $s(Z_i)=s(Z_j)$,
$$\max\big(s(Z_i),\,s(Z_iZ_j)\big)\ \le\ k_{ij}\ \le\ 2\,s(Z_i)+s(Z_iZ_j),$$
some optimal decomposition of $\phi_c$ has at least $s(Z_i)$ terms killed by $\langle0|_i$, and $s(Z_i)\le\chi(\phi_c)-\chi(\phi_{c-1})$, $s(Z_iZ_j)\le\chi(\phi_c)-\chi(\phi_{c-2})$. In particular, if $k_{ij}\ge3g$ then some optimal decomposition of $\phi_c$ has an admissible move ([[S37941]]) of length $1$ ($\langle0|_i$) or $2$ ($\langle00|_{ij}$) with drop at least $g$.

## Description

Proof. Lower bound: if $u\ne0$ is in $\mathcal O(\phi_c)$ with $Z_iu=-u$, every piece of every optimal decomposition of $u$ satisfies $Z_is=-s$ ([[S4223]]), so it is supported in $\{x_i=1\}$ and killed by $\langle0|_i$ and by $\langle00|_{ij}$; complete it to an optimal decomposition of $\phi_c$ ([[S37970]](c)). The same with $Z_iZ_j$ and the flat $\{x_i+x_j=1\}$. Upper bound: a term $t$ with $\langle00|_{ij}t=0$ has support an affine flat missing $\{x_i=x_j=0\}$; its image under $x\mapsto(x_i,x_j)$ is an affine flat of $\mathbb F_2^2$ missing $00$, one of $\{01\},\{10\},\{11\},\{01,10\},\{01,11\},\{10,11\}$, so the support lies in $\{x_i=1\}$, $\{x_j=1\}$ or $\{x_i+x_j=1\}$. Assign each killed term to the first of these that contains its support. Each class is a sub-web of an optimal decomposition, so its sum is an optimal summand of rank equal to its size ([[S37970]](c)), antisymmetric under $Z_i$, $Z_j$, $Z_iZ_j$ respectively. The transposition of the qubits $i,j$ fixes $\phi_c$, permutes optimal decompositions and conjugates $Z_i$ to $Z_j$. The increment bounds are [[S37970]](d) for $\langle0|_i\phi_c=\phi_{c-1}$ and $\langle00|_{ij}\phi_c=\phi_{c-2}$ (after relabelling), since a summand of rank $s$ in a killed flat gives drop $\ge s$ ([[S37970]](f)). Last clause: one of $s(Z_i)$, $s(Z_iZ_j)$ is at least $g$.

Meaning. [[S37971]](b) gives only the lower bound ("a $Z_iZ_j$-antisymmetric optimal summand of rank $g$ gives $g$ kills") and line 10 called the summand form "stronger than ESM". With the upper bound the two are the same statement up to the factor $3$: the kill form of ESM ([[S37942]] with the contraction $\langle00|_{ij}$ and drop counted by kills) holds at scale $g$ iff, up to the factor $3$, $\phi_c$ has an optimal summand of rank $\ge g$ antisymmetric under $Z_i$ (a one-step split summand, giving a length-$1$ move) or under $Z_iZ_j$ (a two-step split summand). Restatement check: an existence statement about optimal summands; implies no lower bound by itself (both sides vanish when the increments vanish); holds with $s(Z_iZ_j)=\gamma(m,m)$ wherever the split decomposition is optimal. It does not cover kills by Pauli-projected pair moves, which are counted by Pauli-symmetric summands instead ([[S38131]], [[S37971]](a)).

## Evidence

`attacks/round57-layer-three/14-referee-10.md`, Section 1.2 (referee of line 10).

## History

- 2026-11-23 created in round 57 by the referee of line 10 (file 14), as the converse missing from S37971(b).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
