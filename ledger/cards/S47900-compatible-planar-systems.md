---
id: S47900
aliases: [S47900]
kind: definition
title: "Compatible planar system - spectral points on all finite planar sets with a common raw value H and binary labels at hull semiperimeter"
status: stated
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S41561]
assumes: []
concludes: []
related: [S41801, S47823, S47901]
proofs: []
referees: []
superseded_by:
tags: [definition, asymptotic-spectrum, tensor, planar-stability]
statement_sha: 5b81a0e066f6295e
---

## Statement

For a finite set $I\subset\mathbb R^2$ with at least two points let $W(I)$ be half the perimeter of the convex hull of $I$, with the convention that a segment has $W$ equal to its length. A *compatible planar system* assigns to every such $I$ a spectral point $F_I$ on the party set $I$ ([[S41561]]) such that, writing $H_I(Z)=W(I)\log_2F_I(Z)$ for a tensor $Z$ on $I$ and $H_I(0)=-\infty$:

(i) if $I\subseteq I'$ and $Z'$ is the tensor on $I'$ obtained from a tensor $Z$ on $I$ by adjoining one-dimensional factors at the points of $I'\setminus I$, then $H_{I'}(Z')=H_I(Z)$;

(ii) for every $J\subseteq I$ with at least two points, the common binary label $\sum_{i=0}^1\bigotimes_{a\in J}|i\rangle_a$, with one-dimensional factors at the points of $I\setminus J$, has $H_I$ equal to $W(J)$.

For a tensor $Z$ whose legs are placed at finitely many points of the plane, not all equal, $H(Z)$ denotes $H_I(Z)$ with the legs at equal points grouped into one factor and $I$ any finite set containing the points; by (i) it does not depend on $I$.

## Description

The class of systems over which the supremum in the stability questions [[S47823]] and [[S47901]] is taken, isolated so that the upper bounds ([[S47903]], [[S47904]]) can be stated for every member. It is the manuscript's "compatible system" with the label condition asked only for binary labels, as in [[S47823]]; this is the larger class.

Consequences of the axioms of [[S41561]], used by the cards that cite this one. $H$ does not increase under local linear maps and is unchanged by nonzero scalars and by invertible local maps. $H$ is additive on tensor products taken site by site, so a common label of dimension $2^q$ on $J$ has value $qW(J)$ and a wire of $q$ qubits between two points has value $q$ times their distance. A nonzero product vector has value $0$. For tensors of one format on $I$,
$$2^{H(\sum_jZ_j)/W(I)}\le\sum_j2^{H(Z_j)/W(I)},$$
by folding the direct sum; the normalisation $W(I)$ is that of the set where the sum is taken.

The class is not empty: the Euclidean price of [[S41801]] is a compatible planar system. The ordinary complex systems on the whole plane of the December 2026 preprint *Arithmetic tensor geometry* (its Theorem 1.1) are compatible planar systems as well.

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Section 2, paragraph "Compatible systems". `attacks/auto-S41800-projector-chain/README.md`, Section 1, on the binary-label convention.

## History

- 2026-12-13 created while carding the projector version of the planar-stability manuscript. Searched the object index of [[S41561]]: [[S41801]] is one such system and [[S47823]] describes the five-site version inside its Statement; no definition card existed.
