---
id: S47824
aliases: [S47824]
kind: theorem
title: "Planar rectangle stability implies exponential approximate CCZ rank"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/S44741-arithmetic-tensor-geometry
uses: [S0001, S0040, S41561, S41567]
assumes: []
concludes: []
related: [S47823, S41802, S41804, S41805, S41806, S47825, S47827, S47906]
proofs: [attacks/S44741-arithmetic-tensor-geometry/README.md, attacks/S44741-arithmetic-tensor-geometry/README.md#sources]
referees: [attacks/auto-S41800-projector-chain/referees.md#01-referee-s47824, attacks/auto-S41800-projector-chain/referees.md#02-referee-s47824]
tags: [approximate-rank, asymptotic-spectrum, T-state, lower-bound, CCZ]
statement_sha: db87d22042710693
---

## Statement

Assume [[S47823]]. For $c_k=(CCZ|+\!+\!+\rangle)^{\otimes k}$,
$$\liminf_{k\to\infty}k^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64.$$

## Description

Sections 1–4. A Fourier projection on the third CCZ register selects a small sector of the partial swaps. Decode the approximated hashed Bell tensors, contract two copies at the center, and subtract the exact nonidentity swaps. The result is close to the crossing identity wires and has a uniform upper bound for every system of [[S47823]]. The proof adapts the sector and hashing methods of [[S41802]], [[S41804]], [[S41805]] and [[S41806]] directly to CCZ, with explicit normalization and both triangle and rectangle costs. The planar assumption is part of the implication.

## Evidence

[Proof and source references](../../attacks/S44741-arithmetic-tensor-geometry/README.md)

## History

- 2026-12-13 Author proof of the implication. Independent review pending.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#01-referee-s47824`, `attacks/auto-S41800-projector-chain/referees.md#02-referee-s47824`). Both re-derived Sections 1 to 4 and confirmed that the proof uses of a system only what the Statement of [[S47823]] lists, read as equality of raw values under adjoining and deleting trivial sites, and that the weak form $4k-o(k)$ suffices. The implication is refereed; the hypothesis [[S47823]] is open, and because the reduction fields are empty the computed effective status does not show it. Remarks of both referees, not carded: the copy-and-postselect step of Section 3 is redundant and $\|M_h\|_{\rm op}=2^{-k}$, so the same proof gives the rate $1/64$ at every error $o(2^{-k}/k)$. [[S47906]] is the stronger statement under the stronger input [[S47901]].
