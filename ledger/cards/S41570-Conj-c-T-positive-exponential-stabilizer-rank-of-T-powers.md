---
id: S41570
aliases: [S41570]
kind: theorem
title: Exponential exact stabilizer rank of T powers (Liu-Zhou), c_T > 0
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0300, S41565, S41569]
related: [S0023, S0006, S0304, S0308, S41565, S41574, S41809, S41810]
proofs: [attacks/round65-exponent/liu-zhou-source-check.md, "https://hexagonmath.org/pdf/2611.01073v1"]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/04-referee-S41570.md]
superseded_by:
tags: [T-state, lower-bound, exponent, round64]
lean:
statement_sha: b84830210d4a0551
---

## Statement

$c_T>0$ ([[S0300]]). Equivalently, there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$.

## Description

Bravyi, Smith and Smolin posed this conjecture in Phys. Rev. X 6, 021043 (2016), Section II. The two forms in the statement agree because $c_T=\inf_{n\ge1}n^{-1}\log_2\chi(T^{\otimes n})$ ([[S0300]]). The ledger's explicit lower bound is [[S41809]]. The upper bound is $c_T\le\log_2(3)/4$ ([[S0006]]).

Positivity is equivalent to $\chi(D^{2m}_m)=2^{\Omega(m)}$ for the middle Dicke layer ([[S0304]]) and to exponential rank for the tensor powers of some, or every, non-stabilizer state on boundedly many qubits ([[S0308]]). The consequences for other Dicke layers appear in [[S41574]].

Liu and Zhou derive positivity from the three spectral-geometry results [[S41562]], [[S41563]] and [[S41564]]. The witness is [[S41565]] and the transfer is [[S41569]]. The earlier conditional route from #ETH (Huang, Newman and Szegedy) is recorded in the project notes.

## Evidence

Liu and Zhou, Theorem 1 (November 25 preprint). The strict-gap witness and the transfer give the lower bound for every $n$. See `attacks/round65-exponent/liu-zhou-source-check.md`. The goal for a better explicit exponent is [[S41810]].

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`.

A claimed Lean 4 proof of this statement, and of the same bound for every non-stabilizer qubit vector, is at `github.com/jackryan225/exponential-stabilizer-rank` (November 2026, not peer reviewed). `attacks/auto-S41570-lean-route/01-lean-route-report.md` is a reading of its sources, with no build reproduced. By that reading: the Lean statement matches this card and [[S0001]]; the route uses the same three ingredients as Liu and Zhou, with the planar prices ([[S41562]], in a stronger packaging) as its one hypothesis and the extension and midpoint steps taken from OpenAI's Lean library; and the tripartite normal form [[S41567]] is replaced by an elementary lemma. The report also records that the hypothesis is strong enough to imply a lower bound $\omega\ge3/\sqrt2$ on the exponent of matrix multiplication in OpenAI's own development, so this card stands or falls with a claim of that strength.

## History

- 2026-11-26 created while carding Liu–Zhou. Searched before stating: the object index of [[S0300]] and the `t-state` tag page of [[S0001]] hold no card with this statement.
- 2026-11-27 Settled by Liu–Zhou, Theorem 1, via [[S41565]] and [[S41569]].
- 2026-12-02 Evidence: pointer to a reading of the claimed Lean proof (`attacks/auto-S41570-lean-route/01-lean-route-report.md`). No status change: no build was reproduced and the hypothesis is unverified here.
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/04-referee-S41570.md`, fresh-context subagent, agent B's pull request 28): Correct given [[S41565]] and [[S41569]]; the finite-$n$ form follows from the infimum characterization in [[S0300]]. The OAI26 inputs under [[S41565]] are checked separately (pull request 26). Status set to refereed.
