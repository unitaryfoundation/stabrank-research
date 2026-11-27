---
id: S33344
aliases: [S33344]
kind: question
title: is lambda_gen > 1/2, i.e. does the subspace rank of C^2 (x) W_b (equivalently chi((|0>+t|1>) (x) W_b) for t outside Q(zeta_8)) grow with slope above 1/2?
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S33342]
related: [S32892, S32893, S0350, S0368, S32940]
proofs: []
referees: []
superseded_by:
tags: [W-state, magic-qubit, open, lower-bound]
lean:
statement_sha: 838753e6fb5422c9
---

## Statement

With $\sigma(b)$ and $\lambda_{\rm gen}$ as in [[S33342]]: are there $\varepsilon>0$ and $C$ with $\sigma(b)\ge(\frac12+\varepsilon)b-C$ for all $b$, i.e. is $\lambda_{\rm gen}>\frac12$?

## Description

The generic-qubit form of R1. By [[S33342]](a) it is equivalent to the slope of $\chi(\theta_t\otimes W_b)$ exceeding $\frac12$ for one, or every, $t\notin\mathbb Q(\zeta_8)$. It is necessary for the magic-qubit route to R1 ([[S33345]]: the $t=2$ slope of [[S32893]] is at most $\lambda_{\rm gen}$). It is cleaner than [[S32893]]: the span must contain the whole pencil $\mathbb C^2\otimes W_b$. By [[S33342]](d) a counterexample consists, up to $6e$ terms, of Schmidt-rank-2 terms $(I\otimes C_j)(|\Phi\rangle\otimes|0^{b-1}\rangle)$ with $C_j$ Clifford, the analogue of the round-52 wall [[S32940]]. Known: $\lceil b/2\rceil+1\le\sigma(b)\le2\lceil b/2\rceil$ and $\sigma(3)\in\{3,4\}$. Conjecture: $\sigma(b)=2\lceil b/2\rceil$. To reach R1 from here one also needs the rigid-coincidence statement that $t=2$ is not much cheaper than generic $t$ (route file, (O2)).

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Section 2 (O1).

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
