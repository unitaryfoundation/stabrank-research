---
id: S41818
aliases: [S41818]
kind: theorem
title: Direct CCZ partial-swap gives c_CCZ >= 720/19121, c_CS >= 360/19121, and universal c_psi >= 120/19121
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0300, S0305, S0307, S41567, S41801, S41802, S41803, S41805, S41806]
related: [S41809, S41810, S41820]
proofs: [attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md, attacks/round66-exponent-push/verify_line19_certificates.py]
referees: [attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md, attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [CCZ, CS, universal, lower-bound, exponent, spectral-point, round66]
statement_sha: 8ffa4e90cfee162e
---

## Statement

In the notation of [[S0300]], the exact complex stabilizer-rank exponents satisfy:
1. $c_{\mathrm{CCZ}} = c_{\mathrm{Toffoli}} \ge \frac{720}{19121} = 0.0376549343\ldots > 0.03765493$, and $c_{C^{d-1}Z} \ge \frac{720}{19121}$ for every integer $d \ge 3$.
2. $c_{\mathrm{CS}} \ge \frac{360}{19121} = 0.0188274671\ldots > 0.01882746$.
3. For **every** non-stabilizer state $|\psi\rangle$ on any number of qubits $d \ge 1$,
$$
c_\psi \;\ge\; \frac{120}{19121} = 0.0062758223\ldots > 0.00627582.
$$

## Description

Because $|\mathrm{CCZ}\rangle$ directly implements a controlled-SWAP on a Bell pair via Clifford gates without any divisible outer code or $+L$/$+r$ preparation overhead, $k$ copies of $|\mathrm{CCZ}\rangle$ prepare the partial-swap character sector $U_\sigma$ of [[S41802]] directly at unit cost ($\tau_{\mathrm{CCZ}} = 1$, matching twice the `0.018828` binary partial-swap Poisson ceiling). Combining with random linear subcodes [[S41803]], Bell-label compression [[S41805]], and rectangle transport [[S41806]] certifies $c_{\mathrm{CCZ}} \ge 720/19121$ in exact rational `Fraction` arithmetic — a **+40.6% jump** over prior bounds derived via $c_T$.

Lifting $|\mathrm{CS}\rangle^{\otimes 2} \to |\mathrm{CCZ}\rangle$ (using $\mathrm{CS}^\dagger = \mathrm{CZ}\cdot\mathrm{CS}$ and postselected Clifford projection) yields $c_{\mathrm{CS}} \ge \frac{1}{2} c_{\mathrm{CCZ}} \ge 360/19121$. Applying [[S0307]] (reducing any $d$-qubit non-stabilizer $|\psi\rangle$ to a non-stabilizer single-qubit image) followed by the concentration step $\chi(\mathrm{CCZ}^{\otimes k}) \le \chi(\phi^{\otimes 6k})$ of [[S0305]] yields the universal lower bound $c_\psi \ge \frac{1}{6} c_{\mathrm{CCZ}} \ge 120/19121$ for every non-stabilizer state in any dimension.

## Evidence

Proved in `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` (Theorem 2.1) and verified with exact `Fraction` arithmetic in `attacks/round66-exponent-push/verify_line19_certificates.py` (0.05 GiB RSS, exit 0). Independently double-refereed PASS in `attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md` and `attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted double-refereed +40.6% certified exponent records for $|\mathrm{CCZ}\rangle$, $|\mathrm{CS}\rangle$, $C^{d-1}Z$, and all non-stabilizer states.
