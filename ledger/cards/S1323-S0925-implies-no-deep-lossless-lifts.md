---
id: S1323
aliases: [S1323]
kind: theorem
title: S0925 (0/1 log law over all rank-attaining spans) implies S1322 (no deep lossless 0/1 lifts)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1320, S1321]
assumes: [S0925]
concludes: [S1322]
related: [S1000, S1324, S0627]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [reduction, 0/1-target, contraction, round29]
lean:
statement_sha: 7bbfbbb5c571bcf0
---

## Statement

If there is a constant $C$ such that $e^{\min}(V,t)\le C\log_2M$ for every stabilizer-spanned $V$ of dimension $M\ge2$ and every $t\in V\cap\{0,1\}^{2^n}$ with $\chi(t)=M$ ([[S0925]]), then with the same $C$, every $\tilde t\in\{0,1\}^{2^{n+k}}$ and every stabilizer contraction $c=\Phi_\varphi\tilde t$ with $\chi(c)=\chi(\tilde t)=M\ge2$ satisfy $e^{\min}(c)\le C\log_2M$ ([[S1322]]).

## Description

Two lines. $\tilde t$ has a rank-attaining span $\tilde V$ (any $M$-term decomposition spans one), and $e^{\min}(\tilde V,\tilde t)\le C\log_2M$ by the hypothesis. By [[S1320]](3), $\Phi\tilde V$ is a rank-attaining span of $c$ with $e^{\min}(\Phi\tilde V,c)\le e^{\min}(\tilde V,\tilde t)$, and $e^{\min}(c)\le e^{\min}(\Phi\tilde V,c)$ by definition ([[S0100]]). Contrapositive: lossless $0/1$ lifts of a family of integral vectors with $e^{\min}(c)/\log_2\chi(c)$ unbounded (for instance those of [[S0381]] on two-strand spans, if they lift for infinitely many $L$) refute [[S0925]].

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Corollary 2.5.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 3): both lines re-derived (a rank-attaining span of $\tilde t$ exists; S0925 is applied on $n+k$ qubits; [[S1320]](3); [[S0100]]); `assumes`/`concludes` checked, hypothesis not in `uses`. Description: the contrapositive now asks for an unbounded family (old: "one lossless $0/1$ lift of a family of deep integral vectors ... refutes"). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
