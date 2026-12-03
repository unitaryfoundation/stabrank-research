---
id: S43622
aliases: [S43622]
kind: theorem
title: reduction - the goal S41800 implies ESR (S43620) for every c in (0, theta), because chi_delta is non-increasing in delta
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42132-fidelity-descent
uses: [S0040]
assumes: [S41800]
concludes: [S43620]
related: [S43621, S42132]
proofs: [attacks/auto-S42132-fidelity-descent/README.md#01-flr-to-esr]
referees: [attacks/auto-S42132-fidelity-descent/referees.md#03-referee]
superseded_by:
tags: [reduction, approximate-rank, T-state]
lean:
statement_sha: bdac9267e0b7a95d
---

## Statement

If [[S41800]] holds with constants $\delta_0\in(0,1)$ and $\epsilon>0$, then for every $c\in(0,\theta)$, $\theta=\log_2(1/\cos^2\frac\pi8)$, $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon/2}$ for all sufficiently large $m$, where $\delta_m=2^{-cm/2-1}$; in particular Conjecture ESR ([[S43620]]) holds.

## Description

$\chi_\delta$ is non-increasing in $\delta$ ([[S0040]]: capturing $1-\delta^2$ gets easier as $\delta$ grows). For large $m$, $\delta_m<\delta_0$, so $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{\delta_0}(T^{\otimes m})\ge m^{2+\epsilon}>m^{2+\epsilon/2}$. So ESR is a necessary condition for the goal, and refuting ESR refutes [[S41800]]. Proof: the proof file, Proposition 3.

## Evidence

Proof file, Proposition 3.

## History

- 2026-12-02 created by agent D (claim PR #118, ids S43620-S43659).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S42132-fidelity-descent/referees.md#03-referee`.
