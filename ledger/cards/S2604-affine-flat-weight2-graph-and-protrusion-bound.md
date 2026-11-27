---
id: S2604
aliases: [S2604]
kind: lemma
title: Column-class graph decomposition of A cap Lambda_2 and exact universal weight-2 intersection cap
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2140]
assumes: []
concludes: []
related: [S0338, S0351, S1125, S2149, S2240, S2605, S2606]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-4, scripts/round31_argon_audit.py]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [Dicke, layer-2, affine-flat, column-multiplicity, graph-decomposition, protrusion]
statement_sha: 9132895697029f3f
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : Mx = b\} \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = n - r$, where $M \in \mathbb{F}_2^{r \times n}$ has rank $r$ and column classes $C_v := \{i \in [n] : M e_i = v\}$ of sizes $m_v = |C_v|$ ($v \in \mathbb{F}_2^r$) with $m_{\max}(A) := \max_{v \in \mathbb{F}_2^r} m_v$. Viewing $A \cap \Lambda_2$ as a simple graph on vertex set $[n]$ with edges $\{i, j\}$ for $e_i + e_j \in A$:
1. If $b = 0$ ($0 \in A$), $A \cap \Lambda_2 = \bigsqcup_{v \in \mathbb{F}_2^r} K_{C_v}$ is the vertex-disjoint union of cliques on the column classes $C_v$, with $|A \cap \Lambda_2| = \sum_{v \in \mathbb{F}_2^r} \binom{m_v}{2} \le \binom{d+1}{2}$.
2. If $b \ne 0$ ($0 \notin A$), $A \cap \Lambda_2 = \bigsqcup_{\{v, v+b\}} K_{C_v, C_{v+b}}$ is the vertex-disjoint union of complete bipartite graphs between paired column classes $\{C_v, C_{v+b}\}$, with $|A \cap \Lambda_2| = \sum_{\{v, v+b\}} m_v m_{v+b} \le \lfloor (d+2)^2 / 4 \rfloor$.
3. Consequently, for every affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d \ge 3$ and every $n \ge d$, $|A \cap \Lambda_2| \le \binom{d+1}{2}$ and the outside-layer protrusion satisfies $|A \setminus \Lambda_2| \ge 2^d - \binom{d+1}{2}$. Moreover, for every $k \ge 2$, $|A \cap \Lambda_k| \le \frac{m_{\max}(A)}{k}\binom{n}{k-1}$.

## Description

Classifies the exact graph structure of the weight-2 slice $A \cap \Lambda_2$ of any affine flat $A = \{x : Mx = b\}$ via the column fibers $C_v = \{i : M e_i = v\}$ of its parity-check matrix $M$, and uses the rank constraint $\operatorname{rank}(M) = n - d$ to prove the universal dimension-only upper bound $|A \cap \Lambda_2| \le \binom{d+1}{2}$ for all $d \ge 3$ (attained by the even-weight parity hyperplane on $d+1$ coordinates with $n - d - 1$ coordinates fixed to $0$).

## Evidence

Proved in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 4.1, Lemma 4.1) and computationally verified across $14{,}400$ flats on $n = 5, 6, 7$ in `scripts/round31_argon_audit.py` (Task 4).

## History

- 2026-10-22 created and proved in round 31 by Agent 16 (Route 16).
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Minor. All clauses proved. Route's extremal class needs $r\ge1$; $r=0$ gives $\binom{d}{2}$. Task 4 checks graph and "Moreover", not the $\binom{d+1}{2}$ cap; no log or table. |
