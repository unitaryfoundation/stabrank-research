---
id: S3956
aliases: [S3956]
kind: theorem
title: Two disjoint pairs cover a cell by translates of codimension-2 punctures from the external index set
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2840, S3950, S4151, S4156]
assumes: []
concludes: []
related: [S3123, S3368, S3955]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-41, attacks/round35-repair/W2-I-note.md#sec-3]
referees: [attacks/round36-referee/referee-N46.md]
superseded_by:
tags: [round35, Dicke, disjoint-pair-reflection, matching-number, deep-cell]
lean:
statement_sha: 388e1a42254bf218
---

## Statement

Let $T$, $\Omega$, $\mathcal{E}$ be as in `S3950`, let $E := \Omega \cap \Lambda_k$, $F := \mathrm{aff}_{\mathbb{F}_2}(E)$, $d := \dim F$, and suppose $x_1, x_2, x_3, x_4 \in E$ have pairwise disjoint supports $X_s$. Put $u_{12} := x_1 + x_2$, $u_{34} := x_3 + x_4$, and $E^{\mathrm{core}}(x_a, x_b) := \{x \in E : \mathrm{supp}(x) \subseteq X_a \sqcup X_b\}$. Then $E^{\mathrm{core}}(x_1, x_2) \cap E^{\mathrm{core}}(x_3, x_4) = \emptyset$ and
$$E \subseteq \bigcup_{u \in \{u_{12}, u_{34}\}} \Big[\big(u + ((\Omega \cap F) \setminus \Lambda_k)\big) \cup \bigcup_{l' \in \mathcal{E}} \big(u + (A_{l'} \cap F)\big)\Big],$$
where every non-empty $A_{l'} \cap F$ ($l' \in \mathcal{E}$) has dimension at most $\min(\dim A_{l'},\, d - 2)$. If moreover $\Omega \setminus \Lambda_k = \emptyset$, then
$$h_E(k) \le 2 \sum_{l' \in \mathcal{E},\ A_{l'} \cap F \ne \emptyset} D_k\big(\min(\dim A_{l'},\, d - 2)\big).$$

## Description

Replaces S3123(2), (3), which is deprecated. Everything sealed there is right except the index set of the codimension clause: S3123 writes $L \cup (H \setminus T)$ on both branches, and on the deep branch a shallow piece can contain $F$ (Ex A of `attacks/round35-repair/referee-R16.md`, codimension 0). S2844 has the right set, and S3123 widened it. With $\mathcal{E}$ of S3950 the route's proof goes through.

Since $\dim A_{l'} \le T_*$ for $l' \in L$, the last display contains the sealed term $2|L(F)|\, D_k(T_*)$, where $L(F)$ is the set of $l \in L$ with $A_l \cap F \ne \emptyset$. The other branch of sealed (3), $\nu(E) \le 3$, is S3955.

S3368 cites this card for the disjointness of the two cores only.

## Evidence

Route 42 Theorem 4.1(2), (3); `attacks/round35-repair/W2-I-note.md`, section 3.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3123(2), (3).
- 2026-10-30 Route 42 applies S2844(1) and S2842(2), which stand in S4151(1) and S4156(2) with the index set of S3950; attacks/round36-referee/Z8-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Minor. Every clause proved for $k\ge1$. The sealed text does not state $k\ge1$; the route uses it for disjoint cores. It arrives only through S3360 in S3950. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
