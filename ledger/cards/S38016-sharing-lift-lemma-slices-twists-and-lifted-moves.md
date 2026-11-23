---
id: S38016
aliases: [S38016]
kind: theorem
title: sharing lift lemma - the slices of a stabilizer state over an outer block share one stabilizer group up to signs; an inner Pauli Q lifts to Z^w_A (x) Q, and a random lift kills each Q-compatible term with probability 2^(-pi_t - 1), untwisted terms all at once
status: refereed
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37661, S35821]
assumes: []
concludes: []
related: [S37941, S37942, S38011, S38012, S38015, S37664, S37743, S33306]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [stabilizer-state, Pauli-projection, slice, sharing, layer-induction, move]
lean:
statement_sha: 83e7486a86dd94a8
---

## Statement

Let $A$, $R$ be disjoint qubit sets, $|A|=a$, $\Psi\ne0$ a vector on $R$, $C\subseteq R$ with $\Psi(x)=0$ whenever $|x_C|\ge2$, and $i\ne j\in C$. For a stabilizer state $t$ on $A\cup R$ let $F_t$ be its support (an affine flat), $P_t=\pi_A(F_t)$, $D_t$ the direction space of $P_t$, $\pi_t=\dim D_t$, and $G_t$ its stabilizer group.
(a) For $x\in P_t$ the slices $\langle x|_At$ are nonzero stabilizer states on $R$, all stabilized up to sign by $\mathcal S_t=\{g:\sigma Z^w_A\otimes g\in G_t$ for some $\sigma=\pm1$, $w\in\mathbb F_2^A\}$, which up to signs is the full stabilizer group of each of them. If $Q$ is a Hermitian Pauli operator on $R$ with $\pm Q\in\mathcal S_t$, there are $\sigma_t=\pm1$ and $w_t\in\mathbb F_2^A$, $w_t$ unique modulo $D_t^\perp$, with $\sigma_tZ^{w_t}_A\otimes Q\in G_t$; then $Q\langle x|_At=\sigma_t(-1)^{w_t\cdot x}\langle x|_At$ for every $x\in P_t$.
(b) If the $X$-part of $Q$ contains $i$ and $j$, then for every $w\in\mathbb F_2^A$ and $\lambda=\pm1$ the map $M_{w,\lambda}=\langle00|_{ij}\frac12(I-\lambda Z^w_A\otimes Q)$ satisfies $M_{w,\lambda}(W_a\otimes\Psi)=\frac12W_a\otimes\langle00|_{ij}\Psi$, and $M_{w,\lambda}t=0$ whenever $\lambda Z^w_A\otimes Q\in G_t$.
(c) For a finite set $T$ of stabilizer states on $A\cup R$ and $Q$ as in (b), let $U_Q=\{t\in T:\pm Q\in\mathcal S_t\}$ and $U^0_Q=\{t\in U_Q:w_t\in D_t^\perp\}$. Some $(w,\lambda)$ has $|\{t\in T:M_{w,\lambda}t=0\}|\ge\sum_{t\in U_Q}2^{-\pi_t-1}$, and some $\lambda$ has $|\{t\in T:M_{0,\lambda}t=0\}|\ge\frac12|U^0_Q|$.

## Description

Proof. (a) The $X$-parts of $G_t$ form the direction space of $F_t$, whose $A$-projection is $D_t$; so the subgroup with trivial $X$-part on $A$ has $2^{a+|R|-\pi_t}$ elements up to sign, of which exactly $2^{a-\pi_t}$ are $\pm Z^w_A\otimes I$ ($w\perp D_t$); its $R$-parts form a commuting set of $2^{|R|}$ Paulis up to sign, and $\langle x|_A(\sigma Z^w\otimes g)t=\sigma(-1)^{w\cdot x}g\langle x|_At$ equals $\langle x|_At$. Two lifts of $Q$ differ by $\pm Z^v_A\in G_t$, i.e. $v\perp D_t$. (b) $Z^w\otimes Q$ flips $i,j$; at $x_i=x_j=0$ the image needs a point with $|x_C|\ge2$, where $W_a\otimes\Psi$ vanishes ([[S37661]](a)). (c) $\lambda Z^w\otimes Q\in G_t$ iff $\lambda\sigma_tZ^{w+w_t}\in G_t$ iff $w+w_t\perp D_t$ and the constant $(-1)^{(w+w_t)\cdot x}$ on $P_t$ equals $\lambda\sigma_t$: probability $2^{-\pi_t}\cdot\frac12$ under uniform $(w,\lambda)$; average.

Use for layer induction (with $\Psi=W_m^{\otimes(k-2)}\otimes W_c$, outer block $A$ a new $W_m$ factor): the slice sets $T^{(l)}=\{\langle e_l|_At\ne0\}$ of a decomposition of $W_a\otimes\Psi$ span $\Psi$, and $t\in U_Q$ iff its slices are fixed by $\pm Q$. If one $Q$ fixes $\ge d$ elements of every $T^{(l)}$ and $\pi_t\le\pi$ on $U_Q$, a lifted move kills $\ge ad/((\pi+1)2^{\pi+1})$ ($P_t$ contains at most $\pi_t+1$ unit vectors): sharing at layer $k-1$ becomes sharing at layer $k$ multiplied by $a$; in product decompositions with $w=0$, exactly the product law. Obstructions: the $T^{(l)}$ are not optimal (existence-form hypotheses do not reach them; universal ones fail at layer $\le3$ if products are optimal, [[S38015]]); one $Q$ must serve all slices; and the loss $2^{-\pi_t-1}$ bites exactly for terms of large outer projection, the regime the adversary needs against the slice count ($\chi(W_a\otimes\Psi)\ge a\chi(\Psi)/(\pi+1)$ already holds when all $\pi_t\le\pi$). The missing structure is twist coherence: $\gg m$ terms of large outer projection whose labels $w_t$ mod $D_t^\perp$ admit a common $w$.

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.5 (Theorem L, corollary, B1-B3).

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
