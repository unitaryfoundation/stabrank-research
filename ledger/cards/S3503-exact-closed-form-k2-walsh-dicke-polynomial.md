---
id: S3503
title: Exact closed-form graphical polynomial and mod-8 universality of F_{B,2}
kind: proposition
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
priority: archived
tags: [Dicke, k2, walsh-hadamard, 2-adic, graph-theory]
uses: [S3502]
related: [S2301, S2323, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: c529ee4a560d28be
---

## Statement

For $k = 2$ and any $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ viewed as the adjacency matrix of a graph $G_B = ([n], E_B)$ with vertex degrees $d_j(B) := \sum_{l \ne j} B_{jl}$, the Walsh-domain Dicke polynomial $F_{B,2}(z) \in \mathbb{Z}$ is given by the exact closed-form quadratic polynomial over $\mathbb{Z}$:
$$
F_{B,2}(z) = \Big(\binom{n}{2} - 2|E_B|\Big) - 2 \sum_{j=1}^n \big(n - 1 - 2 d_j(B)\big) z_j + 4 \sum_{1 \le j < l \le n} (1 - 2 B_{jl}) z_j z_l.
$$
Consequently:
1. Modulo $8$, the degree-$2$ dependence on $B$ vanishes ($4(1 - 2B_{jl}) \equiv 4 \pmod 8$), so $F_{B,2}(z) \equiv \binom{n}{2} - 2|E_B| - 2 \sum_{j=1}^n (n - 1 - 2 d_j(B)) z_j + 4 \binom{|z|}{2} \pmod 8$.
2. Modulo $4$, $F_{B,2}(z) \equiv \binom{n}{2} - 2|E_B| - 2(n-1)|z| \pmod 4$, which for every odd $n$ is constant modulo $4$ across all $z \in \mathbb{F}_2^n$.

## Proof

Specialize `S3502` to $k = 2$ with $i^{q_B(e_j + e_l)} = (-1)^{B_{jl}} = 1 - 2 B_{jl}$: $C_{B,\emptyset} = \binom{n}{2} - 2|E_B|$, $C_{B,\{j\}} = n - 1 - 2 d_j(B)$, and $C_{B,\{j,l\}} = 1 - 2 B_{jl}$. Reducing modulo $8$ and $4$ uses $8 B_{jl} z_j z_l \equiv 0 \pmod 8$ and $4 d_j(B) z_j \equiv 0 \pmod 4$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: closed form checked by substitution
- 2026-10-29 spurious `uses` entries removed: S3501 (referee review: not used by the proof).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
