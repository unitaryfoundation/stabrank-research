---
id: S36510
aliases: [S36510]
kind: lemma
title: restriction calculus - computational restrictions contract the Lagrangian distance by at most the dimension lost, never raise co-invariance, and create common Paulis only by erasing Z-tails
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S34250, S35820]
assumes: []
concludes: []
related: [S36330, S36091, S36093, S35821]
proofs: [attacks/round55-beyond-linear/02-random-restrictions.md]
referees: [attacks/round55-beyond-linear/08-referee-02.md]
superseded_by:
tags: [restriction, Lagrangian, alignment, second-layer, structure]
lean:
statement_sha: 57e3ca46d0db2957
---

## Statement

For stabilizer states $t,u$ on $n$ qubits let $L_t\subseteq\mathbb F_2^{2n}$ be the stabilizer group modulo phases, $\delta(t,u)=n-\dim(L_t\cap L_u)$, $V_t$ the direction space of the support $A_t$, $d_t=\dim V_t$, and $I_{tu}\subseteq V_t$ the space of $X$-parts of Hermitian Paulis fixing both. For $R\subseteq[n]$, $\beta\in\mathbb F_2^R$ put $t^\rho=\langle\beta_R|t$ and $\Delta_t=d_t-d_{t^\rho}=\dim\pi_R(V_t)$, and assume $t^\rho,u^\rho\ne0$. Then: (a) $L_{t^\rho}$ is the image of $L_t\cap\{(v,w):v_R=0\}$ under deletion of the $R$-coordinates; (b) $\delta(t,u)-\Delta_t-\Delta_u\le\delta(t^\rho,u^\rho)\le\delta(t,u)$, both bounds attained; (c) $t^\rho\propto u^\rho$ implies $\delta(t,u)\le\Delta_t+\Delta_u$; (d) $I_{t^\rho u^\rho}\supseteq\{v_{\bar R}:v\in I_{tu},v_R=0\}$, hence $d_{t^\rho}-\dim I_{t^\rho u^\rho}\le d_t-\dim I_{tu}$; (e) if $A_t\cap A_u\cap\{x_R=\beta\}\ne\emptyset$ then $\dim I_{t^\rho u^\rho}\le\dim I_{tu}+\Delta_t$; (f) for $\beta=0$, a Hermitian Pauli $Q'$ on $\bar R$ has $Q'u^\rho=\lambda u^\rho$ iff $(Q'\otimes Z^w)u=\lambda u$ for some $w\subseteq R$.

## Description

Basic calculus for random-restriction arguments on stabilizer decompositions. Proof of (b) by the symplectic duality $\dim(M\cap Z^\perp)=\dim M-\dim Z+\dim(M^\perp\cap Z)$ with $Z=\{(0,w):w\subseteq R\}$ and $\dim(L_t\cap Z)=|R|-\Delta_t$; the lower bound via $L_{t^\rho}\cap L_{u^\rho}=\pi\big(L_t\cap Z^\perp\cap(L_u\cap Z^\perp+Z)\big)$. Sharp example: $|{+}{+}\rangle$ and $CZ|{+}{+}\rangle$ restricted on one qubit ($\delta$ drops from 2 to 0). (e) is the restriction step of [[S35820]](a) with the kernel placed in $\mathrm{Inv}\cap V_W$. Reading: restrictions bring terms closer and never loosen alignment; to remove the invariance of a partner with $\dim I_{tu}=\iota$ costs $t$ at least $\iota-2$ dimensions; (f) is the only way a restriction creates common Paulis. Consequences in the route file: restrictions add at most a factor 2 to cluster-move rates (S36511) and push super-aligned pieces of [[S36093]] into the middle class.

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 1.1 (Lemma A) and 1.3.

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
