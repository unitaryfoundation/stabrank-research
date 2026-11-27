---
id: S1760
aliases: [S1760]
kind: computation
title: the 10-point quadric 1_{Lambda_2 u Lambda_3} on F_2^4 has chi = 2, a unique optimal decomposition and e_min = 2 - a third e_min = 2 class missing from S0589
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0100, S0101, S0180, S0181, S0373, S1429]
related: [S0589, S1860, S0182, S0925]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_base.py, scripts/r30_08_run.py]
referees: [attacks/round30-structure/13-referee-08.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, classification, correction]
statement_sha: a3d033f420018dba
---

## Statement

On $\mathbb F_2^4$ let $t=\mathbf 1_{\{e_2(x)=1\}}=\mathbf 1_{\Lambda_2\cup\Lambda_3}$ ($10$ points; $e_2(x)=\binom{|x|}2\bmod2$). Then $\chi(t)=2$, $t$ has exactly one optimal decomposition $t=\frac12\mathbf 1-\frac12(-1)^{e_2}$, its span $V$ has $\lvert\Sigma(V)\rvert=2$ and $L_V/L_S(V)\cong R/\varpi^2$, so $e^{\min}(t)=2$. The same holds for every set affinely equivalent to it, e.g. $\mathbf 1_{\Lambda_1\cup\Lambda_2}=\mathbf 1_{\{e_1+e_2=1\}}$. Consequently the clause of [[S0589]] "exactly two $AGL(4,2)$-classes have $e^{\min}=2$" is false: at least three classes do ($u'\otimes u'$, $\{|x|\le2\}$, and this one).

## Description

[[S0589]] enumerated spans only for the 11 classes with $\chi=3$ and assigned $e^{\min}=0$ to the $\chi\le2$ classes. This class has $\chi=2$ and only the "degree-2 indicator on its affine hull" shape: it is neither $A_2\setminus A_1$ ($10$ is not a difference of powers of $2$ with the right containment) nor $A_1\triangle A_2$ (sizes $8+2$ disjoint would need a hyperplane containing the complement $\{0\}\cup\Lambda_3\cup\Lambda_4$ of $\Lambda_1\cup\Lambda_2$, impossible; flats of sizes $8$ and $4$ meet in $0$, $2$ or $4$ points). Its unique decomposition is the sieve pair on the whole cube. All other clauses of S0589 (every $0/1$ target on $\le4$ qubits has $\chi\le3$; every rank-attaining span has depth $\le2$) are untouched, and the remaining $\chi=2$ classes were not re-checked here except the symmetric ones (route file Section 4.0: among the 15 symmetric $\chi=2$ targets on $4$ qubits exactly $\Lambda_1\cup\Lambda_2$ and $\Lambda_2\cup\Lambda_3$ have $e^{\min}=2$).

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Proposition 2.1 and Section 3.3.
- Two independent exact computations: the exhaustive 4-qubit enumerator `scripts/r30_08_base.py 4` (route 41's double-quotient method `r29_41_rank3.run`, complete for $\le3$ terms) finds exactly one $2$-term decomposition; the slice-lemma lifts of the exhaustive 3-qubit lists through all four symmetric slices (`scripts/r30_08_run.py` on `r30_08_base3.pkl`, S0373(4)) find the same single decomposition; depth by `r29_22_lib.depth` (`r26_04_amax` Smith forms): exps $[0,2]$, $e^{\min}(V,t)=2$.

- Referee (round 30 route 13, `attacks/round30-structure/13-referee-08.md` Section (b)): hand proof via [[S0181]]: $\chi=2$ by its converse (degree-2 indicator on $\mathbb F_2^4$); no type (N) or (X) decomposition of [[S0180]] exists for $|S|=10$, $m(S)=2$, so $e^{\min}=2$. Own exhaustive rank-2 enumeration (`scripts/r30_13_base.py sym`, all 36720 rays): one decomposition. Own $AGL(4,2)$ classification (`scripts/r30_13_base.py agl`): 32 classes, this is the only $\chi\le2$ class with $e^{\min}=2$. Replacement of S0589: [[S1860]].

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`); `uses` gains S0180, S0181 (the hand proof) and drops S0589 (to be deprecated; moved to `related`). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
