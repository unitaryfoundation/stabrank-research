---
id: S38254
aliases: [S38254]
kind: lemma
title: two slices = one spectator |+> qubit - decompositions of |+>_a (x) Psi are frame-matched pairs of decompositions of Psi, and M_jk = |0><e_j| + |1><e_k| maps any decomposition of W_m (x) Psi to one of |+> (x) Psi in which every Pauli is coherent on at most 5 Delta terms
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38016, S38251]
assumes: []
concludes: []
related: [S38250, S38255, S38256]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [W-state, slice, twist, re-signing, incoherence]
lean:
statement_sha: cf84faae7f82364d
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $a$ a qubit outside $R$, and $|{+}\rangle_a=|0\rangle+|1\rangle$. (i) A finite family $U$ of stabilizer states on $\{a\}\cup R$ with $|{+}\rangle_a\otimes\Psi=\sum_{u\in U}c_uu$ is the same as two decompositions $\Psi=\sum_uc_uu_0=\sum_uc_uu_1$, $u_b=\langle b|_au$, such that whenever $u_0,u_1\ne0$ one has $u_1=\mu Pu_0$ for a Hermitian Pauli $P$ on $R$ and $\mu\in\{\pm1,\pm i\}$; every such $u$ is a stabilizer state. Say a Pauli $Q$ is coherent on $u$ if $u_0,u_1\ne0$ and $u_1\parallel Qu_0$. (ii) Let $C$ be a block of $m\ge3$ qubits, $W_m\otimes\Psi=\sum_{t\in T}c_tt$ a decomposition into stabilizer states, $\Delta=|T|-\chi(\Psi)$, and $j\ne k\in C$. Then $M_{jk}=|0\rangle_a\langle e_j|_C+|1\rangle_a\langle e_k|_C$ maps each $t$ to a stabilizer state or $0$, $\sum_tc_tM_{jk}t=|{+}\rangle_a\otimes\Psi$, and every Pauli $Q$ on $R$ is coherent on at most $5\Delta$ of the states $M_{jk}t$.

## Description

(i) S38016(a) with outer block $\{a\}$: both slices of a stabilizer state share a frame and differ by a Pauli; entries lie in $\kappa\{0,\pm1,\pm i\}$, so $\mu$ is a fourth root of unity. Conversely $|0\rangle s+\mu|1\rangle Ps$ is the controlled-$P$ image of the stabilizer state $(|0\rangle+\mu|1\rangle)\otimes s$. (ii) $M_{jk}t=|0\rangle t_{e_j}+|1\rangle t_{e_k}$, a stabilizer state by (i) (or a single slice, or $0$); coherence of $Q$ on $M_{jk}t$ is exactly $t_{e_k}\parallel Qt_{e_j}$, bounded by S38251(d).

Meaning: $\chi(|{+}\rangle\otimes\Psi)=\chi(\Psi)$, so the block size $m$ disappears; what a small gain $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$ forces is a near-optimal decomposition of $\Psi$ with one spectator qubit in which no Pauli is coherent on more than $5\delta\chi(\Psi)$ terms, an incoherent re-signing of a near-optimal decomposition of $\Psi$. This is the two-slice form IR of the open statement S38256.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §1.5 (Lemma P) and §2.1 (two-slice form).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
