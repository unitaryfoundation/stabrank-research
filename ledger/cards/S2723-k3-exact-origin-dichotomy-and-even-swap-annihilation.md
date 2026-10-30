---
id: S2723
aliases: [S2723]
kind: theorem
status: refuted
priority: high
tags: [dicke, layer-3, affine-flats, origin-dichotomy, even-swap-annihilation, column-multiplicity]
uses: [S0001, S2140, S2560, S2561, S2604, S2605, S2720, S2721, S2722]
related: [S0351, S2149, S2562, S2726, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Exact weight-3 layer identities for origin-containing versus origin-avoiding flats and even-swap annihilation for w_min >= 2"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
superseded_by: S3825
statement_sha: f69e613ef751ddfe
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d$, with $P(A) := \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{s_v(A)}{2}$, $N_2^{\mathrm{odd}}(A) := \sum_{\{v, w\} \subseteq \mathcal{V}_{\mathrm{nz}}(A): v+w=b} s_v(A) s_w(A)$, and $N_3^{\mathrm{odd}}(A) := \sum_{\{u, v, w\} \in \binom{\mathcal{V}_{\mathrm{nz}}(A)}{3}: u+v+w=b} s_u(A) s_v(A) s_w(A)$. Then:
1. **(Exact Origin-Containing Identity $0 \in A$):** If $0 \in A$ ($b = 0$), then $|\Lambda_3^{(2)}(A)| = 0$ and
   $$|A \cap \Lambda_3| = \binom{s_0(A)}{3} + s_0(A) P(A) + N_3^{\mathrm{odd}}(A).$$
2. **(Exact Origin-Avoiding Identity $0 \notin A$):** If $0 \notin A$ ($b \ne 0$), then $|\Lambda_3^{(0)}(A)| = 0$ and, with $s_1(A) = s_b(A) = |A \cap \Lambda_1|$,
   $$|A \cap \Lambda_3| = s_1(A)\binom{s_0(A)}{2} + s_0(A) N_2^{\mathrm{odd}}(A) + \binom{s_1(A)}{3} + s_1(A) \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A).$$
3. **(Even-Swap Annihilation and Quadratic Layer Cap for $0 \notin A$ and $w_{\min}(A) \ge 2$):** Whenever $A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$ ($0 \notin A$ and $s_1(A) = 0$, i.e. $w_{\min}(A) \ge 2$), every vector $x \in A \cap \Lambda_3$ has $p = 0$ in [[S2561]] (intersecting every non-zero column class $C_v(A)$ in at most $1$ coordinate), all even-swap contributions vanish identically, and
   $$|A \cap \Lambda_3| = s_0(A) N_2^{\mathrm{odd}}(A) + N_3^{\mathrm{odd}}(A) \le s_{\max}(A)\frac{(n - s_0(A))(n + 2s_0(A) - 1)}{6} \le \frac{3}{8}\, s_{\max}(A)\binom{n}{2},$$
   as well as
   $$|A \cap \Lambda_3| \le s_0(A) s_{\max}(A)^2\big(d_{\mathrm{code}}(A) + 1\big) + s_{\max}(A)^3\left(\binom{d_{\mathrm{code}}(A)}{\le 2} + \frac{1}{3}\binom{d_{\mathrm{code}}(A)}{2}\right).$$
   Moreover, if $w_{\min}(A) \ge 3$ ($A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) = \emptyset$), then $N_2^{\mathrm{odd}}(A) = 0$ and $|A \cap \Lambda_3| = N_3^{\mathrm{odd}}(A)$ is completely independent of $s_0(A)$ and $d_{\mathrm{pair}}(A)$.

## Description

Specializes the $(j, p, r)$ decomposition [[S2561]] and [[S2605]] to $k = 3$ under the origin dichotomy. When $0 \notin A$ and $w_{\min}(A) \ge 2$, the equation $j + 2p + r = 3$ with $r \ge 2$ forces $p = 0$, completely annihilating all even-swap pairs $P(A)$ and capping $|A \cap \Lambda_3| \le \frac{3}{8} s_{\max}(A)\binom{n}{2} = O(s_{\max}(A) n^2)$.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 4, Theorem 4.1) and verified with $0$ errors across $1{,}556$ flats ($499$ with $w_{\min}(A) \ge 2$) in `scripts/r31_22_origin_dichotomy_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R06.md`, under this card.

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Wrong. Clause 1 $|\Lambda_3^{(2)}(A)| = 0$ fails at $A = \{000,110,001,111\}$; clause 3 link $\le \frac38 s_{\max}\binom n2$ fails at $n=4$, $s_0=1$; route's algebra has a sign error. |
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Wrong (R06); clause 1 has a false index, second link of the clause 3 chain false; identities are S2700, successors S3825-S3828.
