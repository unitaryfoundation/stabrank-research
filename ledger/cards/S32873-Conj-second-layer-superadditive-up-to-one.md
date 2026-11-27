---
id: S32873
aliases: [S32873]
kind: conjecture
title: superadditivity up to one - chi(D^(a+b)_2) >= chi(D^a_2) + chi(D^b_2) - 1 for all a, b >= 7
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
related: [S0320, S0371, S32874, S32875, S32860]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, open]
lean:
statement_sha: c7f641fd62968595
---

## Statement

For all $a,b\ge7$, $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-1$.

## Description

With $\chi(D^7_2)\ge5$ ([[S0371]]) it gives slope $\ge\frac47$ ([[S32874]]). The form with $a,b\ge2$ holds at every cell with $a+b\le10$ except $(3,7)$ (from [[S0371]], monotonicity and [[S32860]]; $(3,3)$ is tight, $\chi(D^6_2)=3$), and no known value violates it. A sufficient condition is the direct-sum form $\chi(\delta_{a,2}\oplus\delta_{b,2})\ge\chi(D^a_2)+\chi(D^b_2)-1$, since $\Pi_{+Z^A}\delta_{a+b,2}=\delta_{a,2}\oplus\delta_{b,2}$; that form is false at $(3,3)$ ([[S32875]]). Compare the upper bound $\chi(D^{2m}_2)\le2\chi(D^m_2)+\gamma(m,m)$ of [[S0320]]. For any constant $C$ in place of $1$ the same argument gives the dichotomy "$\chi(D^m_2)\le\frac m2+C$ for all large $m$, or [[S32867]]".

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
