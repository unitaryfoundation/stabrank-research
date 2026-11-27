---
id: S3519
title: Exact crossover analysis of the Walsh-domain full-support Dicke pipeline
kind: proposition
status: deprecated
referees: []
priority: high
tags: [Dicke, stabilizer-rank, walsh-hadamard, 2-adic, full-support, synthesis]
uses: [S0420, S3502, S3505, S3506, S3508, S3510, S3513, S3515, S3518, S4202, S4260, S4284]
related: [S2107, S2545, S0001, S4202]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4202
statement_sha: 24e35b6b6a0137b6
---

## Statement

In the Simultaneous Full-Support Reduction $F_{B,k} = \sum_{j=1}^{M'} \tilde{c}_j \hat{\tau}_j$ ($M' \le 2M - 1$ for $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, or $M' \le 3M - 1$ with $F_{B,k} \in \mathbb{Z}^{2^n}$ for $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ by `S3501`):
1. (Permanent Removal of Multi-Flat Exponent $L$): On $\mathbb{F}_2^n$ and hereditarily on every $d$-dimensional affine subflat $W \subseteq \mathbb{F}_2^n$ (`S3512`), the number of support flats is $L = 1$ and the support codimension is $t = 0$, reducing the `S0420` clearing depth from $\min(m^L, (L+1)m\log_2 m)$ to the single-flat bound $D_{\mathrm{fs}}(M') \le M'\log_2 M'$ unconditionally (and $2\lceil\log_2 M'\rceil$ under `S2107`).
2. (Single-Point vs Full-Fibre $\Pi_S^{(-)}$ Regime): At the single point $z = 0$, the discrete derivative $\Delta_S = (-2)^k \Pi_S^{(-)}$ multiplies the unit slice phase $i^{q_B(\mathbf{1}_S)}$ by $(-2)^k$ ($v_\varpi = 2k$, `S3502`), which lies above the unit donor valuation $2k - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S}) \le 2k$ (`S3506`), allowing pairwise ultrametric cancellation (`S3515`). By contrast, retaining the normalized projector $\Pi_S^{(-)} F_{B,k}(0, z_{\bar{S}}) = i^{q_B(\mathbf{1}_S)}$ across all $z_{\bar{S}} \in \mathbb{F}_2^{\bar{S}}$ (`S3504`, `S3518`) preserves unit $\varpi$-adic valuation $v_\varpi = 0$ at every point of $\mathbb{F}_2^{\bar{S}}$ while enforcing the simultaneous covering inequality $\sum_{j : A_{j,S} \ne \emptyset} 2^{-(\mathrm{rk}(M^{(j)}_{S,[n]}) - \mathrm{rk}(M^{(j)}_{S,S}))} \ge 1$ and shift-annihilation $(I - \tau_w)\Pi_S^{(-)} F_{B,k} \equiv 0$ across all $\binom{n}{k}$ subsets $S$.

## Proof

Combines `S3501`, `S3502`, `S3504`, `S3505`, `S3506`, `S3512`, `S3515`, and `S3518`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): verdict Minor: narrative compound card; S0420 credited with a bound it lacks; S2107 clause
- 2026-10-30 Round 36: re-pointed to S4202; clause 1's bound holds as S4202 clause 2 for $a_{\max}$, clause 3 for independent terms. Status stays stated. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Only the count $M'\le2M-1$ for a nonzero target; status stays stated; see attacks/round36-referee/Y10-report.md.
- 2026-10-31 Round 36: $M'\le3M-1$ and integrality are S3501(3) for a decomposition of $D^n_k$, the hypothesis now sealed; re-pointed to S4284; stays stated; attacks/round36-referee/Y12-report.md.
- 2026-10-31 Clause 1 credits S0420 with a bound it lacks, $D_{\mathrm{fs}}$ is undefined, depth is unbounded without independence; core S4202; clause 2 is S3502, S3504, S3506, S3515, S3518; see attacks/round38-prove/P08-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q15.md` confirmed the rejection of the sealed text.
