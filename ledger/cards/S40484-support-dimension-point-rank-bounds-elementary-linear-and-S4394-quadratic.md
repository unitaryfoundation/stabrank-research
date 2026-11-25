---
id: S40484
aliases: [S40484]
kind: proposition
title: support-dimension point rank E_infinity(d) is at least ceil(d/2)+1 elementarily and at least d^2 / (32 log2(2d)) from S4394(A)
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S4271, S4394, S39561]
assumes: []
concludes: []
related: [S39784, S39720, S40485, S40486, S40489]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [AND, support-dimension, lower-bound, full-support, extent, NORM-BASED, round62]
lean:
statement_sha: d760da312e8fb551
---

## Statement

With $E'(w,\tau)$ as in [[S39561]] and $E_\infty(d)=\lim_{w\to\infty}E'(w,w-d)$ (the least number of stabilizer states, on any number of qubits $w\ge d$, each with computational support of dimension at least $d$, whose span contains $|0^w\rangle$):
- (a) (Elementary, non-NORM-BASED.) $E_\infty(0)=1$, $E_\infty(1)=2$, $E_\infty(d)\ge1+E_\infty(d-2)$ for all $d\ge2$, and hence $E_\infty(d)\ge\lceil d/2\rceil+1$ for every integer $d\ge1$.
- (b) (NORM-BASED.) For every integer $d\ge1$,
  $$16\,E_\infty(d)\log_2\big(2E_\infty(d)\big)\ \ge\ d^2,\qquad\text{and hence}\qquad E_\infty(d)\ \ge\ \frac{d^2}{32\log_2(2d)}.$$

## Description

Self-contained ledger-only proofs of both the elementary linear lower bound and the quadratic-over-log lower bound on $E_\infty(d)$ (previously cited in [[S39784]] and [[S39561]] only via uncarded round-51 notes). Clause (a) is purely algebraic/non-NORM-BASED: apply $\frac{I-P}{2}$ for an $X$-nontrivial stabilizer $P$ of one summand (killing that summand while dropping every other summand's support dimension by at most $1$) and restrict to a hyperplane missing the $X$-part of $P$ (dropping support dimension by at most $1$ more while preserving $|0\rangle$). Clause (b) is NORM-BASED: apply [[S4394]](A) with $t_0=w-d$ directly to $\Lambda_{\mathrm{fs}}(|0^w\rangle)\ge2^{w/2}$ ([[S4271]]), yielding $16s\log_2(2s)\ge d^2$ and $s\ge d^2/(32\log_2(2d))$ for every $d\ge1$ with no $O(1)$ error term.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.4 (Proposition 5).

## History

- 2026-11-25 created in round 62 by line 03.
