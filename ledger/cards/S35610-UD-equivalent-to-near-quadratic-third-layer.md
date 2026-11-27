---
id: S35610
aliases: [S35610]
kind: theorem
title: face-dimension target UD is global - padding makes it equivalent to chi(D^n_3) = Omega(n^2/log n); per-group form false
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33281, S34670, S35511, S35500, S35614, S35611]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, dimension, padding, normal-form]
lean:
statement_sha: e936b4350de3661e
---

## Statement

For $C\ge1$ let UD$(C)$ say: for every $K$-term decomposition $\delta_{n,3}=\sum_{t\in T}c_tt$ ($c_t\ne0$, $t$ stabilizer states), every $t\in T$ whose support contains a weight-3 string has $\dim(\operatorname{supp}t\cap\mathrm{Odd})\le C\sqrt{K\log_2K}+C$. (a) If UD$(C)$ holds for all large $n$, then $\chi(D^n_3)\ge\frac{(n-1-C)^2}{3C^2\log_2n}-3$ for all large $n$. (b) If $\chi(D^n_3)\ge c\,n^2/\log_2n$ for all large $n$, then UD$(C)$ holds for all large $n$ with $C=2/\sqrt c$. (c) For $n\ge4$ there is a set of four odd stabilizer states with coefficients whose sum vanishes on $\{x:|x|\equiv3\ (4),\ |x|\ge7\}$, is nonzero at $\mathbf 1_{\{1,2,3\}}$, and contains a term of odd-part dimension $n-1$ whose support contains $\mathbf 1_{\{1,2,3\}}$.

## Description

Padding: $Z^a\mathbf 1_{\mathrm{Odd}}=Z^a(|0\rangle\otimes\mathbf 1_{\mathrm{Odd}})+Z^a(|1\rangle\otimes\mathbf 1_{\mathrm{Even}})$ is a three-term relation among distinct odd stabilizer states, the first of dimension $n-1$ containing every triple; adding it to any decomposition (with $a$ chosen so that no term is duplicated) costs three terms. So any bound on one term's dimension in terms of the total size $K$ is a rank bound in disguise: UD is equivalent to a near-quadratic third layer, which is more than the $n^{3/2}$ the round-53 wave-3 brief derived from it, and still below the layer-2 threshold $n^2$ of [[S35511]]. For (c), add the relation to the one-term group $|\mathbf 1_{\{1,2,3\}}\rangle$. Consequence: local forms of the target must be per face (padding only shrinks atom faces) or existential ([[S35614]]).

Also noted in the route file: the brief's route "UD + [[S35500]]" does not apply as written, since S35500 sums over all terms realising a pattern, including terms that cover no triple.

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 2.1 (Proposition 2.1).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
