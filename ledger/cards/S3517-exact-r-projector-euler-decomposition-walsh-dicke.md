---
id: S3517
title: Exact r-projector Euler decomposition of the Walsh-Dicke polynomial F_{B,k}
kind: proposition
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
priority: archived
tags: [Dicke, walsh-hadamard, Clifford, subcube-difference]
uses: [S3504]
related: [S2323, S3502, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 47b3a41db74fe79a
---

## Statement

For any $n \ge 1$, $0 \le r \le k \le n$, and $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, the commuting Pauli-$X$ projectors $\Pi_J^{(-)} = \prod_{j \in J} \frac{I - X_j}{2}$ ($J \in \binom{[n]}{r}$) satisfy the exact reconstruction identity on $\mathbb{F}_2^n$:
$$
\sum_{J \in \binom{[n]}{r}} \big(\Pi_J^{(-)} F_{B,k}\big)(z) = \binom{k}{r} F_{B,k}(z) \qquad \forall z \in \mathbb{F}_2^n.
$$
In particular, at $r = k$, the unweighted sum of the $\binom{n}{k}$ rank-$1$ Pauli-$Z$ characters $\big(\Pi_S^{(-)} F_{B,k}\big)(z) = i^{q_B(\mathbf{1}_S)} (-1)^{z_S \cdot \mathbf{1}_S}$ equals $F_{B,k}(z)$ identically.

## Proof

Under $H_u^{\otimes n}$, $\Pi_J^{(-)}$ conjugates to the diagonal computational-basis projector $\widehat{\Pi}_J^{(-)} = \prod_{j \in J} \frac{I - Z_j}{2}$, which acts on $|x\rangle$ by $\mathbf{1}[J \subseteq \mathrm{supp}(x)]$. Since every $x \in \Lambda_k$ has $|\mathrm{supp}(x)| = k$, it contains exactly $\binom{k}{r}$ subsets $J \in \binom{[n]}{r}$, so $\sum_{J \in \binom{[n]}{r}} \widehat{\Pi}_J^{(-)}$ acts as $\binom{k}{r} I$ on $\mathbb{C}^{\Lambda_k}$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: conjugation and $\binom kr$ count verified
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
