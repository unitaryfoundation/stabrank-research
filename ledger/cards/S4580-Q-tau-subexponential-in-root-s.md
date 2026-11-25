---
id: S4580
aliases: [S4580]
kind: question
title: Q - is the conditioning number tau(V) of a span of s full-support phases at most 2^(s^c) for some c < 1/2
status: stated
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4547]
assumes: []
concludes: []
related: [S0023, S0067, S0046, S2301, S2305, S2322, S4541, S4552, S4545, S4564]
proofs: []
referees: []
superseded_by:
tags: [question, conditioning, extent, full-support]
lean:
statement_sha: c2b98ec039e4cad3
---

## Statement

Is there $c<\frac12$ with $\tau(V)\le2^{O(s^c)}$ for every span $V$ of $s$ full-support phases, with $\tau$ as in [[S4547]]?

## Description

A yes gives the goal S0023. By [[S4547]](1) every vector of $V$ has $\xi\le\tau(V)$, so $\|P_V\phi\|^2\le\tau(V)F(\phi)$. Through the reduction of S2322, a list of $t$ stabilizer states with $\|P_VT^{\otimes n}\|^2\ge1-\delta^2$ then has $t\ge n^{1/c-o(1)}$, exact and robust.

The form with $\lambda^*(V)$ in place of $\tau(V)$ is false for every $c<1$ by S4541, which is why the superspace $W$ is needed. On product phases $\log_2\tau$ is polylogarithmic (S4545). A polynomial bound $\tau(V)\le s^a$ would give capture exponent $a$, and S4532 forces $a>2.137$; at $k=5$ the Dicke line needs $a<\frac52$. It is not known if $\tau$ is bounded by a function of $\xi_V$ and $s$.

## Evidence

`attacks/round40-conditioning/M01-report.md`.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **barrier**: pairwise-overlap and list-level heavy-Pauli leaf tests for $\lambda_{\min}$/$\lambda^*$ (`M01-report.md` Next step) provably fail across the entire sub-Gershgorin window $\mu = \omega(1/s)$ (`S40640`) and at heavy-Pauli fraction $h = O(s^{\alpha-1}) \ll s^{-1/2}$ (`S40641`); black-box SDP rounding from $\tau_{\mathrm{sdp}}(V) = \Theta_s(\xi_{\mathrm{fs}}(V))$ to $\tau(V)$ fails by factor $2^n/4$ (`S40642`).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **partial**: generalized `S4545` to arbitrary entangled block-product phase spans in local codes of dimension $D_{\mathrm{loc}}$ (`S40643`), proved $\tau_{\mathrm{sdp}}(V) \le s\,2^{4\sqrt{s\log_2(2s)}}$ (`S40642`), and wired `S4580` to `S39565` (`S40647`) and `S40648` (`S40650`).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **partial**: proved the first unconditional $n$-independent sub-exponential superspace healing bound for the Clifford-invariant stabilizer analogue $\tau_{\mathrm{stab}}(V) \le 4 \cdot 2^{6 s^{2/3}\log_2(2s)}$ (and $\le 2 \cdot 2^{2\sqrt{2}\sqrt{s\log_2(2s)\log_2 n}}$ via exact orthogonal telescoping, beating `S4462`'s $2^{\Theta(s\log s)}$ exponentially) (`S40887`); full-support transfer stalls on support-codimension growth along deep telescoping chains.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md` **partial**: `S2300`(2) code-merging reduction sharpens elementary $\tau_{\mathrm{stab}}(V)$ from $s^{2/3}\log s$ to $2^{(2\sqrt{2}+o(1))\sqrt{s}\log_2 s}$ and reduces full-support $\tau(V)$ to $n \le 2(s-1)\log_2(2s)$ qubits ([[S41160]]), while [[S41161]] proves exact-orthonormal $\dim_\perp \ge n$ at $s=2$, stabilizer-code complement covering floor $B \ge k$, code-merging + branching floor $2^{\Omega(\sqrt{s})}$, and the support-codimension obstruction blocking direct telescoping transfer to full-support $\tau(V)$.

## History

- 2026-10-31 created in round 40 by the coordinator from the replacement target of line M01.
