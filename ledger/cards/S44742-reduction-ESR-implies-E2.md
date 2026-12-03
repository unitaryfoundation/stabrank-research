---
id: S44742
aliases: [S44742]
kind: theorem
title: reduction - ESR (S43620) implies E_2 (S44741), superquadratic approximate rank of T powers at error 2^(-m^2)
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41800, S43620, S43622, S44740, S44741, S44744]
proofs: [attacks/auto-S41800-error-ladder/README.md#01-ladder]
referees: [attacks/auto-S41800-error-ladder/referees.md#03-referee-s44742]
superseded_by: S44744
tags: [reduction, T-state, approximate-rank, error-ladder]
lean:
statement_sha: bf9ad3cac6dff13f
---

## Statement

If Conjecture ESR ([[S43620]]) holds with constants $\epsilon>0$ and $0<c<\theta=\log_2(1/\cos^2\frac\pi8)$, then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$; in particular Conjecture E$_2$ ([[S44541]]) holds.

## Description

Deprecated for a wrong link only; the mathematics stands and is carried by [[S44744]]. When this card was written, `S44541` was the card of Conjecture E$_2$. That card is now [[S44741]], and the id S44541 belongs to an unrelated card of pull request 141, so the link in the sealed Statement above points to the wrong card.

$\chi_\delta$ is non-increasing in $\delta$ ([[S0040]]). For $m\ge2$, $m^2\ge\frac{cm}2+1$ because $c<1$, so $2^{-m^2}\le\delta_m=2^{-cm/2-1}$ and $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$. Proof: `01-ladder.md`, Proposition 3.

With [[S43622]] this puts E$_2$ below the goal: [[S41800]] implies ESR implies E$_2$.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`, Proposition 3.

## History

- 2026-12-03 created in the owner's session (claim S41800, pull request 142; ids S44540 to S44579 at the time), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S41800-error-ladder/referees.md#03-referee-s44742`): Correct, no fixes. Status refereed.
- 2026-12-03 renumbered from S44542 to S44742 by the coordinator. Pull requests 141 and 142 were merged with the same four ids S44540 to S44543, and the build rejected the duplicates; pull request 141 has the lower number and keeps them. The referee report was written against the old ids.
- 2026-12-03 deprecated, superseded by [[S44744]]. The Statement is sealed and names the card of Conjecture E$_2$ by its old id `S44541`; after the renumbering that id is another card. The Statement was left as sealed, and [[S44744]] restates it with the link to [[S44741]]. Nothing was found wrong with the mathematics. `assumes` and `concludes` moved to [[S44744]].
