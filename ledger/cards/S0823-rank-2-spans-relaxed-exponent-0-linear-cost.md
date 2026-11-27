---
id: S0823
aliases: [S0823]
kind: proposition
title: every 2-dimensional stabilizer span has relaxed lattice exponent 0 after adding at most dim/2 + 2 states
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0822, S4181]
related: [S0183, S0746, S0741]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [relaxed, rank-2, ladder, round29]
statement_sha: df39b8d3916514cf
---

## Statement

Let $V=\mathrm{span}(\tau_1\mathbf 1_{A_1},\tau_2\mathbf 1_{A_2})$ be spanned by two independent stabilizer states. There is a stabilizer-spanned $V'\supseteq V$ with $\dim V'\le\lfloor\dim A_1/2\rfloor+4$ and $L_V\subseteq L_S(V')$.

## Description

By [[S0110]] (with its referee fix F1: same flat and ratio $\pm(-1)^\ell$, $\ell$ affine, has $L_S=L_V$), nothing is needed unless $A_1=A_2$ with a non-affine ratio; then $L_V=L_B+Ru$ with $u=\tau_1\mathbf 1_{\{q=c\}}$ (real ratio $\pm(-1)^q$) or $u=\tau_1(1-\omega)/\varpi=-i\tau_1\mathbf 1_{\{\lambda=1\}}+(1-i)\tau_1i^\lambda\mathbf 1_{\{q=1\}}$ (ratio $\omega=i^\lambda(-1)^q$, $\lambda\ne0$); the ladder [[S0822]] expresses $u$ integrally with at most $r+2$ states. So $A(2)=2$ costs nothing in the relaxed problem beyond a linear number of dimensions.

## Evidence

`attacks/round29-depth/11-enlargement.md` Corollary B5.2.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 4): all cases of S0110 including F1; generator $u=(s_1-s_2)/\varpi\notin L_B$ in case (ii); formula for $u$ re-derived and checked pointwise (`scripts/r29_18_sieve.py`); dimension count $\le\lfloor\dim A_1/2\rfloor+4$. `uses` + S0101; Description mentions F1. Status set to refereed.
- 2026-10-30 Edge S0110 re-pointed to S4181: the route's case (ii) at constant $\lambda$ moves to clause (iii) or (iv) after rescaling $s_2$; Statement unaffected; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Minor. Route's case (ii) mishandles constant $\lambda\ne0$ (there $L_V\ne L_B+Ru$); [[S4181]](iii) with $\gamma\in\mu_4$ repairs it. Count $r+4$ and the formula for $u$ check. |
- 2026-10-31 Per attacks/round36-referee/referee-N55.md, S0101 is not invoked, since $L_V\subseteq L_S(V')$ comes from explicit generators.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
