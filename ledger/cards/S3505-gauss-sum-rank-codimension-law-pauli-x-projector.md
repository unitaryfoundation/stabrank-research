---
id: S3505
title: Gauss-sum rank-codimension law for Pauli-X projectors on full-support quadratic phases
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: high
tags: [stabilizer-rank, quadratic-phase, gauss-sum, walsh-hadamard, full-support]
uses: []
related: [S1481, S2323, S0001, S0004, S0100]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 8623b610468352c4
---

## Statement

Let $\hat{\tau}(z) = \kappa i^{\phi(z)}$ be a full-support quadratic-phase state on $\mathbb{F}_2^n$ with $\phi(z \oplus u) \equiv \phi(z) + \phi(u) + 2 z^T M u \pmod 4$ for $M \in \mathrm{Sym}_n(\mathbb{F}_2)$. For any $J \subseteq [n]$ of size $|J| = r$, define the principal-minor rank $\rho_J := \mathrm{rk}_{\mathbb{F}_2}(M_{J,J})$ and the row-block rank $R_J := \mathrm{rk}_{\mathbb{F}_2}(M_{J,[n]})$. Then under the normalized projector $\Pi_J^{(-)} = \prod_{j \in J} \frac{I - X_j}{2}$:
1. On $K_J := \ker(M_{J,J}) \le \mathbb{F}_2^J$, $\phi(v) \equiv 2 \nu_J \cdot v \pmod 4$ is linear, and $(\Pi_J^{(-)} \hat{\tau})(z) \ne 0$ if and only if $M_{J,\bar{J}} z_{\bar{J}} \oplus \mathbf{1}_J \oplus \nu_J \in \mathrm{col}(M_{J,J})$.
2. Either this affine system is inconsistent (so $\Pi_J^{(-)} \hat{\tau} \equiv 0$), or its solution set is $\mathbb{F}_2^J \times A_J$ where $A_J \subseteq \mathbb{F}_2^{\bar{J}}$ is an affine flat of codimension
   $$
   t_J := \mathrm{codim}_{\mathbb{F}_2^{\bar{J}}}(A_J) = \mathrm{rk}_{\mathbb{F}_2}(M_{J,[n]}) - \mathrm{rk}_{\mathbb{F}_2}(M_{J,J}) = R_J - \rho_J,
   $$
   satisfying the exact conservation law
   $$
   \rho_J + t_J = \mathrm{rk}_{\mathbb{F}_2}(M_{J,[n]}) \le |J| = r.
   $$
3. On $\mathbb{F}_2^J \times A_J$, $\Pi_J^{(-)} \hat{\tau}$ is a single stabilizer state with constant amplitude modulus $|\kappa| \cdot 2^{-\rho_J / 2}$ and phase in $\kappa \mu_8$.

## Proof

Decompose $\mathbb{F}_2^J = K_J \oplus W_J$ with $\dim W_J = \rho_J$. The average $2^{-r} \sum_{u \in \mathbb{F}_2^J} i^{\phi(u) + 2(M_{J,[n]} z \oplus \mathbf{1}_J) \cdot u}$ factors into the $K_J$-average $\mathbf{1}[M_{J,\bar{J}} z_{\bar{J}} \oplus \mathbf{1}_J \oplus \nu_J \in K_J^\perp = \mathrm{col}(M_{J,J})]$ (cutting out a flat $A_J \subseteq \mathbb{F}_2^{\bar{J}}$ of codimension $R_J - \rho_J$) times a non-degenerate rank-$\rho_J$ $\mathbb{Z}_4$-Gauss sum on $W_J$ of modulus $2^{-\rho_J/2}$. Verified in `scripts/r32_13_walsh_dicke_check.py` (Test 4).

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: factorisation, codimension $t_J=R_J-\rho_J$, Gauss-sum modulus verified
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Correct. Factorisation over $K_J\oplus W_J$, indicator on $K_J^\perp=\mathrm{col}(M_{J,J})$, Gauss modulus $2^{\rho_J/2}$ and phase in $\mu_8$ all rechecked; codimension is the rank of $M_{J,\bar J}$ modulo $\mathrm{col}(M_{J,J})
