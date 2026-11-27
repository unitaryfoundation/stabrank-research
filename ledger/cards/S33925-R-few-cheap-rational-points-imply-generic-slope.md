---
id: S33925
aliases: [S33925]
kind: theorem
title: reduction - if at most C non-stabilizer Q(i)-points phi have kappa_phi(b) <= ceil(b/2) + k for all b and all k <= eps_0 b, then sigma(b) >= min(B + eps_0 b, (1 + 1/(C+5)) B), so lambda_gen > 1/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33924]
assumes: [S33927]
concludes: [S33344]
related: [S33342, S33461, S33120]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/48-referee-43.md]
superseded_by:
tags: [W-state, magic-qubit, pencil, reduction]
lean:
statement_sha: f5959652a6c263ec
---

## Statement

Assume [[S33927]] with constants $C,\varepsilon_0$. Then for every $b\ge3$, $\sigma(b)\ge\min\big(\lceil b/2\rceil+\varepsilon_0b,\ (1+\frac1{C+5})\lceil b/2\rceil\big)$. In particular the answer to [[S33344]] is yes.

## Description

Let $\sigma(b)=B+e$. If $e-1>\varepsilon_0b$ or $e\ge B$ there is nothing to show. Otherwise the last clause of [[S33924]] gives $B-5e+6\le C(e-1)$, so $e\ge(B+C+6)/(C+5)$. Points are counted, not Clifford classes; a class has at most $24$ points and $\kappa$ is constant on it ([[S33120]], Fact 0). The hypothesis is a sufficient condition only: [[S33344]] does not obviously imply it.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Reduction 43.7.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/48-referee-43.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
