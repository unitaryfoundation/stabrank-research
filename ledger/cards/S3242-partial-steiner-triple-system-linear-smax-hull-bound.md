---
id: S3242
aliases: [S3242]
kind: proposition
title: "Partial Steiner triple system property of reduced weight-3 layer hulls and linear-smax layer bound"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1640, S2140, S2560, S2561, S2562, S2605, S2722, S2820, S2821]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S2822, S3243]
proofs: [attacks/round31-argon/48-computational-wave3-chained-pipeline.md]
referees: [attacks/round35-repair/referee-R20.md]
tags: [layer-hull, steiner-triple-system, minimum-distance-4, weight-3-layer-bound, swap-classes, round31, wave3]
statement_sha: b52bdb7df8a5eed9
---

## Statement

In the setting of [[S2820]] and [[S2821]], let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_3 \ne \emptyset$, let $A^{(3)} := \operatorname{aff}(A \cap \Lambda_3)$ be its weight-$3$ layer hull of dimension $d^{(3)}(A) := \dim A^{(3)}$, let $C_1(A^{(3)}), \dots, C_q(A^{(3)})$ ($q := q_{\mathrm{nz}}^{(3)}(A) \le 3(d^{(3)}(A)+1)$) be the non-zero swap-pair column classes of $A^{(3)}$ with sizes $s_w := |C_w(A^{(3)})| \ge 1$ and $s_{\max}^{(3)}(A) := \max_{1 \le w \le q} s_w$, and let $\bar{A}^{(3)} \subseteq \mathbb{F}_2^q$ be the reduced affine coset of $A^{(3)}$ with even direction code $\bar{A}_0^{(3)} = \bar{V}^{(3)}$. Then:

1. **(Partial Steiner Triple System Property of $\bar{A}^{(3)} \cap \Lambda_3$):**
   Because $d_{\min}(\bar{A}_0^{(3)}) \ge 4$ by [[S2821]](2), every pair of distinct weight-$3$ coset words $u \ne u' \in \bar{A}^{(3)} \cap \Lambda_3$ shares at most one active column class:
   $$\bigl|\operatorname{supp}(u) \cap \operatorname{supp}(u')\bigr| \le 1 \qquad \forall u \ne u' \in \bar{A}^{(3)} \cap \Lambda_3.$$
   Thus $\mathcal{B}_3(A^{(3)}) := \{\operatorname{supp}(u) : u \in \bar{A}^{(3)} \cap \Lambda_3\} \subseteq \binom{[q]}{3}$ is a partial Steiner triple system on $[q]$, with $|\bar{A}^{(3)} \cap \Lambda_3| \le \frac{1}{3}\binom{q}{2} \le \frac{3}{2}(d^{(3)}(A)+1)(d^{(3)}(A)+\frac{2}{3})$.

2. **(Disjointness From the Unique Weight-$1$ Coset Word):**
   The reduced coset $\bar{A}^{(3)}$ contains at most one weight-$1$ word ($\bar{A}^{(3)} \cap \Lambda_1 \subseteq \{e_b\}$), and if $\bar{A}^{(3)} \cap \Lambda_1 = \{e_b\}$, then $b \notin \operatorname{supp}(u)$ for every $u \in \bar{A}^{(3)} \cap \Lambda_3$.

3. **(Disjoint-Pair Packing and Universal Linear-$s_{\max}^{(3)}(A)$ Layer Bound):**
   For every $A \subseteq \mathbb{F}_2^n$ with $d^{(3)}(A) = \dim A^{(3)} \ge 1$, the weight-$3$ layer count $|A \cap \Lambda_3| = |A^{(3)} \cap \Lambda_3|$ satisfies
   $$|A \cap \Lambda_3| \le \binom{s_{\max}^{(3)}(A)}{3} + s_{\max}^{(3)}(A)\binom{|V_{\mathrm{var}}(A^{(3)})|}{2} \le \binom{s_{\max}^{(3)}(A)}{3} + s_{\max}^{(3)}(A)\binom{3(d^{(3)}(A) + 1)}{2}.$$

## Description

Derives the partial Steiner triple system property of $\bar{A}^{(3)} \cap \Lambda_3$ from the minimum-distance law $d_{\min}(\bar{A}_0^{(3)}) \ge 4$ of [[S2821]](2) and uses disjoint coordinate-pair packing inside $\binom{V_{\mathrm{var}}(A^{(3)})}{2}$ to prove the universal linear-$s_{\max}^{(3)}(A)$ layer bound $|A \cap \Lambda_3| \le \binom{s_{\max}^{(3)}(A)}{3} + s_{\max}^{(3)}(A)\binom{3(d^{(3)}(A)+1)}{2}$ for all $d^{(3)}(A) \ge 1$.

## Evidence

Proved in `attacks/round31-argon/48-computational-wave3-chained-pipeline.md`, Section 2.1 (Proposition 2.1), and verified numerically in [[S3243]].

## History

- 2026-10-22 created in round 31 wave 3 by agent 48.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Minor. Proof assumes $r_1=0$ and fumbles $|V_{\mathrm{var}}|>3(d+1)$. Repairs: $r_1\ge1$ trivial; affine basis of $d+1$ weight-3 points gives $|V_{\mathrm{var}}|\le3(d+1)$. |
- 2026-10-30 attacks/round35-repair/W2-C-report.md: S2723 entry dropped; step (3) is S2605 with $m_0=0$, already in uses; the route's S2723(1) is a mis-citation for the case $0\notin A$.
- 2026-10-30 Route 48 never cites S0065; attacks/round36-referee/Y1-report.md.
