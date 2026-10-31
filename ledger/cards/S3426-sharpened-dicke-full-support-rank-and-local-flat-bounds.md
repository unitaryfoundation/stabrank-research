---
id: S3426
title: Sharpened 1/64 full-support stabilizer rank and local-on-flat bounds for Dicke states
kind: theorem
status: deprecated
priority: high
uses: [S3421, S3796]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4283
statement_sha: 652e105c7644db2c
related: [S0001, S0004, S2545, S4103]
---

## Statement

Let $k \ge 1$ be any fixed integer and $n \ge 2k$.
1. **(Full-support and real quadratic-phase rank of $D^n_k$ and $W_m\otimes W_m$):** Both the full-support stabilizer rank $\mathrm{fs}(D^n_k)$ and the real quadratic-phase rank $R_2(\mathbf{1}_{\Lambda_k}) = \mathrm{fs}^{\mathrm{real}}(D^n_k)$ satisfy
   $$
   R_2(\mathbf{1}_{\Lambda_k}) \ge \mathrm{fs}(D^n_k) \ge \frac{(n - k\log_2 n)^2}{64\log_2 n + 32} = \Omega\left(\frac{n^2}{\log n}\right),
   $$
   and likewise $\mathrm{fs}(W_m\otimes W_m) \ge \frac{(2m - 2\log_2 m)^2}{64\log_2 m + O(1)} = \Omega(m^2/\log m)$ on $\mathbb{F}_2^{2m}$, improving the denominator $288\log_2 n + 144$ of `S2545` by a factor of $4.5$.
2. **(Explicit finite-$n$ crossover thresholds for $\mathrm{fs}(D^n_k)$):** Evaluating $\mathcal{B}_{\mathrm{DP}}(s) \ge 2^n/\binom{n}{k}$ shows that the unconditional lower bound on $\mathrm{fs}(D^n_k)$ strictly beats $\lceil(n-k+1)/2\rceil$ starting at $n = 2, 21, 28, 42$ and strictly exceeds $n$ starting at $n = 61, 77, 93, 113$ for $k = 1, 2, 3, 5$ respectively.
3. **(Sharpened local-on-flat cluster sparsity bound):** If $s_A \ge 1$ stabilizer terms in an exact decomposition of $D^n_k$ share the same $d$-dimensional affine support flat $A \subseteq \mathbb{F}_2^n$ and have nonzero sum $g_A = \sum_{r=1}^{s_A}\tau_r\mathbf{1}_A$ on $A$, then
   $$
   \frac{|A\cap\Lambda_k| + \bigl|\bigcup_{l':A_{l'}\ne A}(A\cap A_{l'})\bigr|}{2^d} \ge \frac{|\mathrm{supp}(g_A)|}{2^d} \ge \frac{1}{\mathcal{B}_{\mathrm{DP}}(s_A)} \ge \frac{1}{\mathcal{B}_*(s_A)} \ge 2^{-4\sqrt{2s_A\log_2(2s_A)}}.
   $$
   In particular, any $d$-dimensional flat $A$ whose outside-layer points $A\setminus\Lambda_k$ are cancelled purely internally by states supported on $A$ requires $s_A \ge \frac{(d - k\log_2(d+1))^2}{64\log_2 d + O(1)}$ states.

## Proof

Applying the sharpened quadratic-phase uncertainty principle $|\mathrm{supp}(g)|/2^n \ge \mathcal{B}_{\mathrm{DP}}(s)^{-1} \ge \mathcal{B}_*(s)^{-1} \ge 2^{-4\sqrt{2s\log_2(2s)}}$ of `S3421` to $g(x) = \mathbf{1}_{\Lambda_k}(x)$ (which has $|\mathrm{supp}(g)| = \binom{n}{k} \le n^k$) gives $4\sqrt{2s\log_2(2s)} \ge n - \log_2\binom{n}{k} \ge n - k\log_2 n$. Squaring both sides gives $32s\log_2(2s) \ge (n - k\log_2 n)^2$, and since $\log_2(2s) \le 2\log_2 n + 1$ for $s \le n^2$, we obtain $s \ge \frac{(n-k\log_2 n)^2}{64\log_2 n + 32}$. Part (2) follows by comparing $\min\{s : \mathcal{B}_{\mathrm{DP}}(s) \ge 2^n/\binom{n}{k}\}$ against $\lceil(n-k+1)/2\rceil$ and $n$ (`scripts/round32_agent09_checks.py`). Part (3) follows by pulling back $g_A|_A$ along an affine bijection $\iota : \mathbb{F}_2^d \to A$, applying `S3421` on $\mathbb{F}_2^d$, and using $|A\cap\Lambda_k| \le \binom{d}{\le k} \le (d+1)^k$ (`S0348`).

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Minor: $=$ S2545 with $12\to4\sqrt2$; valid only for $n\ge k\log_2n$, card says $n\ge2k$ Status unchanged.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: S0348 re-pointed to S3796, where only the range changes, to $n\ge3$.
- 2026-10-30 S2545 is named only to compare denominators; the proof rests on S3421. See attacks/round36-referee/Z3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N102.md`): Overclaimed. Clause 1 squares $n-k\log_2n$, negative on $2k\le n<k\log_2n$; there the sealed bound exceeds the method (at $n=64,k=32$: claims 40, tools give 29). No counterexample. |
- 2026-10-31 Per attacks/round36-referee/referee-N102.md, S2303 is not invoked, because S3421(2) replaces it.
- 2026-10-31 Round 36: Overclaimed (attacks/round36-referee/referee-N102.md): unsigned square, 'starting at', subset $s_A$, absolute $O(1)$; corrected in S4283, see attacks/round36-referee/Y12-report.md.
