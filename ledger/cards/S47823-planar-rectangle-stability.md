---
id: S47823
aliases: [S47823]
kind: question
title: "Planar stability for two crossing identity wires from arithmetic tensor geometry"
status: deprecated
priority: normal
date: 2026-12-13
round: attacks/S44741-arithmetic-tensor-geometry
uses: [S41561]
assumes: []
concludes: []
related: [S41801, S41802, S41575, S47824, S47901, S47902, S47912]
proofs: []
referees: []
superseded_by: S47912
tags: [approximate-rank, asymptotic-spectrum, T-state, unchecked-import]
statement_sha: 8238f3c1a0d41ddb
---

## Statement

Let $A=(3/5,4/5)$, $B=(-3/5,4/5)$, $A'=-A$, $B'=-B$, $O=0$. Consider systems on subsets $I$ of these five sites with raw value $H=W(I)\log_2 F_I$ for $|I|\ge2$, where $W$ is convex-hull semiperimeter (segment length for a pair) and $F_I$ is a complex spectral point of [[S41561]]. Require compatibility under adjoining trivial sites, and raw value $W(J)$ for a common binary label shared on any subset $J$ with at least two sites. Let $Y_k=I_{2^{2k}}$ have row registers at $A,B$ and column registers at $A',B'$, each of dimension $2^k$. For every sequence of complex tensors on this format with $\|X_k-Y_k\|_F=o(2^k)$, is $\sup_H H(X_k)\ge 4k-o(k)$?

## Description

This is a request to verify the precise input of [[S47824]]. It follows from the asserted Theorems 5.8 and 8.3 of Arithmetic tensor geometry, December 12 release, by restricting to five sites and using squared cosine tending to one. The supremum may be taken separately at each length. The earlier exact system in [[S41801]] supplies no such norm estimate by itself. The preprint has a proof, but this card is kept open pending verification of its modular comparison argument.

## Evidence

[Proof and source references](../../attacks/S44741-arithmetic-tensor-geometry/README.md#sources)

## History

- 2026-12-13 Isolated the input for independent review. See the pinned source links and alternative routes in the source audit.
- 2026-12-13 still open. Statement-level audit against the preprint's LaTeX (through a fetch agent's restatement, no proof checked): `attacks/auto-S41800-projector-chain/README.md`, Section 2. The card follows from the quantitative question [[S47901]] by [[S47902]]. Both referees of [[S47824]] read the Statement as follows, and whoever verifies it should verify it in this form: "compatibility under adjoining trivial sites" is equality of raw values $H$ when one-dimensional factors are adjoined or deleted, and the row register at $A$ is paired with the column register at $A'$, the one at $B$ with $B'$ (the other pairing would give $Y_k$ the value $16k/5$). A second route through the absolute-error theorem of the preprint, written by the session that produced the chain and not independent of it, is `attacks/S44741-arithmetic-tensor-geometry/referees.md#referee-wire-check`.
- 2026-12-14 answered: yes. The stronger question [[S47901]] was carded as the theorem [[S47912]] from the preprint, at the owner's request, and [[S47902]] (refereed twice) deduces this card from it. The preprint's proof is still unchecked here. As for [[S41810]], the question is closed as `deprecated` with `superseded_by: S47912`: it is answered, not withdrawn. The reductions that assume it ([[S47825]], [[S47827]]) are unchanged.
