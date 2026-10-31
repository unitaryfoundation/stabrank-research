---
id: S2385
aliases: [S2385]
kind: theorem
title: Four-regime master quadratic uncertainty principle and full-support rank of point indicators
status: proved
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S4271]
assumes: []
concludes: []
related: [S1482, S1485, S1700, S1702]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md, attacks/round36-referee/referee-N79.md]
referees: []
superseded_by:
tags: [qup2, quadratic-uncertainty, sigma-bias, chevalley-warning, and-lower-bound, round31]
statement_sha: b93add5695bf12f7
---

## Statement

Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a nonzero linear combination of $s \ge 1$ quadratic phases on $\mathbb{F}_2^n$, with relation parameters $(d, \ell', \ell, \Sigma)$ as in `writeup/qup2.tex` Eq. (2) and pairwise overlap bias $\Sigma_{\mathrm{pair}} := \max_{1 \le j \le s} \sum_{k \ne j} |\langle \phi_j, \phi_k \rangle|$. Then for every $x_0 \in \mathbb{F}_2^n$, $|g(x_0)|^2 \le L^*(g) \mathbb{E}_x |g(x)|^2$ and $\Pr_x[g(x) \ne 0] \ge 1/L^*(g)$, where
$$L^*(g) := \min\!\left( \begin{cases} \frac{s}{1 - \min(\Sigma, \Sigma_{\mathrm{pair}})} & \text{if } \min(\Sigma, \Sigma_{\mathrm{pair}}) < 1 \\ \infty & \text{otherwise} \end{cases},\ 2^{2d + \ell'},\ \min_{2 \le r \le s} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3},\ \frac{4^s - 1}{3} \right).$$
Consequently, the full-support stabilizer rank $\operatorname{fs}(|0^n\rangle)$ and real full-support rank $\operatorname{fs}^{\mathrm{real}}(|0^n\rangle) = R_2(\mathrm{AND}_n)$ satisfy for all $n \ge 1$:
$$\max\!\left( \frac{n}{3} + 1,\ \frac{n^2}{144\log_2(2n)} \right) \le \operatorname{fs}(|0^n\rangle) \le 2^{\lceil n/2 \rceil}, \qquad \max\!\left( \frac{n}{2} + 1,\ \frac{n^2}{144\log_2(2n)} \right) \le \operatorname{fs}^{\mathrm{real}}(|0^n\rangle) \le 2^{\lceil n/2 \rceil}.$$

## Description

Unifies `writeup/qup2.tex` (Theorem 2.1 and Corollary 3.1) with the $n$-qubit full-support clustering bound [[S2382]] and [[S2384]]:
- In the dispersed regime ($\Sigma \le 1/2$ or $\Sigma_{\mathrm{pair}} \le 1/2$), $L^*(g) \le 2s$ gives linear leverage.
- In the low-complexity regime (small $s$ or small $2d + \ell'$), the Chevalley-Warning fibre bound $2^{2d + \ell'} \le 2^{3(s-1)}$ (resp. $2^{2(s-1)}$ for real phases) dominates (beating $2^{12\sqrt{s\log_2(2s)}}$ for all $s \le 830$).
- In the large-$s$ asymptotic regime, the clustering bound $\min_r (2s)^{4r}(4^{\lfloor s/r \rfloor+1}-1)/3 \le 2^{12\sqrt{s\log_2(2s)}}$ dominates and upgrades the lower bound on $\operatorname{fs}(|0^n\rangle)$ and $R_2(\mathrm{AND}_n)$ from linear in $n$ to $\Omega(n^2/\log n)$.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 3.2 (Theorem 3.2) and `writeup/qup2.tex` Theorem 2.1.

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Gap. Route's "$s\ge n$ trivially" is false for large $n$ ($n=2000$); $12\sqrt{\cdot}$ reaches only the 288 constant of S2303. Sealed 144 needs the sharper estimate repaired in Notes. All $L^*$ clauses correct. |
- 2026-10-31 Per attacks/round36-referee/referee-N79.md, S2384 is never invoked by the sealed text, since the route's item 3 is not in the sealed $L^*$.
- 2026-10-31 Uses clauses kept in S4271; the constant 144 needs the repair in attacks/round36-referee/referee-N79.md, and the sealed text holds with it. attacks/round36-referee/Y11-report.md.
