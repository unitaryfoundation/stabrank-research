---
id: S38250
aliases: [S38250]
kind: lemma
title: two-point twisted contraction count - for x of weight at least 2 and any Pauli Q the map <e_i| + alpha <x| (x) Q sends W_m (x) Psi to Psi and stabilizer states to stabilizer states or 0, so it kills at most |T| - chi(Psi) terms
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38016]
assumes: []
concludes: []
related: [S38017, S37700, S38251, S38252]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [W-state, slice, contraction, twist, tower, dimension-free]
lean:
statement_sha: d857ad1d258c0430
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $C$ a disjoint block of $m\ge3$ qubits, $W_m=\sum_{i\in C}|e_i\rangle$, and $T$ a finite set of stabilizer states on $C\cup R$ with $W_m\otimes\Psi=\sum_{t\in T}c_tt$; put $\Delta=|T|-\chi(\Psi)$, $t_x=\langle x|_Ct$, $P_t=\pi_C(\mathrm{supp}\,t)$. (i) If $F$ is a linear map that sends every stabilizer state to a stabilizer state or $0$ and $F(W_m\otimes\Psi)=\lambda\Psi$ with $\lambda\ne0$, then $|\{t\in T:Ft=0\}|\le\Delta$. (ii) For $i\in C$, $x\in\mathbb F_2^C$ with $|x|\ge2$, $\alpha\in\{\pm1,\pm i\}$ and any Pauli $Q$ on $R$, the map $F_{i,x,Q,\alpha}=\langle e_i|_C\otimes I+\alpha\langle x|_C\otimes Q$ satisfies the hypotheses of (i) with $\lambda=1$. (iii) Consequently
$$\big|\{t\in T:\ e_i,x\in P_t,\ Q\,t_x\parallel t_{e_i}\}\big|\ \le\ 4\Delta .$$

## Description

The slice count ($F=\langle e_i|$) extended to all two-point stabilizer functionals $|e_i\rangle+\bar\alpha|x\rangle$ and to their Pauli-twisted versions; the twist is legal only because $W_m\otimes\Psi$ vanishes where $|x_C|\ge2$. Proof: (i) the nonzero images span $\lambda\Psi$. (ii) $F(W\otimes\Psi)=\Psi$ since $\langle x|W=0$. If both $e_i,x\in P_t$, the slices $t_{e_i}$ and $Qt_x$ are stabilizer states of one frame (S38016(a)) with entries in $\kappa_t\{0,\pm1,\pm i\}$, so $Qt_x=\mu Pt_{e_i}$, $P$ a Hermitian Pauli, $\mu\in\{\pm1,\pm i\}$, and $(I+\alpha\mu P)t_{e_i}$ is $2\times$ a Pauli projection (stabilizer or $0$) when $\alpha\mu=\pm1$ and $\sqrt2\times$ a Clifford image when $\alpha\mu=\pm i$. (iii) For each such $t$ with $Qt_x\parallel t_{e_i}$ exactly one $\alpha$ kills it; sum (i) over the four $\alpha$.

Dimension-free: no dependence on $m$ or on the size of $\chi(\Psi)$, unlike every uncertainty-principle input (S2303 is vacuous for more than about $n^2/(288\log_2n)$ phases on $n$ variables). Multi-point version: $\langle\phi|_C\circ U$ with $\phi$ a stabilizer state meeting $E$ in one point and $U=\sum_x|x\rangle\langle x|\otimes\mathcal Q(x)$ a controlled-Pauli Clifford. Consequences: S38251 (forced structure, twist incoherence), S38252 (gain law in the Schmidt rank). Novelty checked only against the round-57 cards S38016-S38019, S37700.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §1.0 (facts F1, F2) and §1.1 (Lemma C).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
