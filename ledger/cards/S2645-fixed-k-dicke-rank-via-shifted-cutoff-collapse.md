---
id: S2645
aliases: [S2645]
kind: theorem
title: "Fixed-k (k = 3, 5) near-dimension Dicke stabilizer rank bound via shifted-cutoff component collapse"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S0065, S0623, S2140, S2142, S2240, S2342, S2343, S2345, S2401, S2402, S2422, S2643, S2644]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S4062]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke-state, stabilizer-rank, fixed-k, k3, k5, shifted-cutoff, round31]
superseded_by: S4062
statement_sha: 6b8dd7fedb5e573c
---

## Statement

Fix $k \in \{3, 5\}$ (or any fixed integer $k \ge 3$) and any fixed integer cutoff $e_{\mathrm{cut}} \ge 0$ (such as $e_{\mathrm{cut}} = 2$, which eliminates all $e_3 \in \{1, 2\}$ 3-cells and all mixed-layer 3-cells of [[S2402]](3) at zero flat blowup). Set $N_{\mathrm{eff}} = \lfloor(e_{\mathrm{cut}}+2)/2\rfloor + 2$ and $T_* = a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(e_{\mathrm{cut}}+5)\rceil = O_k(\log n)$.

1. **(Unconditional Exact Finite-$n$ Layer Slicing at $k = 3$ and $k = 5$):** For every stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $n \ge k$ qubits, we have unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k),$$
   where at $e_{\mathrm{cut}} = 2$ ($N_{\mathrm{eff}} = 4$), $T_* = a_4 - 1 + \lceil 7k/2 \rceil = O_k(\log n)$ and $D_k(T_*) = \Theta_k((\log n)^{\lfloor k/2 \rfloor})$.

2. **(Near-Dimension Rank $\Omega_k(n^k / (\log n)^{\lfloor k/2 \rfloor})$ From Shifted-Cutoff 3-Overlap Deficit):** If for some fixed $e_{\mathrm{cut}} \ge 0$ and $\delta > 0$, any optimal decomposition of $D^n_k$ satisfies
   $$h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k},$$
   then
   $$\chi(D^n_k) \ge |L| \ge \frac{\delta \binom{n}{k}}{D_k(T_*)} = \Omega_{k, e_{\mathrm{cut}}, \delta}\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
   In particular, at $k = 3$ this yields $\chi(D^n_3) = \Omega_\delta(n^3 / \log n) = \omega(n^{2+\epsilon})$ (settling [[S0351]], [[S0622]], and [[S0023]]), and at $k = 5$ this yields $\chi(D^n_5) = \Omega_\delta(n^5 / (\log n)^2) = \omega(n^{2+\epsilon})$ (settling [[S0045]], [[S0622]], and [[S0023]]).

## Description

Applies the shifted-cutoff component-collapse theorem [[S2643]] and the 3-cell pruning decomposition [[S2644]] to fixed $k \in \{3, 5\}$. Shifting the collapse cutoff from $e_{\mathrm{cut}} = 0$ ([[S2346]]) to $e_{\mathrm{cut}} = 2$ changes $T_* = O_k(\log n)$ by only $+k = O(1)$ while narrowing the overlap error locus from $\operatorname{Ov}_3(H_{\ge 1})$ to $\operatorname{Ov}_3(H_{\ge 3})$, completely eliminating all 3-cells with $e_3 \in \{1, 2\}$, all mixed-layer 3-cells of [[S2402]](3), and all $m$-cells with at most $2$ pieces of depth $\ge 3$.

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 5 (Theorem 5.2).

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: $D_k(T_*)=\Theta((\log n)^{\lfloor k/2\rfloor})$ is false for S0041's $D_k$. Real loss: the sealed rates and S0351. S2643(3) holds clause 1; S4062 holds clause 2 at rate $(n/\log n)^k$.
