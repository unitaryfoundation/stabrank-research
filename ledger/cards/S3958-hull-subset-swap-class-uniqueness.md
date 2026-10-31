---
id: S3958
aliases: [S3958]
kind: lemma
title: Completions of a (k'-1)-subset in the reduced layer hull form one hull swap class minus the subset
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S2821]
assumes: []
concludes: []
related: [S3140, S3959, S3961]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, dicke, layer-hull, swap-classes]
lean:
statement_sha: fcc5894e1e2a3716
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have core size $r_1 = |F_1(A^{(k)})| < k$, put $k' := k - r_1$, $V := V_{\mathrm{var}}(A^{(k)})$, $\widetilde{A} := A^{(k)}|_V$, and let $C_w = C_w(A^{(k)})$ be the hull swap classes of size $s_w$ with maximum $s_{\max} = s_{\max}^{(k)}(A)$ (`S2821`). For $S \in \binom{V}{k' - 1}$ let
$$\mathrm{Ext}(S) := \big\{i \in V \setminus S : \mathbf{1}_{S \sqcup \{i\}} \in \widetilde{A}\big\}.$$
If $\mathrm{Ext}(S) \ne \emptyset$, there is a unique class $C_{w(S)}$ with $\mathrm{Ext}(S) = C_{w(S)} \setminus S$. In particular $|\mathrm{Ext}(S)| = s_{w(S)} - |C_{w(S)} \cap S| \le s_{\max}$.

## Description

Clause (1) of S3140, correct as sealed. S3140 is refuted by its clause (3); the true clauses move here, to S3959 and S3960. Two points of $\widetilde{A}$ of weight $k'$ sharing $S$ differ by $e_i + e_j$, so all completions lie in one class, and conversely $\mathrm{Even}(C_w) \subseteq \mathrm{dir}(\widetilde{A})$.

## Evidence

Route 43, section 1, Lemma 1.1(1). Referee: `attacks/round35-repair/referee-R17.md`, S3140.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (1) of S3140.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. Route Lemma 1.1(1) proves both inclusions and the size; two completions differ by $e_i + e_{i_0}$, and $\mathrm{Even}(C_w)$ moves $i_0$ to any $j \notin S$. Uniqueness: classes are disjoint and $\mathrm{Ext}(S) \ne \empt
