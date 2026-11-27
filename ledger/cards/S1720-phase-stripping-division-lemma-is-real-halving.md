---
id: S1720
aliases: [S1720]
kind: lemma
title: phase stripping - phases cost 3(n/2+1) states per piece, so the division lemma is equivalent to the real halving lemma for flat counts
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0820, S0822, S0986]
related: [S0985, S0987, S0988, S0989, S1721, S1725]
proofs: [attacks/round30-structure/06-log-enlargement.md]
referees: [attacks/round30-structure/14-referee-06.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [integral-rank, division, phases, round30]
statement_sha: 1059ea720eac05a0
---

## Statement

(i) Let $h=\sum_{l\in I}\tau_l\mathbf 1_{A_l}$ be a sum of stabilizer states on $n$ qubits with unit coefficients and $c=\sum_{l\in I}\mathbf 1_{A_l}$. Then $\varpi\mid h$ iff $c$ is even, and in that case
$$\frac h\varpi=\sum_{l\in I}\frac{\tau_l-1}{\varpi}\mathbf 1_{A_l}-i\varpi\,\frac c2,\qquad\chi_R\Big(\frac{\tau_l-1}{\varpi}\mathbf 1_{A_l}\Big)\le3\big(\lfloor\dim A_l/2\rfloor+1\big),$$
so $\chi_R(h/\varpi)\le3(\lfloor n/2\rfloor+1)|I|+\chi_R(c/2)$. (ii) For $P:\mathbb N\to\mathbb R_{\ge1}$ let $\mathrm{HL}(P)$ be: for all flats $A_1,\dots,A_K$ of $\mathbb F_2^n$ with $c=\sum_l\mathbf 1_{A_l}$ even, $\chi_R(c/2)\le P(n)K$. Then $\mathrm{HL}(P)\Rightarrow\mathrm{DL}(P+3\lfloor n/2\rfloor+4)$ and $\mathrm{DL}(P)\Rightarrow\mathrm{HL}(P^2)$, with DL as in [[S0986]]. The same holds for the weak forms with bound $(nK)^C$, with $C\mapsto C+2$ and $C\mapsto C^2+C$ ($n,K\ge2$).

## Description

$h=\sum_l(\tau_l-1)\mathbf 1_{A_l}+c$ with $\tau_l-1\in\varpi R$ pointwise, and $c/\varpi=(2/\varpi)(c/2)=-i\varpi(c/2)$. Pointwise $(\zeta-1)/\varpi\in\{0,i,i-1,-1\}$, and each set $\{x\in A_l:\tau_l(x)=\zeta\}$ is a quadric level set on a flat, so the ladder [[S0822]] applies to each of the three nonzero values. HL$\Rightarrow$DL is S0986(i) plus (i); DL$\Rightarrow$HL applies DL twice ($c\to c/\varpi\to c/2=(i\,c/\varpi)/\varpi$).

So the division lemma [[S0985]] has nothing to do with phases: they cost $O(n)$ states per piece, additively, and the whole question is how expensive the real halving $c\mapsto c/2$ of an even flat count is. Route 19 ([[S0987]]) had treated the phased intersections $A_l\cap\{\tau_l=\zeta\}$ as products of quadric level sets, entangling DL with [[S0834]]; this lemma shows that is unnecessary. The only known lower bound on HL is [[S0988]] ($\chi_R(c/2)\ge\rho_2(e_2)$). Known cases of HL: [[S0987]](c),(d); multiplicity $\le3$: [[S1721]].

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Lemma B1, Corollary B2. Identity checked exactly on random phased exact $2$-covers (Gaussian-integer arithmetic): `uv run --with numpy python scripts/r30_06_check.py 5 10 3 1` and `... 6 6 2 7`.

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 refereed Correct by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`, S1720 section). Re-derived: the pointwise values of $(\zeta-1)/\varpi$; $c/\varpi=-i\varpi c/2$; each phase level set is a quadric level set on a flat (ladder S0822); both directions of (ii) with their constants, $P+3\lfloor n/2\rfloor+4$ and $P^2$, and the weak-form exponents $C+2$ and $C^2+C$. `scripts/r30_06_check.py` was re-run. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Correct. The identity, unit arithmetic, three ladders, both HL/DL implications and both weak exponents re-derived. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
