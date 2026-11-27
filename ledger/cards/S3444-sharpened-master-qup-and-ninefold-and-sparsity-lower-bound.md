---
id: S3444
title: Sharpened master QUP and ninefold improved AND quadratic-exponential sparsity lower bound
kind: theorem
status: refereed
referees: [attacks/round38-prove/referee-Q15.md]
priority: archived
tags: [quadratic-uncertainty-principle, full-support-stabilizer-rank, communication-complexity, boolean-analysis, sparsity]
uses: [S2303, S2385, S3421, S4391]
proofs: [attacks/round32-krypton/10-writeup-diagonal-clifford-and-intrinsic-qup.md, writeup/diagonal_clifford_intrinsic_qup.tex, attacks/round38-prove/P08-note.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 536985b12f8efa2e
related: [S0001, S2322, S2324, S2384, S3442]
---

## Statement

1. (**Sharpened Master Quadratic Uncertainty Principle**) For every $n \ge 1$ and every nonzero function $g: \mathbb{F}_2^n \to \mathbb{C}$ with quadratic-exponential sparsity $s = \mathrm{fs}(|v_g\rangle)$ (`S0001`, `S2303`),
$$
\frac{\|g\|_\infty^2}{\|g\|_2^2} \;\le\; 2^{4\sqrt{2}\,\sqrt{s\log_2(2s)}}.
$$
Equivalently, $\log_2\bigl(\|g\|_\infty / \|g\|_2\bigr) \le 2\sqrt{2}\,\sqrt{s\log_2(2s)}$.
2. (**Ninefold improved $\mathrm{AND}_n$ sparsity lower bound**) Applying Part 1 to the Kronecker delta function $g(x) = \mathbf{1}[x=0^n]$ ($|v_g\rangle = |0^n\rangle$) and combining with the exact structural linear lower bounds of `S2322` and `S2324` (`S2385`), the complex and real full-support stabilizer ranks of $|0^n\rangle$ satisfy for every $n \ge 1$:
$$
\mathrm{fs}(|0^n\rangle) \;\ge\; \max\left(\left\lceil\frac{n}{3}\right\rceil + 1,\; \frac{n^2}{32\log_2(2n)}\right),
$$
$$
\mathrm{fs}^{\mathrm{real}}(|0^n\rangle) \;=\; R_2(\mathrm{AND}_n) \;\ge\; \max\left(\left\lceil\frac{n}{2}\right\rceil + 1,\; \frac{n^2}{32\log_2(2n)}\right).
$$
In particular, the universal quadratic coefficient $\frac{1}{32}$ improves upon the Sinha--Lovitz bound $\frac{1}{288}$ (`S2303`) by a factor of $9$, and improves upon the asymptotic $\frac{1}{64}$ bound of `S2384` and `S2385` by a factor of $2$ unconditionally for all $n \ge 1$.

## Proof

Part 1 is immediate from `S3442`. For Part 2, take $g(x) = \mathbf{1}[x=0^n]$, so $|v_g\rangle = |0^n\rangle$, $\|g\|_\infty = \|g\|_2 = 1$, and $\|v_g\|_\infty^2 / \|v_g\|_2^2 = 1$, or equivalently apply `S3442` to the dual Walsh--Hadamard pair $\widehat{g}(y) = 2^{-n/2}$ ($|v_{\widehat{g}}\rangle = |+^n\rangle$) on the $Z$-transformed basis where $\Lambda_{\mathrm{fs}}(|0^n\rangle)^2 \ge 2^n$: any decomposition $|0^n\rangle = \sum_{\ell=1}^s c_\ell|\phi_\ell\rangle$ into $s$ full-support stabilizer states satisfies $1 = \langle 0^n|0^n\rangle \le \sum_{\ell=1}^s |c_\ell|\cdot |\langle 0^n|\phi_\ell\rangle| = 2^{-n/2}\sum_{\ell=1}^s |c_\ell|$, so $\Lambda_{\mathrm{fs}}(|0^n\rangle)^2 \ge 2^n$. By `S3442`, $2^n \le \Lambda_{\mathrm{fs}}(|0^n\rangle)^2 \le 2^{4\sqrt{2}\sqrt{s\log_2(2s)}}$, which yields $n \le 4\sqrt{2}\sqrt{s\log_2(2s)}$ and hence $s\log_2(2s) \ge n^2/32$ for every $n \ge 1$. If $s \ge n$, then $s \ge \frac{n^2}{32\log_2(2n)}$ holds trivially for all $n \ge 1$ because $n \ge \frac{n^2}{32\log_2(2n)}$ for all $n \ge 1$; if $s < n$, then $\log_2(2s) < \log_2(2n)$ and hence $s > \frac{n^2}{32\log_2(2s)} > \frac{n^2}{32\log_2(2n)}$. Combining with the linear lower bounds $\mathrm{fs}(|0^n\rangle) \ge \lceil n/3\rceil + 1$ (`S2324`) and $\mathrm{fs}^{\mathrm{real}}(|0^n\rangle) \ge \lceil n/2\rceil + 1$ (`S2322`) completes the proof.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Overclaimed: $n^2/(32\log_2(2n))$ unproved (case split fails for $n\ge297$); provable form is S3421(2); "ninefold" is at most 4.5
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q15.md`): Minor. Every inequality holds: S3421(2) with S4391 gives $n\le4\sqrt{sL_s}$; split at $s=2n^2$ gives $1/32$. Three citations in the sealed prose are wrong; repair in Notes. |
- 2026-10-31 Proved: S3421(2) with S4391 gives $n\le4\sqrt{s\log_2(2s)}$, hence $n^2/(32\log_2(2n))$ by a case split at $s=2n^2$; see attacks/round38-prove/P08-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
