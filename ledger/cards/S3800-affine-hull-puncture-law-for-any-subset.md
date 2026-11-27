---
id: S3800
aliases: [S3800]
kind: lemma
title: affine-hull puncture law - a flat missing a set meets its affine hull in codimension at least 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2484, S2842, S3801]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md, attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-31]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [cells, affine-hull, codimension-2, round35]
lean:
statement_sha: 3a863af76688668a
---

## Statement

Let $E\subseteq\mathbb F_2^n$ be non-empty with affine hull $F_E:=\mathrm{aff}_{\mathbb F_2}(E)$, and let $G\subseteq\mathbb F_2^n$ be an affine flat with $G\cap E=\emptyset$ and $G\cap F_E\ne\emptyset$. Then $\mathrm{codim}_{F_E}(G\cap F_E)\ge2$, equivalently $|G\cap F_E|\le\frac14|F_E|$.

## Description

The elementary core of the sealed [[S2484]](1), stated for an arbitrary set $E$ and an arbitrary flat $G$, which is the form the dependents actually use: [[S2784]] takes $E=C_T^H\setminus U_{\le T_*}$, [[S2801]] and [[S2944]] take in-layer or parity-fibre subsets of a cell, and the flats include the low flats $D_m$.

Proof. Codimension $0$ means $F_E\subseteq G$, so $E\subseteq G$, excluded. Codimension $1$ means $G\cap F_E$ is an affine hyperplane of $F_E$; over $\mathbb F_2$ its complement in $F_E$ is the parallel hyperplane, which is an affine flat containing $E$ and properly contained in $F_E$, contradicting minimality of the hull.

This is the argument of the proof of Theorem 4.1(1) of route 10, and of the proof of Theorem 3.1(2) of route 28, neither of which uses anything about $E$ or $G$ beyond the hypotheses here. The rank clause of [[S2484]](1), which is false, plays no part.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Section 4.1, proof of Theorem 4.1(1).
- `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md`, Section 3, proof of Theorem 3.1(2).

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2484, clause 1.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Correct. Codimension 0 and 1 are excluded by non-emptiness of $E$ and hull minimality; both routes use nothing else. The size form holds because $G\cap F_E$ is a non-empty flat. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
