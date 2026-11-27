---
id: S34072
aliases: [S34072]
kind: theorem
title: NC3 holds, in a stronger form - no three two-qubit Cliffords M_j and nonzero a_j have a_1 M_1 + a_2 M_2 + a_3 M_3 = h f^T for any f != 0 (h the indicator of the nonzero vectors of F_2^2)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34074]
related: [S33926, S33928, S33929, S34071, S34073, S33923]
proofs: [attacks/round52-first-rungs/48-referee-43.md]
referees: [attacks/round52-first-rungs/54-referee-S34072.md]
superseded_by:
tags: [W-state, pencil, structure, exact-values]
lean:
statement_sha: 5500ae58b4c88a0a
---

## Statement

Let $h=\mathbf 1_{\mathbb F_2^2\setminus\{0\}}\in\mathbb C^4$. There are no two-qubit Clifford unitaries $M_1,M_2,M_3$, no scalars $a_1,a_2,a_3$ all nonzero, and no nonzero $f\in\mathbb C^4$ with $a_1M_1+a_2M_2+a_3M_3=hf^T$. In particular the answer to [[S33926]] (NC3) is yes.

## Description

Equivalently: for no $f\ne0$ does the four-qubit vector $h\otimes f$ lie in the span of three maximally entangled stabilizer states across $L|P'$ with all coefficients nonzero. Two terms are excluded by [[S34074]]: a rank-one combination of two Cliffords has stabilizer column and row. Proof outline (referee line 48, Theorem 48.1).
1. On $K=\ker f^T$, $M_1^{-1}M_3=\alpha+\beta M_1^{-1}M_2$ is an isometry, so $|\alpha+\beta D_2|^2-1$ has zero compression to a hyperplane. That leaves three spectral cases.
2. The case where $K$ is invariant forces $h$ to be a common eigenvector of $M_2M_1^{-1}$ and $M_3M_1^{-1}$. The Clifford stabilizer of the ray $h$ is $\{\mathrm{diag}(\pm1,1,1,1)\Pi_A\}$, and a parity count on $\delta_{00}$ against the standard representation of $S_3$ kills it.
3. Otherwise there are two common eigenvectors, hence an invariant 2-plane $Y\ni h$. If the two Cliffords commute we are back in step 2. If not, their commutator group acts on $Y$ as a nontrivial finite subgroup of $SU(2)$ and trivially on $Y^\perp$.
4. Even order gives a trace-zero Hermitian Clifford with $h$ as a $(-1)$-eigenvector. That fixes $Y^\perp=\mathrm{span}(|00\rangle,|x\rangle-|x'\rangle)$, which contains only two stabilizer rays, and forces commuting.
5. Odd order gives an order-3 Clifford conjugate to the cyclic CNOT circuit (trace lemma $|\mathrm{tr}U|^2\in\{0,|\mathrm{Fix}\,m_U|\}$), which forces $Y=\mathrm{span}(|00\rangle,h)$. The Cliffords preserving this $Y$ are $U(1)\times$ a real group with quotient $S_3\times S_3$ and sign rule $s_Ys_V=\mathrm{sgn}(\pi_Y)$. A finite check of $2\times2$ real reflections and rotations shows that no rank-one image is $h$.
No numerics, no 2-adic arguments. Consequence: [[S34073]] ($\tau_3(3)=6$). The proof is new and unrefereed.

## Evidence

`attacks/round52-first-rungs/48-referee-43.md`, Section 1.6 (Lemmas A–D, Steps 1–8).

## History

- 2026-11-22 created by referee line 48 of round 52 (check of line 43); answers S33926 (status there should become answered by this card once refereed).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/54-referee-S34072.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
