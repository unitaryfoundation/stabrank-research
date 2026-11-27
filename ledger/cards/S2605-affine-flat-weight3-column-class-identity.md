---
id: S2605
aliases: [S2605]
kind: lemma
title: Exact column-class decomposition identity for weight-3 intersections A cap Lambda_3
status: refereed
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2140, S2604]
assumes: []
concludes: []
related: [S0351, S2149, S2240, S2606]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-4, scripts/round31_argon_audit.py]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [Dicke, layer-3, affine-flat, column-multiplicity, hypergraph]
statement_sha: f716fab46a192d92
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : Mx = b\} \subseteq \mathbb{F}_2^n$ be an affine flat with parity-check matrix $M \in \mathbb{F}_2^{r \times n}$ and column classes $C_v = \{i \in [n] : M e_i = v\}$ of sizes $m_v = |C_v|$ ($v \in \mathbb{F}_2^r$). Then the exact number of weight-3 vectors in $A$ is
$$|A \cap \Lambda_3| = \binom{m_b}{3} + m_b \sum_{v \in \mathbb{F}_2^r \setminus \{b\}} \binom{m_v}{2} + \sum_{\substack{\{u, v, w\} \in \binom{\mathbb{F}_2^r}{3} \\ u + v + w = b}} m_u m_v m_w.$$

## Description

Decomposes the 3-uniform hypergraph $A \cap \Lambda_3$ into monochromatic triples inside $C_b$ (since $3v = v = b$ over $\mathbb{F}_2$), 2-1 triples with a pair in $C_v$ ($v \ne b$) and a singleton in $C_b$ (since $2v + w = w = b$), and rainbow triples across projective lines/affine triples $\{u, v, w\}$ with $u + v + w = b$ in $\mathbb{F}_2^r$. In particular, when $m_b = 0$ (for instance when $b = 0$ and $M$ has no zero columns), every triple in $A \cap \Lambda_3$ is rainbow across three distinct column classes.

## Evidence

Proved in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 4.1, Lemma 4.1(2)) and verified with $0$ failures across $14{,}400$ flats on $n = 5, 6, 7$ in `scripts/round31_argon_audit.py` (Task 4).

## History

- 2026-10-22 created and proved in round 31 by Agent 16 (Route 16).
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Correct. Three-way partition by distinct column classes gives the three terms exactly. Task 4 compares the formula to enumeration; no log or table. |
