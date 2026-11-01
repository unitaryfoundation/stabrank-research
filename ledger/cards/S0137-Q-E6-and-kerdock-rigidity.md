---
id: S0137
aliases: [S0137]
kind: question
title: Q: rigidity and a_max of the E(6) gadget minus one phase, and functional dependence inside Kerdock sets
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0039, S0100, S0120, S0127]
related: [S0131, S0135]
proofs: []
referees: []
superseded_by:
tags: [exact, rigid, open, needs-computation]
statement_sha: 48ab0e49343e27cb
---

## Statement

(a) For the seven Clifford phases $s_1,\dots,s_7$ on $\mathbb F_2^6$ with $8\delta_0=\sum_jg_js_j$, $g_j\in\{1,2\}$ ([[S0039]], $E(6)\le7$): are the six-dimensional spans $V^{(j)}=\mathrm{span}(s_l:l\ne j)$ rigid, and what is $a_{\max}(V^{(j)})$ (bounded by $6\log_26-5$ via [[S0135]])? (b) In a maximal Kerdock set of quadratic forms on $\mathbb F_2^{d}$ ($d$ even), is some form a (nonlinear) function of the others, i.e. constant on the fibres of the joint level map of the rest? If not, Kerdock clusters have $a_{\max}\le2$ by [[S0127]].

## Description

The two candidates of the round 25 brief that could not be decided by pure reasoning. (a) removes the ray $\delta_0$ from the gadget span; the vector $8\delta_0-g_js_j\in V^{(j)}$ has integral coefficients and carries no depth, so any depth of $V^{(j)}$ would come from a different integral vector. (b) is the hypothesis of [[S0127]]; linear independence of the forms is known, functional dependence is a different notion. Both are finite computations once the user allows numerics.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Prop 4.7(2),(3).

## History

- 2026-10-02 created in round 25 by agent 02.
- 2026-10-31 S4542(4) settles the rigidity half of (a): only $V^{(6)}$ is rigid. The $a_{\max}$ half stays open.
