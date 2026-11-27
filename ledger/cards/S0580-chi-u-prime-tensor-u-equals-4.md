---
id: S0580
aliases: [S0580]
kind: theorem
title: chi(u' tensor u) = 4 on five qubits (slice lemma plus the two spans of u' tensor u')
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0373, S0374, S0378, S0583]
related: [S0134, S0170, S0376, S0581]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md, attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [exact, tensor, slice-and-lift, sieve]
statement_sha: e3833d9cb49ad4ef
---

## Statement

Let $u'=\mathbf 1_{\{00,10,01\}}$ on two qubits and $u=\mathbf 1_{\{|y|\le1\}}$ on three qubits. Then $\chi(u'\otimes u)=4$.

## Description

Slicing on the first qubit of $u$ gives $u'\otimes u=|0\rangle(u'\otimes u')+|1\rangle(u'\otimes\delta_{00})$ with $\chi(u'\otimes u')=3$, so by the slice lemma [[S0373]](4) a $3$-term decomposition of $u'\otimes u$ would restrict to one of the two $3$-term decompositions of $u'\otimes u'$ ([[S0583]]) and lift it by Pauli twists $\mu_jP_ju_j$ ($\mu_j\in\{0\}\cup\mu_4$) to $u'\otimes\delta_{00}$. For each decomposition the three twist sets have $64$ vectors each; all $65^3$ combinations were tested exactly (hash matching and explicit loops, with positive controls): none works. With $\chi(u'\otimes u)\ge\chi(u'\otimes u')=3$ ([[S0378]]) and the product bound $\le4$, $\chi=4$. No 5-qubit enumeration is needed for the proof; an independent brute force (`scripts/r26_01_five.py upu 10` on the box `stabrank-r28`, orbit-reduced `rank_le3` over all 2423520 five-qubit rays, 2922 representatives, 4270 s on 10 processes) confirmed `no witness: chi(t) >= 4` without the slice lemma (log `attacks/round28-amax/data/r28_03_five_upu.log`). The theorem is the engine of [[S0581]] (sieve tower square) and settles the last restriction in the chain of [[S0378]] at $m=2$; [[S0376]] (product pieces need non-rigid factors) had shown that a 3-term decomposition would need a piece entangled across the cut.

## Evidence

`attacks/round28-amax/03-target-relative.md` §3 (Lemma 3.1, Prop 3.2, Theorem 3.3, §3.5); `scripts/r28_03_lift.py`, log `attacks/round28-amax/logs/r28_03_lift.log` (48 s); `scripts/r28_03_verify.py`, log `r28_03_verify.log`.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): slice-lemma argument re-derived; the $65^3$ lift test re-run with an independent script (`scripts/r28_06_spans.py`, 0 lifts for both decompositions, positive controls pass).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Correct. S0373(4) with $r=3$ on S0583's two decompositions. No lift, rechecked by hand: a bent ratio gives at least 5 nonzero points against 3. A separate 5-qubit log agrees. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
