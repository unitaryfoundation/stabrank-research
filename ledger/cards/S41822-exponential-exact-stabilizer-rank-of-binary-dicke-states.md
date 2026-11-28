---
id: S41822
aliases: [S41822]
kind: theorem
title: Exponential exact stabilizer rank of explicit binary Dicke states and non-partial-swap c_T >= 0.00574596
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0004, S0300, S0304, S41567, S41801, S41805, S41806, S41821]
related: [S0023, S41570, S41809, S41810, S41823]
proofs: [attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md, attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md, attacks/round66-exponent-push/verify_line21.py, attacks/round66-exponent-push/verify_line23.py]
referees: [attacks/round66-exponent-push/30-referee1-line21-binary-dicke-exponential-rank.md, attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [Dicke, symmetric, T-state, lower-bound, exponent, spectral-point, round66]
statement_sha: 24fb145c4180ea6a
---

## Statement

From the pure-unitary Ramond single-binary-Dicke crossing witness [[S41821]]:
1. **Surviving binary Dicke slice:** For every sufficiently large even $K = 2N$, there exists $d^*(K)\in (0.0141 K,\, 0.19935 K]$ such that
$$
\chi\bigl(|D^K_{d^*(K)}\rangle\bigr) \;\ge\; 2^{0.02298384\, K - O(\log K)}.
$$
2. **Explicit central binary Dicke state and symmetric subspace:** Combining (1) with [[S0304]], the explicit central binary Dicke states $|D^{2K}_K\rangle$ and symmetric spanning exponent $c_{\mathrm{sym}}$ of [[S0300]] obey unconditionally
$$
\chi\bigl(|D^{2K}_K\rangle\bigr) \;\ge\; 2^{0.02298384\, K - O(\log K)}, \qquad c_{\mathrm{sym}} \;\ge\; 0.02298384.
$$
3. **Non-partial-swap $c_T$ bound and Dicke-synthesis threshold:** Preparing $|D^K_d\rangle$ in $4K$ $|T\rangle$-states via a Boyar–Peralta Wallace tree with $|+\rangle$-postselection certifies the non-partial-swap lower bound
$$
c_T \;\ge\; 0.00574596
$$
(and $c_T \ge 0.00515431$ via the real-Clifford Neveu–Schwarz witness of [[S41821]](3) for all $K\ge 1$). More generally, setting $\tau_{\mathrm{Dicke}_2} := \limsup_{K\to\infty,\,K\text{ even}}\,\max_{0.0141 K < d \le 0.19935 K} T_{\mathrm{post}}(|D^K_d\rangle)/K$ (or the analogous per-bit $T$-count of any $\mathrm{poly}(K)$-term decomposition),
$$
c_T \;\ge\; \frac{0.02298384}{\tau_{\mathrm{Dicke}_2}},
$$
which beats [[S41809]] whenever $\tau_{\mathrm{Dicke}_2} < 1.7168$ and beats [[S41810]] ($0.014$) whenever $\tau_{\mathrm{Dicke}_2} < 1.6417$.

## Description

Proves the first direct exponential exact stabilizer-rank lower bound on binary Dicke states $|D^K_d\rangle$ (including the explicit quantifier-free central layer $|D^{2K}_K\rangle$ via Lean-verified [[S0304]]) and sets the highest non-partial-swap certified bound on $c_T$ ($0.00574596$, strictly $4.68\times$ above [[S41569]]'s $0.001228$ ceiling). Because $|V_h^{(d)}\rangle$ is pure-unitarily Clifford-equivalent to $|D^K_d\rangle \otimes |0^\ell\rangle \otimes |\mathrm{EPR}\rangle^{\otimes N}$, exact stabilizer rank transfers with zero overhead and yields a clean single-state synthesis target bypassing the entire `0.018828` binary partial-swap ceiling.

*(Note: Line 15 Theorem 3.1 earlier gave $\chi(|D^K_{K-m, m-q^*, q^*}\rangle) \ge 2^{0.0441970 K - O(\log K)}$ for ternary Dicke states with $q^*(K)\in[0.05668 K, 0.1161 K]$ and $c_T \ge 0.0044197$; the decoupled single-binary-Dicke witness above dominates it at every uniform $\tau_{\mathrm{Dicke}_2}$.)*

## Evidence

Proved in `attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md` (Theorem 2.1) and polished to exact strictly truncated `Fraction` certificates in `attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md` (Theorem 5.2, Cert 7: $\Delta/N \ge 0.045967683411$, $c_{\mathrm{Dicke}_2} \ge 0.022983841705$, $c_T \ge 0.005745960426$; Cert 8 NS: $c_T \ge 0.005154311124$), verified in `verify_line21.py` and `verify_line23.py` (0.04 GiB RSS, exit 0). Independently double-refereed PASS in `30-referee1-line21-binary-dicke-exponential-rank.md` and `32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted double-refereed exponential exact stabilizer-rank theorem for binary Dicke states and $c_T \ge 0.00574596$.
