---
id: S4473
aliases: [S4473]
kind: proposition
title: The lattice of full-support phases sees the F2-degree of a target, and a log law for that lattice gives exponential full-support rank
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100, S4470]
assumes: []
concludes: []
related: [S2107, S1481, S1485, S4260]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T05.md]
superseded_by:
tags: [round39, full-support, single-flat, conditional, degree]
lean:
statement_sha: a8d2829e69b24ebc
---

## Statement

For a subspace $V\subseteq\mathbb Q(i)^{2^n}$ spanned by $\mu_4$-valued full-support Clifford phases, let $L_{\rm fs}(V)$ be the $R$-span of all such phases in $V$, and $L_V$ as in S0100. If $f\in L_V$ has non-zero reduction $\bar f$ modulo $\varpi$ and $\varpi^ef\in L_{\rm fs}(V)$, $e\ge0$, then $e\ge\deg_{\mathbb F_2}\bar f$. If moreover $\varpi^{2\lceil\log_2M\rceil}L_V\subseteq L_{\rm fs}(V)$ holds for every span $V$ of $M$ independent such phases and all $M$, then every $f\in R^{2^n}$ with $\bar f\ne0$ has $\mathrm{fs}(f)>2^{\lceil\deg\bar f/2\rceil-1}$.

## Description

This corrects Fact 6 of the round 39 brief. S2107 bounds $L_V/L_S(V)$, where $L_S(V)$ contains every stabilizer state of $V$. If $\delta_0\in V$ then $\delta_0\in L_S(V)$, so S2107 places no constraint on it: on $\mathbb F_2^n$ the $2^n$ characters have $a_{\max}=0$ and basis exponent $2n$. The implication "S2107 gives $\mathrm{fs}(f)\ge2^{\deg f/2}$" has no derivation; the form that does imply it is the hypothesis here, for the lattice of full-support phases. The hypothesis is consistent with the sieve tower and with the spread span of S4471, where the larger lattice brings the depth of $\delta_0$ down from $6$ to $4$. Proof: S4470(3) with $h=f$, then $2\lceil\log_2M\rceil\ge\deg\bar f$ for $M=\mathrm{fs}(f)$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 3, Proposition 3.1.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T05.md`): Correct. Clause 1 is the coefficient comparison, valid for dependent families; clause 2: a minimal decomposition is independent, has $\mathbb Q(i)$ coefficients, so $2\lceil\log_2M\rceil\ge\deg\bar f$, and the integer step gives 
- 2026-10-31 With S4532 the hypothesis at constant 2 fails for large tensor powers: at $t=6$, $M=7^6$ has $2\lceil\log_2M\rceil=34<36$. The implication stays true.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
