---
id: S33803
aliases: [S33803]
kind: conjecture
title: TD - twist rigidity for diverse decompositions - if no Pauli of X-weight >= 4 stabilizes more than eps m terms of a decomposition of D^(m+1)_3, it has >= chi(D^m_3) + eps m terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33292, S33421, S33561, S33565, S33800, S33801, S33802, S33804, S33805]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, open]
lean:
statement_sha: d0d3a451d7571d2e
---

## Statement

There are $\epsilon>0$ and $m_1$ such that for every $m\ge m_1$ and every finite set $T$ of stabilizer states on $m+1$ qubits with $\delta_{m+1,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ in which, for every Hermitian Pauli operator $Q$ of $X$-weight at least $4$ and each $\lambda\in\{\pm1\}$, at most $\epsilon m$ elements $s$ of $T$ satisfy $Qs=\lambda s$, one has $|T|\ge\chi(D^m_3)+\epsilon m$.

## Description

The diverse case of twist rigidity. By [[S33800]] the hypothesis says that no twist of $X$-weight $\ge4$ in the lifting identity [[S33561]] is shared by more than $\epsilon m$ terms, at any coordinate; by [[S33801]] every optimal decomposition is diverse up to $\chi(D^{m+1}_3)-\chi(D^{m-3}_3)$ anyway, and [[S33802]] proves rigidity when the twists are few. TD with the dichotomy gives the quadratic third layer and $\chi(T^{\otimes M})=\Omega(M^2)$ ([[S33804]]). It is implied by IL3 in its $\epsilon m$ form ([[S33292]] gives the conclusion for every $T$), and it is about one Pascal step.

Every decomposition already satisfies (route file, Section 1.4): at most $|T|-\chi(D^m_3)$ terms with any fixed $x_i\equiv1$, and at most $|T|-\chi(D^{m-1}_3)$ with any fixed $x_i+x_j\equiv1$; for an optimal one all terms are odd ([[S0316]]). Barrier [[S33805]]: the fractional odd-Hamming system is diverse and satisfies every linear constraint used so far at total weight $n-2$, so TD needs a junk-cancellation argument, like HW [[S33565]]. Anchored twists (column classes; the shared twists of the known tiles) are allowed by the hypothesis; covering them too would need the skip-state bound SK of the route file (Section 1.5).

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Sections 1.4, 1.6 and 2.

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
