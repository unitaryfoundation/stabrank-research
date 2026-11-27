---
id: S33128
aliases: [S33128]
kind: theorem
title: W-mass stability at bounded excess (S33123) implies chi(phi tensor W_b) - b/2 -> infinity for every non-stabilizer phi, gamma(3,b) - b/2 -> infinity and chi(D^n_2) - n/2 -> infinity
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0373, S0320, S32892, S33120]
assumes: [S33123]
concludes: [S32866]
related: [S32865, S32868, S33125]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, second-layer, magic-qubit, reduction]
lean:
statement_sha: 85406ed4c5e4ca6f
---

## Statement

If [[S33123]] holds, then for every qubit state $\phi$ that is not a stabilizer state, $\chi(\phi\otimes W_b)-\frac b2\to\infty$ as $b\to\infty$; consequently $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]).

## Description

Reduction card. Fix $K$ and let $T$ decompose $\phi\otimes W_b$ with $|T|\le\frac b2+K$, so $e=|T|-\lceil b/2\rceil\le K$. As in [[S33127]], the row $\langle0|$ is a family spanning $W_b$ of size at most $\frac b2+K$, whose mass is at most $2\sum_T2^{-\tilde d_s}\le12K$ by [[S33120]]; [[S33123]] makes the mass unbounded, a contradiction for $b$ large. Then $\gamma(3,b)\ge\chi((|0\rangle+2|1\rangle)\otimes W_b)$ ([[S32892]]) and $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]).

[[S32868]] already derives [[S32866]] from [[S32865]]; this card adds the $\gamma(3,b)$ and $\chi(\phi\otimes W_b)$ forms and needs only the mass form [[S33123]] (implied by [[S32865]], [[S33125]]).

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.6 (Theorem 6 (b)).

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
