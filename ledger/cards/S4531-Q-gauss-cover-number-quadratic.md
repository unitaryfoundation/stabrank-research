---
id: S4531
aliases: [S4531]
kind: question
title: Q - is the Gauss cover number of phases at least of order n squared
status: stated
priority: parked
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4476]
assumes: []
concludes: []
related: [S4474, S4455, S4517, S4518]
proofs: []
referees: []
superseded_by:
tags: [question, full-support, annihilator]
lean:
statement_sha: 077a8e9511fc4281
---

## Statement

Is $\mathrm{cov}(n)\ge cn^2$ for some $c>0$, with $\mathrm{cov}(n)$ the Gauss cover number of [[S4476]]?

## Description

S4476 gives $\mathrm{fs}(|0^n\rangle)\ge\mathrm{cov}(n)$ and $\lceil n/2\rceil+1\le\mathrm{cov}(n)\le0.66n^2+O(n)$. A yes gives a log-free quadratic bound by an argument that is not an uncertainty principle. A cover of size $o(n^2)$ would end the annihilator test. Either way no annihilator test passes order $n^2$.

## Evidence

`attacks/round39-fullsupport/L03-report.md`.

## History

- 2026-10-31 created in round 39 by the coordinator from the next step of line L03.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
