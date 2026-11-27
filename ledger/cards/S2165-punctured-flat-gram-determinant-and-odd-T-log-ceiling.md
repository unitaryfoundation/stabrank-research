---
id: S2165
aliases: [S2165]
kind: theorem
title: Punctured-flat Gram determinant bound and odd-|T| log-ceiling on non-flat cells
status: refuted
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100, S0423, S0424, S0710, S2100, S2101, S2161]
assumes: []
concludes: []
related: [S1908, S2108, S2160, S2162, S2163, S2220, S2221]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md]
superseded_by: S4192
tags: [non-flat-cell, punctured-flat, Gram-matrix, smith-normal-form, S1908]
statement_sha: 236445388878a503
---

## Statement

Let $\Omega_T = A_T \setminus \bigcup_{j=1}^r H_j$ be a realised non-flat cell of rank $\rho_T \le |T| \le \mu - 1$, where $H_j \subsetneq A_T$ are proper affine subflats of $A_T \cong \mathbb{F}_2^d$.
1. **(Unpunctured subflat restriction):** If $\Omega_T$ contains an affine subflat $F \subseteq \Omega_T$ with $\mathrm{rank}(N_T|_F) = \rho_T$ (in particular, whenever $r = 1$ and $\mathrm{rank}(N_T|_{A_T \setminus H_1}) = \rho_T$), then $\epsilon_T(V) \le \epsilon_T \le \epsilon(N_T|_F)$. In particular, if $|T| = 5$ (for arbitrary $\mu_4$ phases), then $\epsilon_T \le 6 = 2\lceil\log_2 6\rceil$ by `S2161`; if $F$ is a common isotropic coset, then $\epsilon_T \le 2\lceil\log_2 \rho_T\rceil \le 2\lceil\log_2(\mu - 1)\rceil$ for all $\mu$ by `S0424`.
2. **(Punctured-flat Gram determinant bound):** Let $F \subseteq A_T$ ($|F| = 2^k$) be an affine subflat on which $\{\tau_l|_F\}_{l \in T}$ are pairwise orthogonal characters ($\sum_{x \in F} \overline{\tau_{l_0}(x)} \tau_l(x) = 2^k \delta_{l, l_0}$, with $k \le \lceil\log_2 |T|\rceil$ inside any separating isotropic coset by `S0423`), and suppose $S = F \setminus \Omega_T = \{x_1, \dots, x_s\} \subsetneq F$ ($s \ge 1$). Let $G_S \in R^{s \times s}$ have entries $(G_S)_{i, j} = \sum_{l \in T} \tau_l(x_i) \overline{\tau_l(x_j)}$. Then for every $y = \sum_{l \in T} c_l \tau_l|_{\Omega_T} \in \overline{\Lambda}_T$, the missing-value vector $\widehat{y}_S = (\sum_{l \in T} c_l \tau_l(x_j))_{j=1}^s$ satisfies $(2^k I_s - G_S)\widehat{y}_S \in R^s$, and if $\det(2^k I_s - G_S) \ne 0$,
   $$\epsilon_T(V) \le \epsilon_T \le 2k + v_\varpi\big(d_s(2^k I_s - G_S)\big) \le 2k + v_\varpi\big(\det(2^k I_s - G_S)\big).$$
3. **(Single-point puncture and odd-$|T|$ exact log-ceiling):** If $F \setminus \Omega_T = \{x_*\}$ ($s = 1$), then $\epsilon_T \le 2k + 2 v_2(2^k - |T|)$. Whenever $|T|$ is odd ($|T| \in \{3, 5, 7, \dots\}$) and $k \ge 1$, $2^k - |T| \in R^\times$ is odd, so $\widehat{y}(x_*) \in R$ automatically and
   $$\epsilon_T(V) \le \epsilon_T \le 2k \le 2\lceil\log_2 |T|\rceil.$$

## Description

Provides the first structural upper bounds on non-flat cell Smith invariant factors $\epsilon_T$ that beat the naive Hadamard-Smith bound $s(\rho_T)$ by exploiting ambient character orthogonality on $A_T$. When a separating character subflat $F \subseteq A_T$ ($|F| = 2^k$, $k \le \lceil\log_2 |T|\rceil$) is punctured at $S = F \setminus \Omega_T$, splitting the character sum over $F = (F \setminus S) \sqcup S$ produces the $s \times s$ Gram system $(2^k I_s - G_S)\widehat{y}_S \in R^s$ for the missing values on $S$. In particular, for a single-point puncture ($s = 1$) with $|T|$ odd (such as $|T| = 5$ at $\mu = 6$ or $|T| = 7$ at $\mu = 8$), $2^k - |T|$ is an odd unit in $R$, so the missing value $\widehat{y}(x_*)$ is forced to be integral and puncturing $F$ loses zero powers of $\varpi$.

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Proposition 3.1, Theorem 3.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N41.md`, under this card.

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Wrong. Clause 1's parenthetical and clause 3's chain fail: an $r=1$ cell with no full-rank flat, and $|T|=7$ with $k=4$ forced, so $2k=8>6$. The Gram bound itself stands. |
- 2026-10-30 Referee N41: the $r=1$ parenthetical and $k\le\lceil\log_2|T|\rceil$ fail. The Gram bound stands in S4192. attacks/round36-referee/Y3-report.md.
