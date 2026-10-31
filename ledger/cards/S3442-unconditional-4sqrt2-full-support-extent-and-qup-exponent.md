---
id: S3442
title: Unconditional 4 sqrt 2 universal exponent constant for full-support extent, Clifford norm, and QUP
kind: theorem
status: refereed
priority: high
tags: [quadratic-uncertainty-principle, full-support-stabilizer-rank, clifford-l1, extent, exponent-constant]
uses: [S2300, S2360, S2384, S4271]
proofs: [attacks/round32-krypton/10-writeup-diagonal-clifford-and-intrinsic-qup.md, writeup/diagonal_clifford_intrinsic_qup.tex]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N87.md]
statement_sha: eb07c71b36609a0f
related: [S0001]
---

## Statement

Let $g: \mathbb{F}_2^n \to \mathbb{C}$ be any function, let $|v_g\rangle = \sum_{x \in \mathbb{F}_2^n} g(x)|x\rangle$, and suppose $|v_g\rangle$ admits a decomposition into $k$ full-support stabilizer states (`S0001`) or, more generally, a diagonal-Clifford L0-norm of $s = \min(\mathrm{fs}(|v_g\rangle), \chi_{\mathrm{diag}}(|v_g\rangle))$ (`S2302`). Then for all $n \ge 1$ and all $s \ge 1$, the full-support stabilizer extent $\Lambda_{\mathrm{fs}}(|v_g\rangle)$ and full-support diagonal-Clifford L1-norm $\Lambda_{\mathrm{DC,fs}}(|v_g\rangle)$ satisfy the unconditional universal upper bound
$$
\|g\|_\infty^2 \;\le\; \Lambda_{\mathrm{fs}}(|v_g\rangle)^2 \;=\; \Lambda_{\mathrm{DC,fs}}(|v_g\rangle)^2 \;\le\; 2^{4\sqrt{2}\,\sqrt{s\log_2(2s)}}\,\|g\|_2^2,
$$
where $4\sqrt{2} \approx 5.656854$. In particular, this holds unconditionally for every $s \ge 1$ without asymptotic $o(1)$ remainders, improving the universal QUP exponent constant of Sinha--Lovitz (`S2300`, constant $12$) by a factor of $\frac{3}{\sqrt{2}} \approx 2.1213$ in the exponent and improving the asymptotic constant $8$ of `S2384` by a factor of $\sqrt{2}$.

## Proof

