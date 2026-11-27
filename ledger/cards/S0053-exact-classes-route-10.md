---
id: S0053
aliases: [S0053]
kind: theorem
title: exact classes: multiplicity <= 2, peelable, no extra F2-dependence give Omega((n/log n)^5)
status: refereed
priority: archived
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047, S4170, S4234]
proofs: [attacks/round24-k5/10-exact.md]
referees: [attacks/round24-k5/11-referee-10.md, attacks/round36-referee/referee-N39.md]
tags: [exact, Dicke, class-theorem]
statement_sha: bbe973220704f1e5
---

## Statement

An exact decomposition of $\mathbf 1_{\Lambda_5}$ needs $\Omega((n/\log n)^5)$ pieces if any of the following holds: multiplicity $\le2$ off $U$ (Prop 10.3, depth $\le2$); the high pieces are peelable from private roots (Prop 10.4, includes the $K=3$ doubling chain); the system has no extra $\mathbb F_2$-dependence (Prop 10.5, Smith normal form).

## Description

In the exact setting leakage, near-kernels, conditioning, silent points, padding and GPC are vacuous, and every class theorem reduces to a depth bound. Referee 11: Correct; fixes: Lemma 10.0(b) odd denominators (use $\mathbb Z[i]_{(1+i)}$), Cor 4.4/4.5 need a column basis, decoration depth $\ge2L-v(b)$, Prop 10.8 assumptions. Multi-level peeling gives only two usable levels (Prop 10.11); odd primes give nothing (Prop 10.12: Clifford Gauss sums are units at odd $p$).

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 11 on 10).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Minor. Props 10.3, 10.4, 10.5 and Thm 10.1(1) checked. Repairs: $T$ unsealed, odd denominators, coefficients in $\mathbb C$. |
- 2026-10-30 Lemma 4.1 and Theorem 4.2 at $k=5$ are S4170(1),(4); attacks/round36-referee/Y1-report.md.
- 2026-10-30 Referee N39: the class theorems apply Theorem 10.1(1) to off-$U$ solutions, which is S0054, not S0052. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Takes Thm 10.1(1) on off-$U$ solutions, clause 2(i) of S4234; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
