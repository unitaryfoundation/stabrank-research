---
id: S0583
aliases: [S0583]
kind: computation
title: u' tensor u' has exactly two rank-attaining spans, both rigid of depth 2; e_min(u' tensor u') = 2
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0100, S0101, S0374]
related: [S0375, S0378, S0580, S0584]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [exact, computation, tensor, exchange, 0/1-target]
statement_sha: aca03ac26059cd3c
---

## Statement

Let $u'=\mathbf 1_{\{x_0x_1=0\}}$ on two qubits and $a=u'\otimes u'=\mathbf 1_{\{x_0x_1=0=x_2x_3\}}$ on four qubits, so $\chi(a)=3$ ([[S0374]]). Then $a$ lies in exactly two $3$-dimensional stabilizer-spanned spaces, namely $\mathrm{span}(\mathbf 1,(-1)^{x_0x_1+x_2x_3},\delta_{1111})$ and $\mathrm{span}((-1)^{x_0x_1},(-1)^{x_2x_3},\delta_{1111})$, each containing exactly these three stabilizer rays, and
$$a=\tfrac12\mathbf 1+\tfrac12(-1)^{x_0x_1+x_2x_3}-\delta_{1111}=\tfrac12(-1)^{x_0x_1}+\tfrac12(-1)^{x_2x_3}+\delta_{1111}$$
are its only $3$-term decompositions. Both spans have Smith exponents $(0,0,2)$, $a_{\max}(V)=2$ and $e^{\min}(V,a)=2$; hence $e^{\min}(u'\otimes u')=2$.

## Description

Exact enumeration on 4 qubits (36720 stabilizer rays): $s_1$ over orbit representatives (under the setwise stabiliser of the support in $AGL(4,2)$, order 72) of the rays meeting the support, all rays grouped by their exact image modulo $\mathrm{span}(a,s_1)$; a brute-force run without symmetry gives the same two spans. The lattice depth is the order of $a$ in $L_V/L_S(V)$, computed from Smith forms over $R=\mathbb Z[i]_{(1+i)}$; by hand, $a=\frac12(g_1+g_2)\pm\delta_{1111}$ with $g_1\pm g_2\in2R^{16}$ and $\frac12(g_1+g_2)\notin Rg_1+Rg_2+R\delta_{1111}$. This is the first $0/1$ target of rank $3$ with $e^{\min}=2$, which gives $A_{01}(3)=2$ ([[S0584]]); the two decompositions are also the input of the slice-lemma computation that decides $\chi(u'\otimes u)=4$ ([[S0580]]).

## Evidence

`attacks/round28-amax/03-target-relative.md` Prop 3.2 and Theorem 2.4; scripts `scripts/r28_03_spans.py`, `scripts/r28_03_lift.py`, `scripts/r28_03_verify.py`; logs `attacks/round28-amax/logs/r28_03_lift.log`, `r28_03_verify.log`.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): independent ray enumeration, rank-2 exclusion, full enumeration over all 25245 rays covering 0000 (`scripts/r28_06_spans.py`, log `attacks/round28-amax/data/r28_06_spans.log`) reproduces exactly the two rigid spans; lattice data re-derived by hand. Note: $\chi(a)\ge3$ is the rank-2 exclusion, not [[S0374]] (which gives $\le3$).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
