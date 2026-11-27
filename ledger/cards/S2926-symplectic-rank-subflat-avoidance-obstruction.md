---
id: S2926
aliases: [S2926]
kind: lemma
title: Symplectic rank subflat-avoidance obstruction and minimum quadric-atom density on 3-way intersections
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2242]
assumes: []
concludes: []
related: [S2149, S2346]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-4]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [symplectic-rank, quadric-atom, subflat-obstruction, 3-cell, dickson-theorem, round31-wave2]
statement_sha: c2442748312b43b0
---

## Statement

Let $A_{12} \cong \mathbb{F}_2^d$ carry a quadratic form $q_{12} : A_{12} \to \mathbb{F}_2$ whose alternating bilinear form $B_{12}(u, v) = q_{12}(x+u+v) + q_{12}(x+u) + q_{12}(x+v) + q_{12}(x)$ has symplectic rank $2 r_{12} \ge 2$ ($r_{12} \ge 1$), and let $Q_{12}(\pm 1) := \{x \in A_{12} : (-1)^{q_{12}(x)} = \pm 1\}$. For every affine subflat $A_{123} = x_0 + W_{123} \subseteq A_{12}$ of codimension $c = \operatorname{codim}_{A_{12}}(A_{123}) < r_{12}$:
1. The restricted alternating bilinear form $B_{12}|_{W_{123} \times W_{123}}$ has even rank $2 r_{123} \ge 2(r_{12} - c) \ge 2$.
2. Both quadric atoms $Q_{12}(+1)$ and $Q_{12}(-1)$ intersect $A_{123}$ with density at least
   $$\frac{\big|A_{123} \cap Q_{12}(\pm 1)\big|}{|A_{123}|} \ge \frac{1}{2} - 2^{-(r_{12} - c + 1)} \ge \frac{1}{4} > 0.$$
   In particular, no affine subflat $A_{123} \subseteq A_{12}$ of codimension $c < r_{12}$ can avoid either $Q_{12}(+1)$ or $Q_{12}(-1)$.

## Description

Proves Agent 29's symplectic rank obstruction on 3-way intersections $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3} \subseteq A_{12}$. Because restricting an alternating bilinear form of rank $2 r_{12}$ to a subspace of codimension $c$ reduces its rank by at most $2c$, any subflat $A_{123}$ with $c < r_{12}$ retains non-zero symplectic rank $2 r_{123} \ge 2(r_{12}-c) \ge 2$. By Dickson's normal form theorem, $q_{12}|_{A_{123}}$ is balanced up to $2^{-r_{123}}$, forcing $A_{123}$ to put at least a $\frac{1}{2} - 2^{-(r_{12}-c+1)} \ge \frac{1}{4}$ fraction of its points in both $Q_{12}(+1)$ and $Q_{12}(-1)$.

## Evidence

Proved in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 4.1, Lemma 4.1) and verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 4).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Correct. Radical grows by at most $c$; classical Dickson sum gives the density bound. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: a lemma on one quadratic form, proved by Dickson's theorem (R07); S2401 is not invoked.
- 2026-10-31 A lemma on one quadratic form, by Dickson's theorem; route 32 never cites S2340 or S2341; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