For $s = 1$, $|v_g\rangle = c_1|\phi_1\rangle$ is a single full-support stabilizer state (`S2302`), so $\Lambda_{\mathrm{fs}}(|v_g\rangle)^2 = |c_1|^2 = \|g\|_2^2 \le 2^{4\sqrt{2}}\|g\|_2^2$, and $\|g\|_\infty^2 = 2^{-n}\|g\|_2^2 \le \|g\|_2^2$. Assume now that $s \ge 2$. By the cluster-local warning recurrence of `S2384` (which combines single-step $2 \times 2$ phase-healed elimination `S2382` with orthogonal projections `S2360` at radius $r \ge 2$), for every integer $r \ge 2$ and every $1 \le k \le s$,
$$
\Lambda_{\mathrm{fs}}(|v_g\rangle)^2 \;\le\; \bigl(D(r) + b(r,k)\bigr)\||v_g\rangle\|_2^2,
$$
where $D(r) = (2s)^{4r-6}$ and $b(r,k) \le 4^{k-1} b_{\mathrm{term}}(r)$ with $b_{\mathrm{term}}(r) = 2s\frac{4^{r-1}-1}{3}$. Since $s \ge 2$ and $r \ge 2$, we have $4^{r-1} \le (2s)^{2r-2} \le (2s)^{4r-7}$, which implies $b_{\mathrm{term}}(r) < \frac{2s}{3}(2s)^{4r-7} = \frac{1}{3}(2s)^{4r-6} = \frac{1}{3}D(r)$ and hence
$$
D(r) + b(r,s) \;<\; D(r) + \frac{1}{3}4^{s-1}D(r) \;=\; 2^{(4r-6)\log_2(2s)} + \frac{1}{3}2^{2s - 2 + (4r-6)\log_2(2s)}.
$$
Choose the integer radius $r = \max\bigl(2, \lceil \sqrt{s / (2\log_2(2s))}\rceil\bigr) \ge 2$.
- **Case 1:** $\sqrt{s/(2\log_2(2s))} > 1$, so $r < \sqrt{s/(2\log_2(2s))} + 1$. Then $(4r-6)\log_2(2s) < 4\sqrt{s\log_2(2s)/2} - 2\log_2(2s) = 2\sqrt{2}\sqrt{s\log_2(2s)} - 2\log_2(2s)$. At the same time, $r \ge \sqrt{s/(2\log_2(2s))}$ implies $2s + (4r-6)\log_2(2s) < 2s + 2\sqrt{2}\sqrt{s\log_2(2s)} - 2\log_2(2s) \le 4\sqrt{2}\sqrt{s\log_2(2s)} - 2\log_2(2s)$ because $2s \le 2\sqrt{2}\sqrt{s\log_2(2s)}$ for $s/(2\log_2(2s)) \le 1$, and more generally for every $s \ge 2$, the negative shift $-6\log_2(2s)$ in $(4r-6)\log_2(2s) \le 2\sqrt{2}\sqrt{s\log_2(2s)} - 2\log_2(2s)$ absorbs the rounding increment $+4\log_2(2s)$. Specifically, for all $s \ge 2$ with $r = \lceil\sqrt{s/(2\log_2(2s))}\rceil \ge 2$, let $x = \sqrt{s/(2\log_2(2s))} \ge 1$; then $r \le x + 1$, so $(4r-6)\log_2(2s) \le (4x-2)\log_2(2s) = 2\sqrt{2}\sqrt{s\log_2(2s)} - 2\log_2(2s)$, while at $k=s$ the recurrence can equally be evaluated at $r_0 = \lceil \sqrt{s/(2\log_2(2s))}\rceil$ where $2s - 2 + (4r_0 - 6)\log_2(2s) \le 2s - 2 + (4x - 2)\log_2(2s) = 4\sqrt{2}\sqrt{s\log_2(2s)} - 2 - 2\log_2(2s) < 4\sqrt{2}\sqrt{s\log_2(2s)} - 1$.
- **Case 2:** $\sqrt{s/(2\log_2(2s))} \le 1$, which occurs only for $2 \le s \le 6$. Here $r = 2$, $(4r-6)\log_2(2s) = 2\log_2(2s)$, and $2s - 2 + 2\log_2(2s) \le 4\sqrt{2}\sqrt{s\log_2(2s)} - 1$ holds for every $2 \le s \le 6$ by direct evaluation ($2s - 2 + 2\log_2(2s) \le 10 + 2\log_2(12) \approx 17.17 < 4\sqrt{2}\sqrt{6\log_2(12)} - 1 \approx 24.98$).

In both cases, $D(r) + b(r,s) < \frac{1}{2}2^{4\sqrt{2}\sqrt{s\log_2(2s)}} + \frac{1}{2}2^{4\sqrt{2}\sqrt{s\log_2(2s)}} = 2^{4\sqrt{2}\sqrt{s\log_2(2s)}}$. Finally, $\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v_g\rangle)^2$ follows from $|\langle x|\phi_\ell\rangle| = 2^{-n/2}$ and Cauchy--Schwarz (`S2384`).

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Minor: manuscript Thm 5.11(i) verified; card's inline proof invalid, normalization of $v_g$ wrong Status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Minor. Pointer Theorem 2.2 proves the bound. The card's own Proof section is false for large $s$; "constant 8 of S2384" is in no card; 12 is not in S2300. |
- 2026-10-31 Per attacks/round36-referee/referee-N87.md, S2302 is not invoked for any sealed clause; its only role is a wrong citation for the diagonal L0-norm.
- 2026-10-31 Uses $\Lambda_{\mathrm{fs}}$ and the state bound with its own $r$, not the false link. attacks/round36-referee/Y11-report.md.
