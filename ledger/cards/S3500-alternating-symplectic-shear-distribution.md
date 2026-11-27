---
id: S3500
title: Alternating symplectic shear distribution on F2^n for pure-CZ diagonal Cliffords
kind: lemma
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [Dicke, Clifford, stabilizer-rank, walsh-hadamard, symplectic]
uses: []
related: [S2321, S2545, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: a7497a373f640423
---

## Statement

Let $n \ge 2$ and let $\mathrm{Alt}_n(\mathbb{F}_2) := \{B \in \mathrm{Sym}_n(\mathbb{F}_2) : B_{jj} = 0 \text{ for all } j \in [n]\}$ be the $\binom{n}{2}$-dimensional $\mathbb{F}_2$-vector space of zero-diagonal symmetric binary matrices, corresponding to pure-$CZ$ diagonal Clifford unitaries $D_B = \prod_{1 \le j < l \le n} CZ_{jl}^{B_{jl}}$. For any non-zero vector $a \in \mathbb{F}_2^n \setminus \{0\}$, the $\mathbb{F}_2$-linear map $L_a : \mathrm{Alt}_n(\mathbb{F}_2) \to \mathbb{F}_2^n$ given by $L_a(B) = B a$ has image
$$
\mathrm{im}(L_a) = a^\perp := \{b \in \mathbb{F}_2^n : a \cdot b = 0\}.
$$
Consequently, for $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$ and any $b \in \mathbb{F}_2^n$,
$$
\Pr_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[B a = b\big] = 2^{-(n-1)} \mathbf{1}[a \cdot b = 0].
$$

## Proof

For any $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ and $a \in \mathbb{F}_2^n$, $a \cdot (B a) = \sum_{j=1}^n B_{jj} a_j^2 + 2 \sum_{j < l} B_{jl} a_j a_l \equiv 0 \pmod 2$ since $B_{jj} = 0$, so $\mathrm{im}(L_a) \subseteq a^\perp$. Conversely, pick $j_0 \in [n]$ with $a_{j_0} = 1$; for each $l \in [n] \setminus \{j_0\}$, the elementary alternating matrix $E^{(j_0,l)} \in \mathrm{Alt}_n(\mathbb{F}_2)$ satisfies $E^{(j_0,l)} a = e_l + a_l e_{j_0}$. These $n - 1$ linearly independent vectors span the $(n-1)$-dimensional hyperplane $a^\perp$, so $L_a : \mathrm{Alt}_n(\mathbb{F}_2) \to a^\perp$ is a surjective $\mathbb{F}_2$-linear map and every fibre in $a^\perp$ has equal size $2^{\binom{n}{2} - (n-1)}$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: $\mathrm{im}(L_a)=a^\perp$ and $2^{-(n-1)}$ law re-derived
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Correct. $a\cdot Ba=0$ on Alt; $E^{(j_0,l)}a=e_l+a_le_{j_0}$ gives $n-1$ independent vectors in $a^\perp$; fibres of a surjective linear map are equal. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
