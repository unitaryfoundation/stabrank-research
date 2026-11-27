---
id: S0381
aliases: [S0381]
kind: theorem
title: worst exchange depth at stabilizer rank M equals the worst lattice exponent A(M)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101, S0380, S0392, S4180]
related: [S0156, S0157, S0132, S0131, S0155, S0105, S0125, S0106]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: [attacks/round27-genericity/01-referee-A.md, attacks/round27-genericity/02-referee-B.md, attacks/round36-referee/referee-N67.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice]
statement_sha: 75035be32c0734d8
---

## Statement

For every $M\ge1$: $\sup\{e^{\min}(t):\ n\ge1,\ t\in\mathbb Z[i]^{2^n},\ \chi(t)=M\}=A(M)$, where $A(M)=\sup\{a_{\max}(V):V\ \text{stabilizer-spanned},\ \dim V=M\}$ ([[S0106]]). More precisely, for every stabilizer-spanned $V$ of dimension $M$ and every $t_0\in L_V$ there is $t\in\mathbb Z[i]^{2^n}$ with $\chi(t)=M$, $V$ the unique rank-attaining span of $t$, and $e^{\min}(t)=e^{\min}(V,t_0)$.

## Description

$\le$: $e^{\min}(t)$ is a minimum over rank-attaining spans $V'$ of $e^{\min}(V',t)\le a_{\max}(V')$. $\ge$: apply [[S0380]] to a lattice-maximal basis of $V$ and (an odd multiple of) a vector $t_0$ with $e^{\min}(V,t_0)=a_{\max}(V)$. So every stabilizer span is the unique rank-attaining span of generic integral vectors in each lattice class: minimality (hereditary rigidity, exchange-stability, full-rank carries) adds nothing to the worst case, and the universal exchange laws [[S0156]], [[S0157]] are equivalent to growth bounds on $A(M)$ ([[S0382]]). Any route to [[S0045]] through $e^{\min}$ must therefore use structure of the specific target $\mathbf 1_{\Lambda_5}$, or bound $A(M)$ itself.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §1, Theorem 1.4. Coordinator re-checked (2026-10-05 message).

Refereed 2026-10-06 by two independent referees (round 27, `attacks/round27-genericity/01-referee-A.md`, `02-referee-B.md`): **Correct** in both directions, including the "more precisely" clause (stated here without the route's "$t-ut_0\in L_S(V)$ for an odd integer $u$", which is also proved). Notes: any stabilizer basis of $V$ works in the ($\ge$) direction (lattice-maximality is harmless but unnecessary); the odd integer $u=\prod_xN(b_x)$ clears denominators and is a unit of $R$; the ($\le$) direction is [[S0100]]'s definition plus [[S0103]] on each rank-attaining span. Adversaries S0105, the deep chain (S0055/S0108), the sieve pair (S0182) and S0183 versus S0421 are all consistent (the theorems speak about perturbed targets, the adversaries about given ones).

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 round 27: `uses:` re-pointed from the question S0106 to the definition card S0392 (only the notation A(M) is used); S0106 kept in related.
- 2026-10-06 refereed Correct by referees A and B of round 27; status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N67.md`): Correct. Both inequalities and the "more precisely" clause re-derived. $u$ clears denominators, S4180 gives $e^{\min}\le a_{\max}$, and S0380 is applied only to the integral vector $ut_0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
