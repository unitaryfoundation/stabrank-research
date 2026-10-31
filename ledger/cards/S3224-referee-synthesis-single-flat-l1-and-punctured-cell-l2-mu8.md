---
id: S3224
kind: theorem
title: "Referee synthesis of single-flat log law S2107 and punctured-cell S2108/S1908 at mu0 = 7, 8 and unconditional V^acell slicing"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0004, S0041, S0100, S0425, S0500, S0544, S2101, S2102, S2103, S2104, S2106, S2109, S2161, S2162, S2163, S2165, S2220, S2221, S2462, S2465, S2485, S2580, S2900, S2901, S2902, S2903, S2904, S2905, S2906, S3786, S3787, S3790]
assumes: []
concludes: []
related: [S1908, S2107, S2108]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [single-flat, log-law, punctured-cell, affine-phase-cell, multiplicity-8, referee-synthesis]
superseded_by: S4104
statement_sha: 791fbb89debd7a38
---

## Statement

Combining the mod-2 fibre real-rank reduction (`S2460`–`S2466`, `S2900`–`S2904`), the punctured-cell Kraft/density slicing theorems (`S2480`–`S2488`, `S2905`), and the general-$\mu_0$ high-deep $V^{\mathrm{acell}}$ layer slicing theorem (`S2580`, `S2906`):

1. **(Certified Regimes of the Single-Flat Log Law `S2107` at $M \le 8$):**
   For a single-flat $\mu_4$ quadratic phase space $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ on $A \cong \mathbb{F}_2^d$ with mod-2 fibres $F_a = L^{-1}(a) = x_a + K$ ($a \in W$, $\rho_a = \mathrm{rank}(N_{F_a})$, $\rho_{\max} = \max_{a \in W} \rho_a$):
   - For $1 \le M \le 6$: $a_{\max}(V) \le 2\lceil\log_2 M\rceil$ holds **unconditionally for all $\mu_4$ phase families** (`S0425`, `S2161`, `S2465`).
   - For $M \in \{7, 8\}$ with real phase ratios ($r_L = 0$): $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ holds **unconditionally** (`S2162`, `S2221`), and at $M = 7, k = 4$ every rank-7 quadratic realisation $\Phi : K \to P_z$ factors through $\bar{m} = 3$ ($|\bar{K}| = 8$) with affine-subflat atoms (`S2901`(1)).
   - For $M \in \{7, 8\}$ with general $\mu_4$ phases ($r_L \ge 1$): $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ holds across (i) the full-rank fibre regime $\rho_{\max} = M$ (`S2902`), (ii) the corank-1 fibre regime $\rho_0 = M - 1$ with weight-2 duplicate or weight-4 Hadamard nullspace relations (`S2904`(2)), (iii) any family admitting an $r_{12} = 0$ zero-loss hyperplane split (`S2460`) or isotropic coset cluster decoupling (`S2461`, `S2466`), and (iv) the low-rank fibre regime $\rho_{\max} \le 5$ without coupled $H_4$-fibre glue exceeding $\varpi^4$ (`S2903`(1), `S2904`(3)).

2. **(Certified Regimes of `S2108` and `S1908` at $\mu_0 = 7, 8$):**
   In any multiplicity-$\mu_0$ basis ($\mu_0 \le 8$), every realised non-flat cell $C = A_T \setminus \bigcup_{j=1}^k B_j$ ($|T| \le \mu_0 - 1 \le 7$) whose single-flat span $V_T$ satisfies $a_{\max}(V_T) \le 2\lceil\log_2 \mu_0\rceil$ obeys $\epsilon_T(V) \le 2\lceil\log_2 \mu_0\rceil$ whenever either $k = 1$ (single puncture), or $K(C) = \sum_{j=1}^k 2^{-c_j} < 1$ with a full-rank unpunctured subflat $F^* \subseteq C$ (including all $k \in \{2, 3\}$ with $\dim A_T - k \ge 4$), or $|T| = 7$ with a singleton or odd-multiplicity subflat puncture on a $2^3$-point character subflat (`S2905`).

3. **(Unconditional General-$\mu_0$ High-Deep Layer Slicing on $V^{\mathrm{acell}}$ for All $\mu_0 \ge 1$, `S2580`, `S2906`):**
   On the $n$-free affine-phase-cell closure $V^{\mathrm{acell}}$ (`S2103`), every realised phase-cell $(T, a)$ ($|T| \le \mu_0$) has real phase ratios on the affine flat $F_a = L_T^{-1}(a) \subseteq A_T$ with universal real Smith ceiling $e_{\mathbb{R}}(\mu_0) := \max(2\lceil\log_2 \mu_0\rceil, s_{\mathbb{R}}(\mu_0 - 1)) \le 2\mu_0 - 2$ (and $e_{\mathbb{R}}(\mu_0) = 2\lceil\log_2 \mu_0\rceil \le 6$ for all $\mu_0 \le 7$, $e_{\mathbb{R}}(8) \le 8$). Consequently, for **every** $\mu_0 \ge 1$ and $k > 2\mu_0$, the truncated $V^{\mathrm{acell}}$ layer slicing bound of `S2580` / `S2906`(2) holds **unconditionally** without requiring `S2107` or `S2108`.

## Proof

Part (1) combines `S0425`, `S2161`, `S2162`, `S2221`, `S2460`–`S2466`, and `S2900`–`S2904`. Part (2) follows from `S2484`, `S2485`, and `S2905`. Part (3) follows from `S2103`, `S2580`, and `S2906`(2) using the unconditional real Smith ceiling $s_{\mathbb{R}}(|T|) \le 2|T| - 2$ (`S0425`, `S0544`) and real single-flat log law at $|T| \le 8$ (`S2162`, `S2221`). $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X3.md`, under this card.

Refuted in round 36: the counterexample is in `attacks/round36-referee/Z3-report.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X3.md`): Wrong. (2), branch $k=1$: example E has $\mu=8$, $|T|=7$, $\epsilon_T(V)=8>6$. (1) rests on S2465, S2904(2),(3). (3): $e_{\mathbb R}\le2\mu_0-2$ has no source. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: (1) rests on S2465, S2904(2), S2904(3), and (H); surviving regimes are $M\le5$, $M\in\{7,8\}$ with $r_L=0$ or $\rho_{\max}=M$, S3786 and S3787 with (H).
- 2026-10-30 attacks/round35-repair/W2-B-report.md: Part 2 is S2905 restated and inherits S2905's status (F2).
- 2026-10-30 attacks/round35-repair/W3-E-report.md: only clause (3) has one home, S2580(3); (1) is S2902, S3786, S3787 in their ranges; (2) branch $k=1$ false by example E of attacks/round35-repair/referee-X3.md.
- 2026-10-30 Refuted card; its one clause with a single home moves from S2580 to S4104. See attacks/round36-referee/Z3-report.md.
