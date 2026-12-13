---
id: S47902
aliases: [S47902]
kind: theorem
title: "Reduction - quantitative stability of crossing wires (S47901) implies the five-site stability question S47823"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S41561, S47900]
assumes: [S47901]
concludes: [S47823]
related: [S47824]
proofs: [attacks/auto-S41800-projector-chain/README.md]
referees: [attacks/auto-S41800-projector-chain/referees.md#03-referee-s47902, attacks/auto-S41800-projector-chain/referees.md#04-referee-s47902]
superseded_by:
tags: [reduction, asymptotic-spectrum, planar-stability]
statement_sha: b345d48a3c5eeb8d
---

## Statement

If the answer to [[S47901]] is positive, then the answer to [[S47823]] is positive.

## Description

Take $x=3/5$ and $n_A=n_B=k$ in [[S47901]]. A relative Frobenius error $o(1)$ gives $\alpha_k\to0$ and a loss at most $\tfrac{14}5h_2(\alpha_k)/(1-\alpha_k)=o(1)$ in the supremum over compatible planar systems. The restriction of a compatible planar system ([[S47900]]) to the subsets of the five sites is one of the systems of [[S47823]], so the supremum there is at least as large. This puts both chains to [[S41800]] on one open input.

## Evidence

`attacks/auto-S41800-projector-chain/README.md`, Section 3.

## History

- 2026-12-13 proved while carding the projector version.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#03-referee-s47902`, `attacks/auto-S41800-projector-chain/referees.md#04-referee-s47902`). Both checked that the classes of systems nest in the direction a lower bound on a supremum needs, including the collinear triples through $O$. Remark: the bound from [[S47901]] is used for $k\ge k_0$, where $\alpha_k<1$.
