---
id: S47827
aliases: [S47827]
kind: theorem
title: "Planar stability with Liu error reduction gives exponential fixed-error T rank"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/S44741-arithmetic-tensor-geometry
uses: [S0001, S0040, S47824, S47826, S41577]
assumes: [S47823]
concludes: [S41800]
related: [S47825, S43620, S47911]
proofs: [attacks/S44741-arithmetic-tensor-geometry/README.md, attacks/S44741-arithmetic-tensor-geometry/README.md#sources]
referees: [attacks/auto-S41800-projector-chain/referees.md#01-referee-s47827, attacks/auto-S41800-projector-chain/referees.md#02-referee-s47827]
tags: [approximate-rank, asymptotic-spectrum, T-state, lower-bound, reduction, unchecked-import]
statement_sha: b18cd47e35a87f0d
---

## Statement

Assume [[S47823]]. For every $0\le\epsilon<1$ and any $A$ as in [[S47826]],
$$\liminf_{m\to\infty}m^{-1}\log_2\chi_\epsilon(T^{\otimes m})\ge1/(192A)>0.$$

## Description

Use [[S47824]] with $k=\lfloor(m-3)/(3A)\rfloor$, apply [[S47826]] and increase the T register to $m$ by [[S41577]]. The floor loses only a bounded number of copies. See [[S47825]] for a separate consequence without the additional literature import.

## Evidence

[Proof and source references](../../attacks/S44741-arithmetic-tensor-geometry/README.md)

## History

- 2026-12-13 Author proof of the implication. Independent review pending.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#01-referee-s47827`, `attacks/auto-S41800-projector-chain/referees.md#02-referee-s47827`), with [[S47826]] taken as stated and "any $A$ as in [[S47826]]" read as any $A>0$ valid for every $k\ge1$ at the given $\epsilon$. [[S47826]] has since been refereed on a second proof that does not use Liu's preprint, so this card no longer depends on that import; its effective status stays below refereed while the literature card [[S47909]] under [[S47826]] is unrefereed, and the hypothesis [[S47823]] is open. [[S47911]] reaches the same goal with an explicit rate and without Liu's preprint.
