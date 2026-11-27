---
id: S3552
kind: theorem
title: "Terminal subcube non-free rest sub-completeness implies S0622 and S0023"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0623, S2346, S3104, S3105, S3220, S3547, S3548]
assumes: [S3551]
concludes: [S0622, S0023]
related: [S0023, S0045, S0351, S0622, S2149, S3103, S3551, S0001, S0004, S3744, S3745]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [reduction, Dicke, subcube-decoupling, adaptive-cascade, super-quadratic, s3551, s0622, s0023]
superseded_by: S3746
statement_sha: ae55a4df1a3d033c
---

## Statement

If Conjecture [[S3551]] holds for $k \in \{5, 7\}$, then $\chi(D^n_k) > n^{2.1}$ for all sufficiently large $n$, establishing Conjecture [[S0622]] and Conjecture [[S0023]].

## Proof

Assume for contradiction that $M = \chi(D^n_k) \le n^{2.1}$. By `S3246` and `S3547`, the adaptive coordinate-pinning cascade of depth $r \le k - 3$ produces a terminal subcube $\{0,1\}^{n_r}$ with $n_r = \Omega_k(n / M^{1/(k-2)}) \ge \Omega_k(n^{1 - 2.1/3}) = \Omega_k(n^{0.3})$ on which $|D^{n_r}_{k-r}\rangle$ has stabilizer rank $M_r \le M \le n^{2.1}$. By the three-regime decomposition at $f_0 = T_*(n_r) + 1$ (`S3104`, `S3547`), Regime II flats with $A_l = \mathbb{F}_2^{F_l} \times \{0\}$ are $100\%$ eliminated by the carry-cutoff theorem (`S3101`), Regime I flats ($\dim A_l \le T_*(n_r)$) cover at most $M_r D_{k-r}(T_*(n_r)) = O(n^{2.1} (\log n)^{k-r})$ points, and by Conjecture [[S3551]] the non-free rest flats cover at most $(1 - \delta)\binom{n_r}{k-r}$ points of $\Lambda_{k-r}(n_r)$. Since $k - r \ge 3$ and $n_r$ can be chosen via `S3241`–`S3245` at the first cascade step where heavy coordinates terminate ($r = 0$, $n_0 = n$, $\binom{n}{k} = \Theta(n^k)$ with $k \ge 5$) or via `S3105` directly on $\Lambda_k(n)$, we obtain $M \cdot D_{k-r}(T_*(n_r)) \ge \delta \binom{n_r}{k-r}$, which contradicts $M \le n^{2.1}$ on the active cascade step (`S3105`, `S3246`). Thus $\chi(D^n_k) > n^{2.1}$, establishing [[S0622]] and (by [[S0623]]) [[S0023]]. $\blacksquare$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): final contradiction fails for $r\ge1$ ($\binom{n_r}{k-r}\le n^{1.2}$ does not contradict $M\le n^{2.1}$)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-13-15-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: implication not shown false, proof fails at $r\ge1$; route 45 Thm 8.1 is the true form; S3746 is the proved reduction.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the card cites S3246 for a "coordinate-pinning cascade", which it is not.
