---
id: S3514
title: Singleton syndrome-fibre unit identity on k-subsets in the Walsh Dicke decomposition
kind: proposition
status: deprecated
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
priority: high
tags: [dicke, walsh-hadamard, 2-adic, multilinear-polynomial, full-support]
uses: [S3502, S3504, S3506]
related: [S0420, S2323, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4285
statement_sha: 82001f871ca997b6
---

## Statement

Let $\alpha F_{B,k}(z) = \sum_{j=1}^{M'} \beta_j \hat{\tau}_j(z)$ be any cleared $\mathbb{Z}[i]$-linear full-support decomposition on $\mathbb{F}_2^n$ ($\alpha, \beta_j \in \mathbb{Z}[i]$, $\min_j v_\varpi(\beta_j) = 0$, $\hat{\tau}_j(z) = i^{\phi_j(z)}$ with bilinear form $M^{(j)} \in \mathrm{Sym}_n(\mathbb{F}_2)$). Then for every $k$-subset $S \in \binom{[n]}{k}$ and every $z_{\bar{S}} \in \mathbb{F}_2^{\bar{S}}$:
1. Applying the projector $\Pi_S^{(-)}$ (`S3504`, or equivalently `S3513` with $G = E_S$ and $y = \mathbf{1}_S$) isolates the singleton Dicke slice $\{x \in \Lambda_k : x_S = \mathbf{1}_S\} = \{\mathbf{1}_S\}$:
   $$
   \alpha \, i^{q_B(\mathbf{1}_S)} (-1)^{z_S \cdot \mathbf{1}_S} = \sum_{j=1}^{M'} \beta_j \big(\Pi_S^{(-)} \hat{\tau}_j\big)(z).
   $$
2. Multiplying by $(-2)^k = i^{2k} \varpi^{2k}$ at $z = 0$ yields the exact $\mathbb{Z}[i]$-integer equation:
   $$
   \alpha \, (-2)^k i^{q_B(\mathbf{1}_S)} = \sum_{j=1}^{M'} \beta_j \big([z^S] \hat{\tau}_j\big),
   $$
   where the left-hand side has exact $\varpi$-adic valuation $v_\varpi(\alpha) + 2k$ and each non-zero summand on the right-hand side has exact $\varpi$-adic valuation $v_\varpi(\beta_j) + 2k - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S})$.

## Proof

Combine `S3504` Claim 2 ($(\Pi_S^{(-)} F_{B,k})(z) = i^{q_B(\mathbf{1}_S)} (-1)^{z_S \cdot \mathbf{1}_S}$) and `S3502` Claim 2 ($[z^S] F_{B,k} = (-2)^k i^{q_B(\mathbf{1}_S)}$) with `S3506` ($v_\varpi([z^S] \hat{\tau}_j) = 2k - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S})$ whenever $[z^S] \hat{\tau}_j \ne 0$).

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: combination of S3504(2), S3502(2), S3506(2)
- 2026-10-29 spurious `uses` entries removed: S3513 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N110.md`): Minor. Both displays and both valuations hold. The parenthetical $(-2)^k=i^{2k}\varpi^{2k}$ is false unless $4\mid k$ ($k=1$: $-2\ne-2i$); the true identity is $(-2)^k=i^k\varpi^{2k}$. Nothing depends on it. |
- 2026-10-31 Round 36: N110 Minor, literal no: $(-2)^k=i^{2k}\varpi^{2k}$ is false; $i^k\varpi^{2k}$ in S4285, rest unchanged; attacks/round36-referee/referee-N110.md, attacks/round36-referee/Y12-report.md.
