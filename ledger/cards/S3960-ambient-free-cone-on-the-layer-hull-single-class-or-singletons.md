---
id: S3960
aliases: [S3960]
kind: lemma
title: The ambient free cone on the layer hull is one swap class or splits into singletons
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560, S2820, S2821]
assumes: []
concludes: []
related: [S3140, S3146]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [round35, dicke, layer-hull, free-cone]
lean:
statement_sha: f414d14becab964b
---

## Statement

Let $A = \mathbb{F}_2^{C_0} \times A_{\mathrm{red}}$ be an affine flat with free cone $C_0 = C_0(A)$ of size $s_0$ (`S2560`), with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$). Every hull swap class of $A^{(k)}$ is contained in $C_0$ or disjoint from it. If $C_0 \not\subseteq F_0(A^{(k)}) \cup F_1(A^{(k)})$, then $C_0 \subseteq V_{\mathrm{var}}(A^{(k)})$ and exactly one of the following holds:

- there is $j \in \{0, \dots, k - 1\}$ with $A_{\mathrm{red}} \cap \Lambda_j \ne \emptyset$ and $1 \le k - j \le s_0 - 1$, and then $C_0$ is a single hull swap class;
- there is no such $j$, and then $s_0 \le k$ and $C_0$ splits into $s_0$ hull swap classes of size 1.

The first case holds whenever $s_0 \ge k + 1$.

## Description

Clause (3) of S3140 with the word "even" deleted. That word is the false clause. The route argues that evenness follows because $\mathrm{dir}(A^{(k)})$ has even weights, but the difference of $(0, z)$ and $(\mathbf{1}_{C_0}, z')$ has weight $s_0 + |z + z'|$, which says nothing. Counterexamples (`attacks/round35-repair/referee-R17.md`): $k = 2$, $A = \mathbb{F}_2 \times \{110, 001\}$ has $s_0 = 1$; $k = 3$, $A = \mathbb{F}_2^3 \times \{000, 111\}$ has $s_0 = 3$.

No card uses this clause. It is kept because the proof is in the route and because S3146 reports a test of it.

## Evidence

Route 43, section 1, Lemma 1.1(3), with the parenthesis on evenness removed. The inclusion $C_0 \subseteq V_{\mathrm{var}}(A^{(k)})$ when one coordinate of $C_0$ varies: $A \cap \Lambda_k$ is invariant under permutations of $C_0$.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (3) of S3140, corrected.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. Route 43 Lemma 1.1(3) minus "even". Slice argument checked: non-empty slices have $k-j \in \{0, s_0\}$ in the second case; both occur, so $s_0 \le k$ and $x_i = x_{i'}$ on the hull. |
