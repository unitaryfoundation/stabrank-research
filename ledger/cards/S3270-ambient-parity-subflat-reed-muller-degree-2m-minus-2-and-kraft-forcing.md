---
id: S3270
title: Ambient Parity-Subflat Reed-Muller Degree Bound and Kraft Forcing on Hub Subflats
kind: theorem
status: refuted
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, reed-muller, kraft-inequality, polynomial-method]
uses: [S2940, S3093, S3260, S3267, S3268]
related: [S0622, S2107, S3103]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3630
statement_sha: a47389792b48eac4
---

## Statement

Let $m \ge 3$, let $S \in \binom{H_{\mathrm{deep}}}{m-1}$ be an $(m-1)$-hub tuple with active ambient subflat $F_0 = A_{S,b}$ ($\dim F_0 = d_0$), and let $T_j = S \cup \{l^{(j)}\}$ ($1 \le j \le r$) be $r$ distinct $m$-cell extensions of $S$ with active relative parities $a^{(j)} \in W_{T_j}^{\mathrm{act}}$ restricting to $b$ on $S$. For each $1 \le j \le r$, let $c_j := \mathrm{codim}_{F_0}(F_0 \cap A_{l^{(j)}}) = d_0 - \dim(F_0 \cap A_{l^{(j)}})$ and $c_{\max} := \max_{1 \le j \le r} c_j$.

1. **(Relative $\mathbb{F}_2$-polynomial degree bound on $F_0$):** The restricted ambient relative-phase subflat indicator $\mathbf{1}_{A_{T_j, a^{(j)}}}|_{F_0} : F_0 \to \mathbb{F}_2$ is the product of $c_j$ affine-linear equations cutting out $F_0 \cap A_{l^{(j)}}$ inside $F_0$ and at most one affine-linear relative parity equation $\lambda_{l^{(j)}}(x) - \lambda_{l_1}(x) \equiv a_m^{(j)} \pmod 2$, and therefore has $\mathbb{F}_2$-polynomial degree at most $c_j + 1 \le c_{\max} + 1$ in $\mathrm{RM}_{\mathbb{F}_2}(c_{\max}+1, d_0)$ (and at most $c_j$ when using the reduced-equation subflat $\widetilde{A}_{T_j, a^{(j)}}$ whose $m$-th parity is locked on $F_0 \cap A_{l^{(j)}}$).
2. **(Simultaneous Reed–Muller and Kraft subcriticality outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):** Because the punctured supports $(A_{T_j, a^{(j)}} \cap F_0) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ ($1 \le j \le r$) are pairwise disjoint, if each such punctured support is non-empty, the restricted indicators are linearly independent idempotents on $F_0 \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, forcing both
   $$r \le \sum_{i=0}^{c_{\max}+1} \binom{d_0}{i} \quad (\text{when } F_0 \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset) \quad \text{and} \quad \sum_{j=1}^r 2^{-\mathrm{codim}_{F_0}(A_{T_j,a^{(j)}} \cap F_0)} \le 1 + \frac{|F_0 \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})|}{2^{d_0}}.$$

## Proof Summary

On $F_0 = A_{S,b}$, the $(m-2)$ relative parities inside $S$ are already constant and equal to $b$. Adding $l^{(j)}$ imposes $c_j$ affine equations for $x \in A_{l^{(j)}}$ on $F_0$ plus at most one affine parity equation for $\lambda_{l^{(j)}}(x) - \lambda_{l_1}(x) \bmod 2$, so the product over $\mathbb{F}_2$ has degree $\le c_j + 1$. Pairwise disjointness outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ follows from `S3260(1)`, yielding linear independence and the Kraft bound. See Theorem 6.4 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): Kraft clause fails at multiplicity $>2$: three hyperplanes through one codim-2 core give $3/2>5/4$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-01-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: Kraft clause false at multiplicity $>2$; S3630 pays the excess by multiplicity, and S3629 keeps clause 1 and the Reed-Muller half of clause 2.
