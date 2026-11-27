---
id: S38290
aliases: [S38290]
kind: lemma
title: basis maps are rank-non-increasing - chi(Psi tensor 1_V) <= chi(Psi tensor W_m) for every m-point set V (W-universality), merging chi(Psi tensor W_a tensor W_b) <= chi(Psi tensor W_ab), support obstruction
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0373]
assumes: []
concludes: []
related: [S38291, S38190, S0350, S0301, S0302]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, linear-map, merging, transfer, cross-height]
lean:
statement_sha: ebd4064db7fec468
---

## Statement

Let $L:\mathbb F_2^N\to\mathbb F_2^M$ be affine, $A\subseteq\mathbb F_2^N$ an affine subspace, $\omega=i^{\ell}(-1)^{q}$ with $\ell$ affine and $q$ quadratic on $\mathbb F_2^M$, and $\mathcal L|x\rangle=\mathbf 1_A(x)\,\omega(L(x))\,|L(x)\rangle$. For $V\subseteq\mathbb F_2^M$ write $\mathbf 1_V=\sum_{v\in V}|v\rangle$.
(a) $\mathcal L$ maps every stabilizer state to a scalar multiple of a stabilizer state or to $0$; hence $\chi((I_R\otimes\mathcal L)X)\le\chi(X)$ for every vector $X$ on $R\sqcup[N]$.
(b) For every vector $\Psi$, every $m\ge1$ and every $V$ with $|V|\le m$: $\chi(\Psi\otimes\mathbf 1_V)\le\chi(\Psi\otimes W_m)$.
(c) If $a_1\cdots a_k\le m$ then $\chi(\Psi\otimes W_{a_1}\otimes\cdots\otimes W_{a_k})\le\chi(\Psi\otimes W_m)$; if $\binom Mk\le m$ then $\chi(\Psi\otimes D^M_k)\le\chi(\Psi\otimes W_m)$.
(d) If $\mathcal L$ (with $N=jm$) maps $W_m^{\otimes j}$ to a nonzero multiple of $W_b$ then $b\le jm+1$; if $\mathcal L$ maps $W_b$ to a nonzero multiple of $W_m^{\otimes j}$ then $b\ge m^j$.

## Description

(a) $\mathbf 1_A$ is a product of Pauli-$Z$ projectors, $\omega$ a diagonal Clifford, and $|x\rangle\mapsto|Bx+u\rangle$ factors as a CNOT circuit, a contraction of $N-\operatorname{rank}B$ qubits with $\langle0|+\langle1|$ ($=\sqrt2\langle0|H$), ancillas $|0\rangle$ with a CNOT circuit, and $X^u$; contraction with $\langle0|$ is [[S0373]]. (b) Restrict $m-|V|$ qubits of the $W$ block with $\langle0|$, then use the linear map $e_i\mapsto v_i$. So $W_m$ is the hardest $m$-point uniform state relative to any base. (c) $W_{a_1}\otimes\cdots\otimes W_{a_k}=\mathbf 1_V$ for $V=\{(e_{i_1},\dots,e_{i_k})\}$; for $W_{ab}$ on qubits $(i,i')$ the map outputs the $a$ row parities and $b$ column parities. (d) The support of $\mathcal L(W_m^{\otimes j})$ lies in an affine space of dimension $\le jm$, which holds at most $jm+1$ unit vectors; $\mathcal L$ never enlarges supports. Consequences for the tower and for [[S0350]]: [[S38291]]. Novelty against the ledger not checked (no Grep); (a) is standard.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.1 (Lemma 1.1, Corollaries 1.1a-c).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
