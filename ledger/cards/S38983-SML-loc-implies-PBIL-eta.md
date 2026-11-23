---
id: S38983
aliases: [S38983]
kind: theorem
title: SML_loc (S38982) implies PBIL_eta (S38980) with the same c0, eta, eps, m0; hence TG' by S38981
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600]
assumes: [S39100]
concludes: [S38980]
related: [S38763, S38981, S38762]
proofs: [attacks/round59-bk-star/10-shared-moves.md]
referees: []
superseded_by: S39101
tags: [reduction, W-tower, partial-block, move-law]
lean:
statement_sha: 14c8b2799489b844
---

## Statement

If Conjecture S38982 holds with constants $c_0,\eta,\epsilon,m_0$ and width function $r_0$, then Conjecture S38980 holds with the same $c_0,\eta,\epsilon,m_0$.

## Description

Proof. Fix $m,j,c$ as in S38980, and take $B$, $r$, $M$ from S38982. The nonzero $Mb$ are stabilizer states. They span a space that contains $M(\Psi\otimes W_c)=\kappa\,\Psi\otimes W_{c-r}$ with $\kappa\ne0$, and a basis of that space can be chosen among them (S38600). So
$$f(c-r)\le\dim\mathrm{span}\{Mb\}\le|B|-c_0rg/m=f(c)-c_0rg/m.$$
Finally $1\le r\le r_0(m)\le\frac m4\le c-1$. $\square$

The same argument as S38763(b), with the width bound and the stall hypothesis carried along.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.1.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S39101 (referee).
