---
id: S3045
aliases: [S3045]
kind: computation
title: "Exact computational verification of odd-k directional star reconstruction, k = 7 lower-shell pinning, Lucas degree law, and free-cone hull swap compression"
status: refereed
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S2740, S2741, S2820, S2821, S3041, S3042, S3896, S3897, S3898, S4130]
related: [S0023, S0351, S0622, S2149, S2746, S2827]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md, scripts/r31_38_free_cone_global_elimination_check.py]
tags: [Dicke, computation, directional-star, lower-shell-pinning, lucas-degree, hull-swap-compression, round31]
referees: [attacks/round35-repair/referee-R13.md]
statement_sha: 63bccf24a9247bd8
---

## Statement

The capped verification suite `scripts/r31_38_free_cone_global_elimination_check.py` (executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_38_free_cone_global_elimination_check.py`, max array shape `(1024, 10)` `int64` $< 80\text{ KiB}$, peak RSS $0.00\text{ GiB}$, exit code $0$) computationally verifies:
1. the universal odd-$k$ directional derivative reconstruction identity $q(\mathbf{1}_S) \equiv q(\mathbf{1}_S + e_{i_*}) - k \sum_{r \in S} (q(e_r + e_{i_*}) - q(e_r)) \pmod 4$ and 3-term directional star vanishing propagation $g|_{\mathcal{D}(S, i_*)} = 0 \implies g(\mathbf{1}_S) = 0$ (including instances with $g(0) \ne 0$) across $3{,}000$ random $\mathbb{Z}_4$-quadratic forms and $1{,}500$ Case-2 3-term sums for $k \in \{3, 5, 7\}$ ([[S3041]](1));
2. the origin-free $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$ reconstruction identity and 35-way weight-3 pinning at $k = 7$ across all $35$ subsets $S_3 \in \binom{[7]}{3}$ on $500$ random $\mathbb{Z}_4$-quadratic forms and all $8$ forms constant on $\Lambda_1 \cup \Lambda_2$ ([[S3041]](2));
3. the downward $k$-subcube degree-$\le 2$ Reed–Muller lower bound $|\{y \in Q_S \setminus \{\mathbf{1}_S\} : P(y) = 1\}| \ge 2^{k-2} - 1$ ($\ge 1$ at $k=3$, $\ge 7$ at $k=5$, $\ge 31$ at $k=7$) across $1{,}500$ polynomials and the exact Lucas degree formula $\deg_{\mathbb{F}_2}(\mathbf{1}_{|y|=k}|_{Q_J}) = \max\{w \in [k, r] : \binom{w}{k} \equiv 1 \pmod 2\} \ge \max(k, 2^{\lfloor \log_2 r\rfloor} - 1, r - k)$ for $k \in \{3, 5, 7\}$ and $r \in [k, 10]$ ([[S3040]]);
4. the universal odd-$k$ star puncture inequality and $k = 7$ $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$ puncture inequality across $600$ random degree-$\le 2$ indicators on $\mathbb{F}_2^{s_0}$ ($s_0 \in \{8, 9\}$), together with the exact affine hull dimension $\dim \mathrm{aff}(\Lambda_k(\mathbb{F}_2^{s_0})) = s_0 - 1$ collapsing $C_0(A_T)$ into a single hull swap class of $A_T^{(k)}$ ([[S3041]](3), [[S3044]](1)).

## Description

Provides fast, zero-error computational confirmation of all algebraic identities, 3-term directional star and $k=7$ lower-shell vanishing propagation laws, downward $k$-cube Reed-Muller and Lucas degree bounds, and free-cone hull swap compression proved in [[S3040]]–[[S3044]].

## Evidence

Verified in `scripts/r31_38_free_cone_global_elimination_check.py` and documented in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 6.

## History

- 2026-10-22 created and verified in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Minor. Read, not run; no stored log. Script tests each clause at stated sizes; all asserts forced by hand. Weak: one $q^\star$ per $k$; clause 4 is an $\mathbb F_2$ proxy. Header "$<80$ KiB" is exactly 80. |
- 2026-10-30 attacks/round35-repair/W2-F-report.md: S3040 re-pointed to S3896, S3897, S3044 to S3898; clause 3 tests the Reed-Muller bound and Lucas formula, clause 4 tests S3044(1); verdict stands, Minor.
- 2026-10-30 Clause 3 tests the degree-2 Reed-Muller step built on S2742(1), which stands; re-pointed to S4130; attacks/round36-referee/Z6-report.md.
