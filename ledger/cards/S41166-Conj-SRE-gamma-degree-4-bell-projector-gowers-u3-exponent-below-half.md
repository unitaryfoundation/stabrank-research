---
id: S41166
aliases: [S41166]
kind: conjecture
title: Conj SRE_gamma - every unit vector of stabilizer rank at most s obeys the degree-4 Bell-projector / Gowers-U3 bound Psi_2(|f>) >= 2^(-C s^gamma) for some gamma < 1/2
status: stated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S41165]
assumes: []
concludes: []
related: [S0023, S39404, S39565, S40648, S40885, S40888, S41000, S41001, S41167, S41168]
proofs: []
referees: []
superseded_by:
tags: [conjecture, pauli-spectrum, gowers-u3, bell-projector, stabilizer-renyi, exponent, NORM-BASED, open, round62]
lean:
statement_sha: 118bd62c87a8e097
---

## Statement

There exist $\gamma\in(0,\frac12)$ and $C>0$ such that for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$ of stabilizer rank $\chi(|f\rangle)\le s$ ($s\ge1$), with $\Psi_2(|f\rangle)$ and $P_{\mathcal B_n}$ as in [[S41165]],
$$\Psi_2(|f\rangle)\ :=\ \frac1{2^n}\sum_{a,b\in\mathbb F_2^n}|\langle f|X^aZ^b|f\rangle|^4\ =\ 2^n\|P_{\mathcal B_n}|f\rangle^{\otimes 4}\|_2^2\ \ge\ 2^{-Cs^\gamma}.$$

## Description

NORM-BASED. Minimal smooth degree-$4$ polynomial target in the fidelity/extent hierarchy that directly implies exact [[S0023]] ([[S41167]]) while bypassing every known barrier and decoupling exact superquadratic $\chi(T^{\otimes n})$ from `AND_n` / [[S39404]]:

Restatement check:
- **Non-vacuous / proved at $\gamma=\frac12+o(1)$:** [[S41165]](4) proves $\Psi_2(|f\rangle)\ge 2^{-8\sqrt2\sqrt{s\log_2(2s)}}$ unconditionally for all $n,s,|f\rangle$.
- **Strictly weaker in form than [[S39565]], [[S40648]], [[S40888]], and [[S4580]]:** Implied by [[S39565]] (`EXT_\gamma`) via [[S41168]] (and hence by [[S4580]]). Unlike [[S40648]] and [[S40888]], $\Psi_2(|0^n\rangle)=1$ identically, so `SRE_\gamma` does not require proving superquadratic full-support rank of $|0^n\rangle$ ([[S39404]]).
- **Escapes all known barriers:** Escapes [[S41000]] (non-elimination target), [[S40885]] (single Clifford-invariant degree-$4$ polynomial with $\Psi_2(|\sigma\rangle)=1$, zero $2^{\Theta(n^2)}$ dilution), and [[S41001]](1) (distinguishes equal-Gram $I_3$ triples on $2$ qubits: $\frac59$ vs $\frac{73}{81}$, and satisfies $\Psi_2(n)\ge 2^{-8}$ on [[S4541]]).
- **Calibrated against every known construction:** Stabilizer states: $\Psi_2=1$; [[S4541]] and [[S40640]] chains: $\Psi_2\ge F_S^4\ge 2^{-8}$; [[S4532]] tensor powers: $\Psi_2(|0^{6t}\rangle)=1$; $T^{\otimes m}$ with $\chi\le 7^{m/6}$: $\Psi_2=(3/4)^m\ge s^{-6\log_7(4/3)}\approx s^{-0.887}$ (polynomial).
- **Not circular with [[S0023]]:** Base-uniform over all $n$-qubit states of rank $\le s$ (not restricted to $T^{\otimes n}$). External literature results (Bell-difference sampling + PFR, `arXiv:2304.13915` + `arXiv:2311.05762`, not used as ledger dependencies) link $\Psi_2$ polynomially to stabilizer fidelity $F_S\ge\Psi_2^{O(1)}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.6 (Conjecture 7) and Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md` **partial**: direct $\Psi_q$ Hölder DP ([[S41401]]) halves `S41165(4)`'s exponent to $\Psi_2(|f\rangle)\ge 2^{-4\sqrt{2s\log_2(2s)}-8}$ and establishes Rényi equivalence across all $q>1$ ([[S41400]]), plus tight calibrations down to $s^{-3.400}$ and reduction to massive $\ell_1$-cancellation on $O(s\log s)$ qubits ([[S41480]]); remains at $\gamma=\frac12+o(1)$.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md` **barrier**: vector-blind multi-coset splitting recursions via `S41280(1)`/`S41400(3)` over arbitrary isotropic subgroups $H$ and absorption sets $\mathcal A$ are provably floored at $\log_2 M(s)=\Omega_q(\sqrt s)$ on the compressed chain at $n=\lceil\sqrt s\rceil$ ([[S41402]]).

## History

- 2026-11-25 created in round 62 by line 20.
