---
id: S37853
aliases: [S37853]
kind: proposition
title: certificate ceiling - an R5 descent in a W block of size c whose Paulis come from Lemma P certifies at most c^2/4 terms, and from Theorem CC (or any threshold F(N) >= a N^lambda) at most max(3c/2, c^(4/3)/16), resp. O(c^(2/(1+lambda)))
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S35821, S37381, S37384, S36820]
assumes: []
concludes: []
related: [S37700, S37701, S37385, S37850, S37852, S36660, S0622]
proofs: [attacks/round57-layer-three/06-referee-02b.md]
referees: []
superseded_by:
tags: [W-state, product, cluster, Pauli-projection, barrier, ceiling, descent, third-layer]
lean:
statement_sha: 8eddc0b8b3e4c0fd
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $C$ a disjoint block, $\phi_c=\Psi\otimes W_c$ and $K_c=\chi(\phi_c)$. Let $c_0>c_1>\dots>c_s\ge0$ with $c_{i+1}=c_i-2$, and for each $i<s$ let $T_i$ be a set of $K_{c_i}$ stabilizer states with $\phi_{c_i}\in\operatorname{span}T_i$, $u_i\in T_i$, $N_i\subseteq T_i\setminus\{u_i\}$, and $Q_i$ a Hermitian Pauli operator with at least two $X$-ones in $C$ that fixes $u_i$ and every element of $N_i$. Put $G_i=|N_i|+1$ and $\pi_i=\dim\pi_C(V_{u_i})$.
(a) If $G_i\le\pi_i-1$ for every $i$ (as when $Q_i$ is obtained from S37381), then $\sum_iG_i\le\frac{c_0^2}4$.
(b) If $G_i<\frac{c_i}{4F(K_{c_i})}+1$ for every $i$, where $F(N)\ge aN^\lambda$ for all $N\ge1$ with $a>0$ and $0\le\lambda\le1$, then $\sum_iG_i\le\max\big((1+\lambda)c_0,\ (\tfrac{(1+\lambda)c_0^2}{4a})^{1/(1+\lambda)}\big)$.
(c) If each $Q_i$ is obtained from S37384 with $k=|N_i|\ge1$ at a threshold computed from some $K'_i\ge K_{c_i}$, or $N_i=\emptyset$, then the hypothesis of (b) holds with $F=\Lambda$ of S36820, $a=24$, $\lambda=\frac12$, so $\sum_iG_i\le\max(\frac32c_0,\frac1{16}c_0^{4/3})$.

## Description

Makes the ceiling of S37700/S37701 a theorem on a class of arguments. The class: descents by single-Pauli R5 moves (S35821; proof verbatim for $\Psi\otimes W_c$) whose number of fixed terms is certified by Lemma P (S37381) or by Theorem CC (S37384). Proofs. (a) $\pi_i\le c_i$ and $\sum_{i<s}(c_i-1)\le\frac{c_0^2}4$. (b) The R5 inequalities $K_{c_i}\ge G_i+K_{c_{i+1}}$ are true, so $K_{c_i}\ge S_i:=\sum_{j\ge i}G_j$, and $G_i<\frac{c_0}{4aS_i^\lambda}+1$. By the mean value theorem $S_i^{1+\lambda}-S_{i+1}^{1+\lambda}\le(1+\lambda)S_i^\lambda G_i<\frac{(1+\lambda)c_0}{4a}+(1+\lambda)S_0^\lambda$; summing over $s\le\frac{c_0}2$ stages, $S_0^{1+\lambda}<\frac{(1+\lambda)c_0^2}{8a}+\frac{(1+\lambda)c_0}2S_0^\lambda$, and if $S_0\ge(1+\lambda)c_0$ the last term is at most $\frac12S_0^{1+\lambda}$. (c) S37384 needs $\pi_i\ge kH_k(2+2h_k)+k+1>4k\Lambda(K'_i)$, as $h_k\ge1$ and $H_k>\Lambda(K'_i)\ge\Lambda(K_{c_i})$; the explicit $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$ with $s_N\ge2N$ gives $\Lambda(N)\ge24\sqrt N$.

Why the cumulative form is needed: the line's bookkeeping charges every stage with $\Lambda$ of the top value $K_{c_0}$, but a stage at $c_i$ may use the smaller $\Lambda(K_{c_i})$; the bound $K_{c_i}\ge S_i$ closes this.

Reading. A certified argument proves at most its bottom input plus the certified gain. From the method's own inputs (layer 1 exact, then slices), every layer stays at $O(k^2m^{4/3})$, i.e. below $n^{4/3+o(1)}$; Theorem D (S37700) reaches $e_k\uparrow\frac43$. With a hypothetical polylogarithmic threshold ($\lambda=0$) the gain is $O(c^2)$; Theorem D's own chain would give $\frac74$ at layer 3. At layer 3, R5 stages in all three blocks ($\le\frac{3m}2$ stages, $\le m-1$ terms each by (a), any threshold) on top of a layer-2 slice bound ($\le\gamma(m,m)\le\lceil m/2\rceil^2$) prove at most $\lceil m/2\rceil^2+\frac32m^2$: no certified R5 argument gives S0622 at $k=3$. The cap is on certificates, not on moves: in a product decomposition one R5 move kills $\gamma(m,m)\gg c$ terms. Escapes need shared Paulis (S37850) or certificates not charging one codimension per term.

## Evidence

`attacks/round57-layer-three/06-referee-02b.md`, Section 1.1; the bookkeeping it replaces is in `attacks/round57-layer-three/02-increment-law.md`, Section 1.2 (Ceiling).

## History

- 2026-11-23 created in round 57 by referee 06 (referee B of line 02).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
