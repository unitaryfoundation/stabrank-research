---
id: S3512
title: Hereditary subflat full-support restriction theorem and single-flat depth preservation
kind: theorem
status: deprecated
priority: high
tags: [dicke, stabilizer-rank, full-support, 2-adic, subflat-restriction]
uses: [S0420, S2323]
related: [S2107, S2545, S0001, S0004, S4202]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4202
statement_sha: dfd96889ac3328f8
---

## Statement

Let $F_{B,k}(z) = \sum_{j=1}^{M'} \tilde{c}_j \hat{\tau}_j(z)$ ($M' \le 2M - 1$) be a Simultaneous Full-Support Reduction (`S2323`) on $\mathbb{F}_2^n$, where each $\hat{\tau}_j(z) = i^{\phi_j(z)}$ is an unnormalized full-support quadratic-phase state on $\mathbb{F}_2^n$ with bilinear form $M^{(j)} \in \mathrm{Sym}_n(\mathbb{F}_2)$. Then for any $d$-dimensional affine subspace $W = z_0 + \mathrm{col}(G) \subseteq \mathbb{F}_2^n$ ($0 \le d \le n$, $G \in \mathbb{F}_2^{n \times d}$ of rank $d$), parameterized by $u \in \mathbb{F}_2^d$ via $z(u) = z_0 \oplus G u$:
1. Every restricted state $\hat{\tau}_{j,W}(u) := \hat{\tau}_j(z_0 \oplus G u)$ is a single **full-support** unnormalized quadratic-phase stabilizer state on $\mathbb{F}_2^d$ ($|\hat{\tau}_{j,W}(u)| = 1$ for all $u \in \mathbb{F}_2^d$) with bilinear form $M^{(j)}_W = G^T M^{(j)} G \in \mathrm{Sym}_d(\mathbb{F}_2)$.
2. Consequently, on every affine subflat $W \subseteq \mathbb{F}_2^n$ of any dimension $d$, the restricted decomposition has $L = 1$ support flat ($W$ itself), zero support-codimension disparity, and cleared $\mathbb{Z}[i]$-relation $\alpha_W F_{B,k}|_W = \sum_{j=1}^{M'} \beta_{j,W} \hat{\tau}_{j,W}$ ($\min_j v_\varpi(\beta_{j,W}) = 0$) satisfying the single-flat `S0420` depth bound $v_\varpi(\alpha_W) \le M'\log_2 M' \le (2M-1)\log_2(2M-1)$ unconditionally (and $2\lceil\log_2 M'\rceil$ under `S2107`).

## Proof

Because $|\hat{\tau}_j(z)| = 1$ everywhere on $\mathbb{F}_2^n$, its restriction to $z_0 \oplus G u$ has $|\hat{\tau}_{j,W}(u)| = 1$ everywhere on $\mathbb{F}_2^d$ and quadratic phase $\phi_j(z_0 \oplus G u) \pmod 4$ with bilinear form $G^T M^{(j)} G$. Applying `S0420` with $L = 1$ on $\mathbb{F}_2^d$ yields Claim 2.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): verdict Minor: claim 2 must read "there exists a cleared relation"; conditional "under S2107" clause inside a proved Statement Status unchanged.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Overclaimed. S0420 is applied on $\mathbb F_2^d$, where restricted phases can be dependent; independence is unstated. Repair works on $\mathbb F_2^n$ only. S2107 bounds $a_{\max}$, not the depth of a fixed basis. |
- 2026-10-30 Round 36: Overclaimed (attacks/round36-referee/referee-N45.md): S0420 does not apply to restricted phases, which can be dependent. Clause 1 stands; S4202 gives the true bounds. See attacks/round36-referee/Y4-report.md.
