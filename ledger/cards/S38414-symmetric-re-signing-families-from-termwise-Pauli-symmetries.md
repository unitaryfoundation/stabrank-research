---
id: S38414
aliases: [S38414]
kind: lemma
title: symmetric re-signing - symmetries of Psi that act on every term of a decomposition as a Pauli give a re-signing family of width m of the same size, with term-dependent twists; G-reduced if the symmetries commute with G_Psi
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S38255]
assumes: []
concludes: []
related: [S38256, S38411, S38254, S38251, S38016]
proofs: [attacks/round58-tower-growth/05-referee-01.md]
referees: []
superseded_by:
tags: [re-signing, incoherence, symmetry, risk, W-state, tower]
lean:
statement_sha: d08648a1d8505e58
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $\Psi=\sum_{s\in S}d_ss$ with $S$ a finite set of stabilizer states, $C$ a disjoint block of $m$ qubits, and $\sigma_1,\dots,\sigma_m$ linear maps on vectors over $R$ with $\sigma_i\Psi=\Psi$ such that for every $s\in S$ and $i\le m$ there are a Pauli $P_{s,i}$ on $R$ and $\mu_{s,i}\in\{\pm1,\pm i\}$ with $\sigma_is=\mu_{s,i}P_{s,i}s$. Then there are stabilizer states $t_s$ on $C\cup R$ with $\langle e_i|_Ct_s=\sigma_is$ for all $s,i$; hence $\{t_s\}_{s\in S}$ with coefficients $d_s$ is a re-signing family of width $m$ for $\Psi$ (S38255) with $|S|$ members, and for $j\ne k$ a Pauli $Q$ is coherent on $t_s$ at $(j,k)$ iff $\sigma_ks\parallel Q\,\sigma_js$. If moreover every $s\in S$ is an eigenvector of every $Q\in\mathcal G_\Psi$ and every $\sigma_i$ commutes with every $Q\in\mathcal G_\Psi$, the family is $\mathcal G$-reduced.

## Description

Proof. Take a Clifford $V$ with $Vs\propto|0\rangle$; modulo the stabilizer group of $s$ (and phases) each class has a unique $X$-type representative after conjugation by $V$; pulling back gives pairwise commuting Hermitian Paulis $P'_{s,i}$ in the classes of $P_{s,i}$, so $\sigma_is=\mu'_{s,i}P'_{s,i}s$ with $\mu'^4_{s,i}=1$. Put $t_s=U_s(|{+}\rangle^{\otimes m}_C\otimes s)$, $U_s=\prod_i\Lambda_i(\mu'_{s,i}P'_{s,i})$, where $\Lambda_i(\mu P)=\mathrm{diag}(1,\mu)_i\cdot\Lambda_i(P)$ is Clifford; then $\langle e_i|t_s=\sigma_is$ and $\sum_sd_s\langle e_i|t_s=\sigma_i\Psi=\Psi$. For $Q\in\mathcal G_\Psi$, $Qs=\lambda s$: $QP'_{s,i}s\propto Q\sigma_is=\lambda\sigma_is$, and $QP'=\pm P'Q$ forces $+$; so $I\otimes Q$ commutes with $U_s$ and $t_s$ is a $\lambda$-eigenvector.

Meaning: a second free re-signing mechanism for Conj S38256 / S38411, besides Pauli symmetries of sub-sums (S38256 (4)), and one that $\mathcal G$-reduction does not remove. If $\Psi=W_m^{\otimes j}$ had a $\mathcal G$-reduced decomposition with fewer than $(1+\delta)\chi(\Psi)$ terms and $m$ such symmetries whose twists $\sigma_ks$ vs $\sigma_js$ spread over many Pauli classes (at most $5\delta\chi(\Psi)$ terms per class, for every pair), S38256 would fail at that $(m,j)$. Example of the action: permutations $\sigma$ of the qubits of one block $A$ fix the tower and commute with the block parities; a term supported, on $A$, on an $S_m$-invariant flat with real phase $(-1)^{q_0(x_A)+\ell\cdot x_A}$, $q_0$ symmetric and no cross terms, satisfies $\sigma s=Z_A^{\ell+\sigma\ell}s$ (term-dependent through $\ell$). Terms of full support on a block are allowed by S2303 only above about $m^2/(288\log_2m)$ terms: the top of the window. Not a counterexample: nothing is known about near-optimal decompositions of the tower there. The families produced are junk-relaxed, so they do not contradict S38251(d).

## Evidence

`attacks/round58-tower-growth/05-referee-01.md`, §1.5.

## History

- 2026-11-23 created in round 58 by the referee of line 01 (file 05).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
