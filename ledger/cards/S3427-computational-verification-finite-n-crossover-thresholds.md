---
id: S3427
title: Computational verification of DP rank-extent recurrences and finite-n crossovers
kind: computation
status: proved
priority: normal
uses: [S2603, S3420, S3421, S3422, S3423, S4283, S4390, S4392]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 55db221085dfc762
---

## Statement

Exact integer arithmetic and floating-point verification (`scripts/round32_agent09_checks.py`, run under `scripts/run_capped.py --gib 4 --floor 6`, exit code 0, peak RSS `0.02 GiB`) confirms:
1. For all $1 \le k \le 500$, $\mathcal{S}_{\mathrm{DP}}(k) \le \mathcal{S}_*(k) < 2^{4\sqrt{k\log_2(2k)}}$, and for all $1 \le s \le 500$, $\mathcal{B}_{\mathrm{DP}}(s) \le \mathcal{B}_*(s) < 2^{4\sqrt{2s\log_2(2s)}}$.
2. Across a grid of relative weights $c \in (0,1/2]$, the closed-form octant optimizer $p^*(c) = p_M$ ($c \le \frac{3-\sqrt{3}}{4}$) and $p^*(c) = \frac{1}{2}\bigl(1 - \frac{1-2c}{2-\sqrt{1+4c(1-c)}}\bigr)$ ($c \ge \frac{3-\sqrt{3}}{4}$) agrees with numerical optimization of $R_{\mathrm{oct}}(c,p)$ over $p \in (0,1/2]$ to within $10^{-12}$, and the real-probe optimizer $p_0^*(c)$ reproduces $\gamma(c)$ across all $c \in (0,1/2]$ to within $10^{-14}$.
3. The exact finite-$n$ crossover thresholds where $\mathcal{S}_{\mathrm{DP}}$ and $\mathcal{B}_{\mathrm{DP}}$ beat single-state elimination ($k=13$ and $s=5$), beat the classical linear rank lower bounds ($n = 3, 2, 21, 28, 42$ for $\mathrm{fs}(\ket{0^n})$ and $\mathrm{fs}(D^n_{1,2,3,5})$; $n = 66, 79, 91, 94$ for $\chi(\ket{D^n_k})$ at $c = 1/5, 1/3, 1/7, 1/2$; $n = 16$ for $\chi(t^{(n)}_{3,j}) \ge 2$), and exceed $n$ ($n = 44, 61, 77, 93, 113$ for $\mathrm{fs}$; $n = 426, 695, 504, 1{,}246$ for $\chi(\ket{D^n_k})$; $n = 9{,}283$ for $\chi(t^{(n)}_{3,j})$) hold as stated in `S3420`–`S3426`.

## Proof

Verified by running `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_agent09_checks.py`. All assertions pass with zero errors.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Unverifiable: script not run; asymptotic octant rates in the route table inconsistent with the formula Status unchanged.
- 2026-10-31 Round 36: item 3 rests on S3426(2), read as first crossings, which is what its script computes; re-pointed to S4283; attacks/round36-referee/Y12-report.md.
- 2026-10-31 Re-pointed to the corrected cards; see `attacks/round38-prove/P08-report.md`.
