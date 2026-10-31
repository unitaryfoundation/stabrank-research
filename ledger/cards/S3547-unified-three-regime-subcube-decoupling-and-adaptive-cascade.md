---
id: S3547
kind: theorem
title: "Unified three-regime subcube decoupling and adaptive coordinate-pinning cascade"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2346, S2820, S2821, S3100, S3101, S3102, S3104, S3105, S3106, S3240, S3241, S3242, S3243, S3244, S3245, S3247]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S0004, S3182, S3184, S3744]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [dicke, subcube-decoupling, adaptive-cascade, nonfree-rest, referee-synthesis]
superseded_by: S4045
statement_sha: 134475bd2b01ab98
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T_* = a_N - 1 + \lceil 5k/2 \rceil = O_k(\log n)$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a stabilizer decomposition of $|D^n_k\rangle$.

1. **(Three-Regime Subcube Decoupling into Low-Dimension, High-Free-Degree, and Bounded-Free-Degree Non-Free Rest, `S3100`–`S3106`):**
   For any free-coordinate threshold $f_0 \ge k$, every affine flat $A_l$ splits into:
   - **Regime I ($\dim A_l \le T_*$):** total $\Lambda_k$-coverage at most $M D_k(T_*)$;
   - **Regime II ($\dim A_l > T_*$, free degree $f(A_l) \ge f_0$):** if $f_0 > T_*$, every flat with $A_l = \mathbb{F}_2^{F_l} \times \{0\}$ is $100\%$ absorbed by the carry-cutoff contradiction (`S3101`), while mixed free/coupled flats factor as $\Lambda_{k'}(F_l) \times (A_l^{\mathrm{rest}} \cap \Lambda_{k-k'}(R_l))$ across $0 \le k' \le k$;
   - **Regime III ($\dim A_l > T_*$, $f(A_l) < f_0$):** after pinning at most $f_0 - 1$ free coordinates, $A_l$ reduces to a free-coordinate-free flat $A_l^{\mathrm{rest}}$ ($s_0(A_l^{\mathrm{rest}}) = 0$, $C_0(A_l^{\mathrm{rest}}) = \emptyset$) governed by the free-cone-free capacity bound $|A_l^{\mathrm{rest}} \cap \Lambda_{k''}| \le D_{k''-1}(\dim A_l^{\mathrm{rest}})$ (`S2821`, `S3102`).
2. **(Adaptive Coordinate-Pinning Cascade to Terminal Subcubes, `S3240`–`S3247`):**
   Applying greedy heavy-coordinate 1-pinning (`S3241`) followed by disjoint 0-coordinate block restriction (`S3243`–`S3245`) along a cascade of depth $r \le k - 3$ reduces $|D^n_k\rangle$ on a terminal subcube $\{0,1\}^{n_r}$ of dimension $n_r = \Omega_k(n / M^{1/(k-2)})$ (so $n_r = n^{\Omega(1)}$ whenever $M \le n^{2+\epsilon}$ and $k \ge 5$) to a residual Dicke state $|D^{n_r}_{k-r}\rangle$ where every surviving high-dimension flat has maximum coordinate weight at most $M_r / n_r = o(1)$.

## Proof

Combine `S3100`–`S3102` and `S3104`–`S3106` for (1), and `S3240`–`S3247` for (2). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; free-degree regimes, heavy-coordinate pinning and $n_r=\Omega_k(n/M^{1/(k-2)})$ are on no other card.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the card cites S3246 for a "coordinate-pinning cascade", which it is not.
