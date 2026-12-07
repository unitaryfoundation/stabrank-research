---
id: S46463
aliases: [S46463]
kind: conjecture
title: Conj FF (Friedrichs floor) - for r <= n/30 the Friedrichs gap between the container U_r and any span of k = o(n^2/log n) stabilizer states is at least 2^(-delta n), some delta < 0.1023
status: stated
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46460, S46461]
related: [S44260, S46462, S46464, S46465, S46466]
proofs: []
referees: []
superseded_by:
tags: [capture, conditioning, approximate-rank]
lean:
statement_sha: 70c13e5873945892
---

## Statement

With $U_r$ as in [[S46460]] and the Friedrichs gap $\mu$ as in [[S46461]]: there are $\delta<0.1023$ and a function $k(n)$ with $k(n)\ge n^{1+c}$ for some $c>0$ and $k(n)=o(n^2/\log n)$ such that, for all large $n$, every integer $r\le n/30$ and every span $V_2$ of at most $k(n)$ stabilizer states on $n$ qubits, $\mu(U_r,V_2)\ge2^{-\delta n}$.

## Description

By [[S46464]], FF gives mixed LOWCAP [[S46465]].

**Evidence for it.**
- $k=1$: true with $\delta=2/30+o(1)$ ([[S46462]]).
- One-basis containers and terms of small total support: true ([[S46466]]).

**Where it is stuck.** [[S46466]] writes $\mu$ as a product of distances. Each later distance is to $U_r+\mathrm{span}(s_{<j})$, which is no longer a container, so the affine fraction lemma of [[S46462]] does not apply.

**What a counterexample needs.** Cancellation between at least two terms, giving a vector of $V_2$ almost inside $U_r$ (`README.md#01-agent-mixed`, Section 5).

## Evidence

Proof file above, Sections 5 and 6.

## History

- 2026-12-07 stated by agent B (claim S44260, run 91, PR 192).
