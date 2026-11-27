---
id: S4502
aliases: [S4502]
kind: theorem
title: A full-support lower bound on a positive fraction of B bounds chi; the median of fs over B is within a factor 4 of chi
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2322, S4260, S4500]
assumes: []
concludes: []
related: [S4501, S4503, S4504, S0622, S1125]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T11.md]
superseded_by:
tags: [walsh-hadamard, full-support, transfer, generic, round39]
lean:
statement_sha: f162aff7e4da9fab
---

## Statement

Let $\psi:\mathbb F_2^n\to\mathbb C$ be nonzero, $\mathcal F$ a universal family as in S4500, and $\mathcal B_0\subseteq\mathcal F$ of density $\delta>0$, with multiplicity. Then
$$\chi(\psi)>\frac\delta2\min_{B\in\mathcal B_0}\chi_{\mathrm{fs}}(H_u^{\otimes n}D_B\psi),$$
and the median of $\chi_{\mathrm{fs}}(H_u^{\otimes n}D_B\psi)$ over $B\in\mathcal F$ lies in $[\chi(\psi),4\chi(\psi)-1]$.

## Description

Markov on S2322, in the form of S4500: for $M=\chi(\psi)$ and $X(B)=\sum_l2^{t_l(B)}$, $\mathbb EX<2M$ and $\chi_{\mathrm{fs}}\le X$. So the quantifier $\min_B$ in S4260 can be replaced by "for a positive fraction of $B$", and $B$ may be assumed generic: a uniformly random graph at $k=2$, or any property of density $\Omega(1)$. Conversely a bound at one atypical $B$, such as $B=0$, does not transfer.

With alt-universal families (S4501) the same holds with $3$ for $2$ and $6\chi(\psi)-1$ for $4\chi(\psi)-1$.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 2 (Theorem 2.1).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T11.md`): Minor. Markov and median hold under every median convention. Description's check $\chi_{\mathrm{fs}}=2^{\dim\ker B}$ for $|+^n\rangle$ is false ($n=2$, $B=0$ gives $2$); repaired below. Statement unaffected. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
