---
id: S3530
slug: cylinder-support-confinement-k-ancilla-lifts-full-walsh-support-preservation
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "walsh-hadamard", "cylinder-support", "ancilla-lifts", "S1322"]
uses: [S2180, S2280, S2282]
title: Cylinder support confinement of k-ancilla lifts under full Walsh support preservation
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3727
statement_sha: 3700caa708966d00
related: [S1322, S1546]
---

# S3530: Cylinder support confinement of k-ancilla lifts under full Walsh support preservation

## Statement
Let $\tilde{s}_l$ be a stabilizer state on $\mathbb{F}_2^n \times \mathbb{F}_2^k$ with $\varphi$-twisted Walsh–Hadamard slices $s'_l(x, z) = \sum_{y \in \mathbb{F}_2^k} \varphi(y)(-1)^{z \cdot y}\tilde{s}_l(x, y)$ ($\varphi \in \mu_4^{2^k}$), active frequency flat $U_l \subseteq \mathbb{F}_2^k$ ($\dim U_l = k - d_l$), and shifted support flat $A_{l, z} = \mathrm{supp}(s'_l(\cdot, z)) = A_l + a_l(z)$ for $z \in U_l$.
1. **(Cylinder Support Containment):** If $a_l(z) = 0$ for all $z \in U_l$ (so $\mathrm{supp}(s'_l(\cdot, z)) = A_l$ for all $z \in U_l$ and $s'_l(\cdot, z) \equiv 0$ for $z \notin U_l$), then by inverse Walsh–Hadamard inversion
   $$\tilde{s}_l(x, y) = \frac{\overline{\varphi(y)}}{2^k} \sum_{z \in \mathbb{F}_2^k} (-1)^{z \cdot y} s'_l(x, z),$$
   the support of $\tilde{s}_l$ in $\mathbb{F}_2^{n+k}$ is strictly confined to the cylinder $\widetilde{A}_l := A_l \times \mathbb{F}_2^k$.
2. **(Vertical Fiber Structure and Linear Phase-Support Duality):** For each $x \in A_l$, the vertical ancilla support $F_l(x) := \mathrm{supp}(\tilde{s}_l(x, \cdot)) \subseteq \mathbb{F}_2^k$ is an affine coset of $U_l^\perp$ of cardinality $2^{d_l}$ given by $F_l(x) = y_{l,0} + M_l x + U_l^\perp$, where $M_l : W_l \to \mathbb{F}_2^k / U_l^\perp$ is the transpose of the linear $x$-$y$ phase-coupling map $z \mapsto h_l(z) - h_l(0)$ in $s'_l(x, z) = 2^{d_l} \omega_{l, z} (-1)^{h_l(z) \cdot x} s_l(x)$. In particular, when $U_l = \mathbb{F}_2^k$ ($d_l = 0$), $F_l(x) = \{y_{l,0} + M_l x\}$ is a **single point** for every $x \in A_l$.

## Proof Summary
By character orthogonality on $\mathbb{F}_2^k$ and $|\varphi(y)| = 1$, $\tilde{s}_l(x, y) = 2^{-k}\overline{\varphi(y)}\sum_{z \in U_l} (-1)^{z \cdot y} s'_l(x, z)$, which vanishes whenever $x \notin A_l$. Substituting $s'_l(x, z) = 2^{d_l}\omega_{l,0}(-1)^{z \cdot y_{l,0} + (M_l^\top z) \cdot x} s_l(x)$ and summing over $z \in U_l$ projects onto the coset $y - (y_{l,0} + M_l x) \in U_l^\perp$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.1.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): (2) false for quadratic ancilla phases ($\tilde s=s(x)(-1)^{y_1y_2}$); contradicts S2180's referee note

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: clause 1 true (S3727); clause 2 false, $U=\mathbb F_2^k$ means $h=d$, not $d=0$ (S3728).
