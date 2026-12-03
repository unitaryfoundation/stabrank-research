---
id: S44744
aliases: [S44744]
kind: theorem
title: reduction - ESR (S43620) implies E_2 (S44741), superquadratic approximate rank of T powers at error 2^(-m^2)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040]
assumes: [S43620]
concludes: [S44741]
related: [S41800, S43622, S44740, S44742]
proofs: [attacks/auto-S41800-error-ladder/README.md#01-ladder]
referees: [attacks/auto-S41800-error-ladder/referees.md#03-referee-s44742]
superseded_by:
tags: [reduction, T-state, approximate-rank, error-ladder]
lean:
statement_sha: bf09b45533f9629a
---

## Statement

If Conjecture ESR ([[S43620]]) holds with constants $\epsilon>0$ and $0<c<\theta=\log_2(1/\cos^2\frac\pi8)$, then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$; in particular Conjecture E$_2$ ([[S44741]]) holds.

## Description

This card replaces [[S44742]]. The two Statements are the same word for word except for one link: the card of Conjecture E$_2$ is [[S44741]] here. Nothing was proved or checked again for this card.

$\chi_\delta$ is non-increasing in $\delta$ ([[S0040]]). For $m\ge2$, $m^2\ge\frac{cm}2+1$ because $c<1$, so $2^{-m^2}\le\delta_m=2^{-cm/2-1}$ and $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$. Proof: `01-ladder.md`, Proposition 3.

With [[S43622]] this puts E$_2$ below the goal: [[S41800]] implies ESR implies E$_2$.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`, Proposition 3.

## History

- 2026-12-03 created by the coordinator to replace [[S44742]], whose sealed Statement names the card of Conjecture E$_2$ by an id that now belongs to another card (pull requests 141 and 142 were merged with the same ids S44540 to S44543; the cards of 142 moved to S44740 to S44743).
- 2026-12-03 status refereed, carried over from [[S44742]]. The proof (Proposition 3 of `01-ladder`) and the referee report (`attacks/auto-S41800-error-ladder/referees.md#03-referee-s44742`, verdict Correct, no fixes) were written for [[S44742]] when it had the id S44542. The report's check 6 quotes the Statement of the E$_2$ card, which is the Statement of [[S44741]]. No new referee read this card. The owner decides, by merging, whether the status carries over.
