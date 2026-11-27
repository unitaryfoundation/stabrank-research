---
id: S3516
title: Exact k=3 graphical Walsh-Dicke polynomial and mod-16 cubic universality
kind: proposition
status: refereed
priority: archived
tags: [Dicke, k3, walsh-hadamard, 2-adic, graph-theory]
uses: [S3502, S3500]
related: [S2302, S2323, S3503, S0001, S4284]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round37-referee/referee-R27.md]
statement_sha: 67ed128b42ec9a49
---

## Statement

For $k = 3$ and any $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ viewed as the adjacency matrix of a graph $G_B = ([n], E_B)$, let $e_B(T) := B_{jl} + B_{jm} + B_{lm}$ denote the number of edges induced by $T = \{j, l, m\} \in \binom{[n]}{3}$. Then $F_{B,3}(z) \in \mathbb{Z}$ has the exact cubic expansion over $\mathbb{Z}$:
$$
F_{B,3}(z) = C_{B,\emptyset} - 2 \sum_{j=1}^n C_{B,\{j\}} z_j + 4 \sum_{1 \le j < l \le n} C_{B,\{j,l\}} z_j z_l - 8 \sum_{1 \le j < l < m \le n} \big(1 - 2(e_B(\{j,l,m\}) \bmod 2)\big) z_j z_l z_m,
$$
where $C_{B,\{j,l\}} = (n - 2) - 2 N^{\mathrm{odd}}_B(j,l)$ counts the parity of induced triangles/wedges on $\{j,l,m\}$ ($m \notin \{j,l\}$). In particular, modulo $16$, the cubic part of $F_{B,3}(z)$ is universally $8 \binom{|z|}{3} \pmod{16}$ independent of $B \in \mathrm{Alt}_n(\mathbb{F}_2)$.

## Proof

Specialize `S3502` to $k = 3$ and $B \in \mathrm{Alt}_n(\mathbb{F}_2)$, where $i^{q_B(\mathbf{1}_T)} = (-1)^{e_B(T)} = 1 - 2(e_B(T) \bmod 2)$. Since $-8(1 - 2(e_B(T) \bmod 2)) \equiv 8 \pmod{16}$, summing over all $T \in \binom{[n]}{3}$ yields $8 e_3(z) = 8 \binom{|z|}{3} \pmod{16}$.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): verdict Minor: cubic coefficient verified; $N^{\mathrm{odd}}_B(j,l)$ undefined in the card Status unchanged.
- 2026-10-31 Round 36: the proof specializes S3502 only; S3501 served only for $\mathrm{Alt}_n$, which S3500 defines; edge moved to S3500; attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Minor. Formula, $C_{B,\{j,l\}}$ and mod-16 clause follow from S3502. $N^{\mathrm{odd}}_B$ is undefined in the sealed text and the gloss "wedges" is loose (a wedge has even parity); one-line definition repairs it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
