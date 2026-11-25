---
id: S40888
aliases: [S40888]
kind: conjecture
title: Conj FID_lin_gamma - every unit vector in the span of s full-support phases correlates at level 2^(-C s^gamma) (gamma < 1/2) with some linear shift chi_d phi_j of one of the s generators
status: stated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2305, S4271]
assumes: []
concludes: []
related: [S0023, S39404, S39784, S40648, S40886, S40889]
proofs: []
referees: []
superseded_by:
tags: [conjecture, fidelity, full-support, linear-shift, AND, exponent, NORM-BASED, open, round62]
lean:
statement_sha: 38c2314016b1513f
---

## Statement

There exist $\gamma\in(0,\frac12)$ and $C>0$ such that for every $n\ge1$, every list $\Phi=(\phi_1,\dots,\phi_s)$ of $s\ge1$ full-support $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$, and every unit vector $f\in\mathrm{span}(\Phi)$,
$$F_{\mathrm{lin}}(\Phi;f)\ :=\ \max_{1\le j\le s}\max_{d\in\mathbb F_2^n}|\langle\chi_d\phi_j,f\rangle|^2\ \ge\ 2^{-Cs^\gamma}.$$

## Description

NORM-BASED. Sharp structural strengthening of [[S40648]] (FID$^{\mathrm{fs}}_\gamma$) that restricts the correlating phase $\psi$ from the $2^{\Theta(n^2)}$-sized set $\mathcal P_{\mathrm{fs}}$ to the $s$ Walsh-twisted orthonormal bases $\{\chi_d\phi_j:d\in\mathbb F_2^n\}$ of the generating phases $\phi_1,\dots,\phi_s$ (equivalently, by [[S40886]](2), maximizing Pauli energy $\mathbb E_a[|\langle f|X^aZ^{B_ja}|f\rangle|^2]$ over only the $s$ symmetric matrices $B_1,\dots,B_s$ of $\Phi$!). Simultaneously implies [[S40648]] (hence exact [[S0023]] and [[S39404]] via [[S40649]]) **and** [[S39784]] (E-AND$_A$ for $A=1/\gamma>2$) via [[S40889]].

Restatement check:
- **Non-vacuous / proved at $\gamma=\frac12+o(1)$:** [[S40886]](3)(b) proves $F_{\mathrm{lin}}(\Phi;f)\ge2^{-12\sqrt{s\log_2(2s)}}$ unconditionally for all $n,s,\Phi,f$.
- **Calibrated against every known construction:** Unlike inside-span fidelity (which fails exponentially at $<2^{-s/2}$ on [[S4541]] and [[S40640]], [[S40886]](1)), allowing linear shifts $\chi_d\phi_j$ heals [[S4541]] and [[S40640]] to $>\frac12$ (since $\psi_L$ differs from $B_L$ only by a character) and [[S40641]] to $1$; on [[S4532]] tensor powers and their bent-Hadamard transforms, $F_{\mathrm{lin}}=s^{-\log_764}\approx s^{-2.137}$ (polynomial!).
- **Strictly distinct from [[S40648]], [[S39784]], [[S39404]], and [[S0023]]:** Stronger than [[S40648]] and [[S39784]] (at $f=1$ alone, $F_{\mathrm{lin}}(\Phi;1)$ is equivalent to [[S39784]] by [[S40886]](3)(a)), yet still asks only for a single correlating phase (no $\ell_1$ decomposition or code-valued elimination certificate).

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7 (Conjecture 8) and Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md` **partial**: proved image-span bound $F_{\mathrm{lin}} \ge (s \cdot 2^{r_{\mathrm{span}}})^{-1}$, adaptive qubit reduction to $O(s^{1+\gamma})$ qubits ([[S41162]]), and explicit tensor-power separations $F_{\mathrm{lin}}(\Phi_t;1)=s^{-\log_3 4}$ and $s^{-2}$ vs $F_{\mathrm{fs}}(1)=1$ ([[S41164]]), while [[S41163]] seals support-LP, Kerdock span-average, and `S4541` coefficient-weighted-average attacks.

## History

- 2026-11-25 created in round 62 by line 13.
