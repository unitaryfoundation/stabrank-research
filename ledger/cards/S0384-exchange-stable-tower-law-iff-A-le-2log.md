---
id: S0384
aliases: [S0384]
kind: proposition
title: the exchange-stable tower law e <= 2 log2 |W_(e-1)| is equivalent to A(M) <= 2 log2 M
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0381, S0150, S0151, S0144, S0164]
related: [S0171, S0131, S0132, S0187, S0125]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: [attacks/round37-referee/referee-R08.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice]
statement_sha: d25d006729d22c75
---

## Statement

The following are equivalent: (i) every exchange-stable ([[S0150]]) rank-attaining decomposition of an integral vector with depth $e\ge1$ satisfies $e\le2\log_2|W_{e-1}|$ ($W_{e-1}$ the deep web, [[S0164]]); (ii) $A(M)\le2\log_2M$ for every $M\ge2$.

## Description

The corrected ($e^{\min}$) form of [[S0171]], whose literal form is refuted by [[S0383]]. (ii)$\Rightarrow$(i) by [[S0151]] (the deep web of an exchange-stable decomposition is exchange-stable for its sum, with depth equal to its own lattice depth); (i)$\Rightarrow$(ii) by [[S0381]]. With [[S0125]] (sieve tower, unrefereed) the constant 2 cannot be lowered. Note that the second clause of [[S0187]] ($a_{\max}\le\lfloor\log_2\dim V\rfloor+1$) contradicts [[S0125]] at $m=2$ ($\dim4$, $a_{\max}=4$) if [[S0125]] is correct.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §2, Proposition 2.3.

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R08.md`): Correct. (ii)$\Rightarrow$(i): S0151 on the deep web gives $e\le A(\lvert W\rvert)$, $\lvert W\rvert\ge2$. (i)$\Rightarrow$(ii): S0381 plus S0151, $\lvert W_{a-1}\rvert\le M$. Both sides are false by S0664; the equivalence stands
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
