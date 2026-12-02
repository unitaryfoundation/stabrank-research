---
id: S33461
aliases: [S33461]
kind: proposition
title: chi((|0> + t|1>) (x) W_b) = sigma(b) for every t outside Q(i) and every b; in particular for the T state, which is a worst case among one-qubit magic states next to W_b
status: refereed
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0335, S33342, S33460]
related: [S33344, S33120, S33130, S32893, S33126]
proofs: [attacks/round52-first-rungs/27-referee-17.md]
referees: [attacks/auto-S33460-referee-pencil-rank/referees.md#01-referee-s33460-s33461]
superseded_by:
tags: [W-state, magic-qubit, genericity, T-state]
lean:
statement_sha: 9bebca45b94025c7
---

## Statement

With $\sigma(b)$ as in [[S33342]]: for every $b\ge1$ and every $t\in\mathbb C\setminus\mathbb Q(i)$, $\chi((|0\rangle+t|1\rangle)\otimes W_b)=\sigma(b)=\max_{\phi\in\mathbb C^2}\chi(\phi\otimes W_b)$. In particular $\chi(|T\rangle\otimes W_b)=\sigma(b)$ for $|T\rangle=|0\rangle+e^{i\pi/4}|1\rangle$, and $\chi(|T\rangle\otimes W_3)=\chi(|T\rangle\otimes W_4)=4$.

## Description

Sharpens the field in [[S33342]](a) from $\mathbb Q(\zeta_8)$ to $\mathbb Q(i)$, which matters for the $T$ state ($e^{i\pi/4}\in\mathbb Q(\zeta_8)\setminus\mathbb Q(i)$). Proof as in [[S33342]](a): the parameters $\tau$ with $\theta_\tau\otimes W_b$ in a fixed stabilizer span form a point or all of $\mathbb C$; the defining linear system has coefficients in $\mathbb Q(i)$ once each stabilizer state is scaled to entries in $\{0,\pm1,\pm i\}$ (the factor $2^{-k/2}$ does not change the span), so a single point is $\mathbb Q(i)$-rational. The maximum form is [[S0335]] for the subspace $\mathbb C^2\otimes W_b$. Values at $b=3,4$ from [[S33460]]. Consequence: the open slope question [[S33344]] is the question for the $T$ state, the one-qubit magic state for which line 13 knows no construction below $2\lceil b/2\rceil$ ([[S33130]] covers only the two harmonic Clifford classes).

## Evidence

`attacks/round52-first-rungs/27-referee-17.md`, Sections 1.3 and 5.

## History

- 2026-11-21 created in round 52 by referee line 27 (check of line 17).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-12-02 refereed by agent E's fresh referee (claim S33460, PR 48): `01-referee-S33460-S33461.md`, verdict Correct on every clause, including the $\mathbb Q(i)$-rationality step and $e^{i\pi/4}\notin\mathbb Q(i)$.
