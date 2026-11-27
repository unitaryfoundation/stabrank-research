---
id: S3513
title: Dual syndrome-fibre Dicke decomposition and depth-loss reduction from n to d
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N110.md]
priority: archived
tags: [Dicke, walsh-hadamard, 2-adic, syndrome-fibre, subflat-restriction]
uses: [S4202, S3505, S4260]
related: [S2107, S2545, S0001, S0004, S0100]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 3bfa840b1d7b23c5
---

## Statement

Let $G \in \mathbb{F}_2^{n \times d}$ have rank $d$ ($1 \le d \le n$), $z_0 \in \mathbb{F}_2^n$, and $W = z_0 + \mathrm{col}(G) \subseteq \mathbb{F}_2^n$. For each syndrome $y \in \mathbb{F}_2^d$, define the $d$-dimensional inverse Walsh transform of $F_{B,k}|_W$:
$$
\Phi_{B,k,G,z_0}(y) := 2^{-d} \sum_{u \in \mathbb{F}_2^d} (-1)^{y \cdot u} F_{B,k}(z_0 \oplus G u).
$$
Then:
1. For every $y \in \mathbb{F}_2^d$, $\Phi_{B,k,G,z_0}(y) = \sum_{x \in \Lambda_k : G^T x = y} i^{q_B(x)} (-1)^{z_0 \cdot x} \in \mathbb{Z}[i]$ is the exact Gaussian-integer phase sum over the syndrome fibre $\{x \in \Lambda_k : G^T x = y\}$.
2. Under the Simultaneous Full-Support Reduction (`S2323`, `S3512`), $\Phi_{B,k,G,z_0}$ is a linear combination of at most $M' \le 2M - 1$ computational-basis stabilizer states $\hat{\sigma}_{j,W}(y) := 2^{-d} \sum_{u \in \mathbb{F}_2^d} (-1)^{y \cdot u} \hat{\tau}_{j,W}(u)$ on $\mathbb{F}_2^d$.
3. Each $\hat{\sigma}_{j,W}$ is supported on an affine flat in $\mathbb{F}_2^d$ of dimension $\rho_{j,W} := \mathrm{rk}_{\mathbb{F}_2}(G^T M^{(j)} G) \le d$ where its values lie in $\varpi^{-\rho_{j,W}} \mu_8$, so inverting the Walsh transform on $W$ loses at most $\rho_{j,W} \le d$ levels of $\varpi$-adic valuation (instead of $n$ levels on $\mathbb{F}_2^n$).

## Proof

Substitute $F_{B,k}(z_0 \oplus G u) = \sum_{x \in \Lambda_k} i^{q_B(x)} (-1)^{z_0 \cdot x + u \cdot (G^T x)}$ and average against $(-1)^{y \cdot u}$ over $u \in \mathbb{F}_2^d$ to obtain Claim 1. Claim 2 and Claim 3 follow by applying $2^{-d} H_u^{\otimes d}$ to the hereditary full-support restriction on $W$ (`S3512`) and evaluating the $\mathbb{Z}_4$-Gauss sum of rank $\rho_{j,W} = \mathrm{rk}_{\mathbb{F}_2}(G^T M^{(j)} G) \le d$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: fibre identity and Walsh inversion exact for every $B$, $G$
- 2026-10-30 Round 36: sealed text uses only clause 1 of S3512 and the level-$n$ relation restricted to $W$; no depth bound is sealed, so it stands. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N110.md`): Correct. Clause 1 is character orthogonality. Restriction (S4202 clause 1) plus the Gauss sum give support $\nu\oplus\mathrm{col}(G^TMG)$, modulus $2^{-\rho/2}$; the norm argument gives values in $\varpi^{-\rho}\mu_4$. |
- 2026-10-31 Per attacks/round36-referee/referee-N110.md, the Gauss evaluation of clause 3 is route Theorem 3.2 with $J=[d]$, and the depth bound using S0420 is not sealed.
- 2026-10-31 Names the reduction of a nonzero target; referee N110 kept this edge; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
