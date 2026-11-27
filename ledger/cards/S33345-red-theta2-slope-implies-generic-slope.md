---
id: S33345
aliases: [S33345]
kind: theorem
title: if chi((|0>+2|1>) (x) W_b) has slope above 1/2 (S32893 positive), then lambda_gen > 1/2 (S33344)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S33342]
assumes: [S32893]
concludes: [S33344]
related: [S32892]
proofs: [attacks/round52-first-rungs/17-fresh-attack-R1.md]
referees: [attacks/round52-first-rungs/27-referee-17.md]
superseded_by:
tags: [W-state, magic-qubit, reduction]
lean:
statement_sha: dc69272dcbf4f85d
---

## Statement

If there are $\varepsilon>0$ and $C$ with $\chi((|0\rangle+2|1\rangle)\otimes W_b)\ge(\frac12+\varepsilon)b-C$ for all $b$, then $\sigma(b)\ge(\frac12+\varepsilon)b-C$ for all $b$, with $\sigma$ as in [[S33342]].

## Description

Immediate from [[S33342]](a) at $t=2$: every span containing $\mathbb C^2\otimes W_b$ contains $\theta_2\otimes W_b$. Read contrapositively: if $\lambda_{\rm gen}=\frac12$, the route R1 $\Leftarrow$ [[S32892]] $\Leftarrow$ [[S32893]] is closed. So [[S33344]] must be settled first on that route.

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Theorem 17.3(e).

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/27-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
