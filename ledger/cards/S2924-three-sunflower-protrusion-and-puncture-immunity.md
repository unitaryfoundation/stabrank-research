---
id: S2924
aliases: [S2924]
kind: lemma
title: Three-sunflower outside-layer protrusion law and universal codimension-1 puncture immunity
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2140, S2240, S2542]
assumes: []
concludes: []
related: [S0338, S0351, S2149]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-3]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [Dicke, sunflower, affine-plane-protrusion, puncture-immunity, round31-wave2]
statement_sha: d7f074706ccc439e
---

## Statement

Let $k \ge 1$, let $A_T \subseteq \mathbb{F}_2^n$ be an affine flat, and let $x_1, x_2, x_3 \in A_T \cap \Lambda_k$ form a 3-sunflower of core size $r \in \{0, 1, \dots, k-1\}$ (so there is a core $C \subseteq [n]$ of size $|C| = r$ with $\operatorname{supp}(x_i) \cap \operatorname{supp}(x_j) = C$ for all $1 \le i < j \le 3$). Define $y := x_1 + x_2 + x_3 \in \mathbb{F}_2^n$. Then:
1. **(Exact Weight-$3k-2r$ Protrusion Outside $\Lambda_k$):** The affine combination $y$ lies in $\operatorname{aff}(x_1, x_2, x_3) \subseteq A_T$ and has support $\operatorname{supp}(y) = C \sqcup \bigsqcup_{i=1}^3 (\operatorname{supp}(x_i) \setminus C)$ of Hamming weight
   $$|y| = r + 3(k - r) = 3k - 2r \ge k + 2 > k, \qquad y \in A_T \cap \Lambda_{3k - 2r} \subseteq A_T \setminus \Lambda_k.$$
2. **(Universal Codimension-1 Puncture Immunity):** For any codimension-1 affine subflat (puncture hyperplane) $B_{l'} \subset A_T$, if $x_1, x_2, x_3 \in A_T \setminus B_{l'}$, then
   $$y = x_1 + x_2 + x_3 \in A_T \setminus B_{l'}.$$
   Consequently, for any family of codimension-1 subflats $\{B_{l'}\}_{l' \in S}$ in $A_T$, if $x_1, x_2, x_3 \in (A_T \cap \Lambda_k) \setminus \bigcup_{l' \in S} B_{l'}$, then $y = x_1 + x_2 + x_3 \in (A_T \setminus \Lambda_k) \setminus \bigcup_{l' \in S} B_{l'}$.

## Description

Generalizes the 3-edge affine-plane protrusion law [[S2542]](1) from $k = 2$ to arbitrary $k \ge 1$ via 3-sunflowers of core size $r \le k - 1$, and proves that 3-point affine combinations $y = x_1 + x_2 + x_3$ over $\mathbb{F}_2$ are universally immune to codimension-1 subflat punctures $B_{l'} \subset A_T$. Because $A_T \setminus B_{l'} = \{x \in A_T : \alpha(x) = 1\}$ is itself an affine hyperplane of $A_T$ and $1 + 1 + 1 = 1$ in $\mathbb{F}_2$, any three points surviving a collection of codimension-1 punctures automatically force their protruding fourth affine-plane point $y \in A_T \cap \Lambda_{3k-2r}$ to survive all those punctures as well.

## Evidence

Proved in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 3.1, Lemma 3.1) and verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 3).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Correct. Direct coordinate count and affine-functional parity; hypotheses and range match. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
