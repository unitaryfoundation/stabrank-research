---
id: S39101
aliases: [S39101]
kind: theorem
title: corrected SML_loc (S39100) implies PBIL_eta (S38980) with the same c0, eta, eps, m0; hence TG' by S38981
status: proved
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600]
assumes: [S39100]
concludes: [S38980]
related: [S38983, S38981, S38763, S38982]
proofs: [attacks/round59-bk-star/13-referee-10.md]
referees: []
superseded_by:
tags: [reduction, W-tower, partial-block, move-law]
lean:
statement_sha: acba6890dfebcf56
---

## Statement

If Conjecture S39100 holds with constants $c_0,\eta,\epsilon,m_0$ and width bounds $r_0(m)$, then Conjecture S38980 holds with the same $c_0,\eta,\epsilon,m_0$.

## Description

Proof. Fix $m\ge m_0$, $j$ and $c$ as in S38980, and take $B$, $r$, $M$ from S39100. Write $\Psi\otimes W_c=\sum_b\alpha_bb$. Then $\kappa\,\Psi\otimes W_{c-r}=\sum_b\alpha_bMb$ lies in the span of the nonzero $Mb$. These are stabilizer states, so a basis of that span can be chosen among them (S38600), and
$$f(c-r)\le\dim\mathrm{span}\{Mb\}\le|B|-c_0rg/m=f(c)-c_0rg/m.$$
Finally $1\le r\le r_0(m)\le\frac m4<\frac m2\le c-1$. $\square$

This is the proof of S38983, which is vacuous as written because S38982's width function cannot exist for $m\le7$. With S38981(b) it gives TG$'$ (S38190) with $\delta=\min\{\eta,c_0/4\}$. Each witness automatically has $r<\eta m/c_0$.

## Evidence

`attacks/round59-bk-star/13-referee-10.md` §1.2.

## History

- 2026-11-23 created in round 59 (wave 2) by referee 13, carrying S38983 to the corrected conjecture S39100.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
