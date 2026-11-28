---
id: S41820
aliases: [S41820]
kind: theorem
title: Catalysis-immunity of the binary partial-swap wall and magic-seed conversion barriers for c_T
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0300, S41802, S41803, S41806]
related: [S41810, S41818]
proofs: [attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md, attacks/round66-exponent-push/verify_line19_certificates.py]
referees: [attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md, attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [T-state, barrier, catalysis, CCZ, CS, exponent, round66]
statement_sha: 4403155bf8f2e9dd
---

## Statement

1. **Catalysis-immunity:** Under Choi normal form and stabilizer Rényi-$\alpha$ monotonicity ($\alpha \ne 1$, with global phase invariance $|\Psi_0\rangle = U_C|\Phi_0\rangle$), catalytic postselected Clifford protocols converting $|T\rangle^{\otimes N}$ plus a catalyst $|\Phi\rangle$ into a binary partial-swap sector cannot lower the asymptotic $|T\rangle$-cost per swap below the non-catalytic bound, leaving the binary partial-swap Poisson ceiling ($c_T \le 0.018828$) invariant under catalysis.
2. **Plotkin and postselected magic-seed barriers:** Every $Z$-checked $|T\rangle/|T^\dagger\rangle$ encoding preparing $|\mathrm{CS}\rangle^{\otimes m}$ satisfies the Plotkin barrier $N \ge 3m$, and exact single-copy postselected preparation costs satisfy $F_{\mathrm{post}}(|\mathrm{CCZ}\rangle) = 6$ and $F_{\mathrm{post}}(|\mathrm{CS}\rangle) \ge 5$, preventing direct seed-conversion reductions from [[S41818]] ($c_{\mathrm{CCZ}} \ge 720/19121$, $c_{\mathrm{CS}} \ge 360/19121$) from improving $c_T$ above [[S41809]].

## Description

Closes the magic-seed conversion and catalytic-compression escape hatches around [[S41818]]. Even though direct $|\mathrm{CCZ}\rangle^{\otimes k}$ and $|\mathrm{CS}\rangle^{\otimes k}$ partial-swap witnesses reach $c_{\mathrm{CCZ}} \ge 0.037655$ and $c_{\mathrm{CS}} \ge 0.018827$, converting $|T\rangle$ states into $|\mathrm{CCZ}\rangle$ or $|\mathrm{CS}\rangle$ (even with arbitrary catalysts or $Z$-checked codes) incurs enough magic-state overhead to block any gain on $c_T$ beyond [[S41809]].

## Evidence

Proved in `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` (Theorems 2.2–2.4 and Corollary 2.2) and checked in `attacks/round66-exponent-push/verify_line19_certificates.py`. Independently double-refereed PASS in `attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md` and `attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted double-refereed catalysis-immunity and magic-seed conversion barrier card.
