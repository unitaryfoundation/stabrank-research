---
id: S35691
aliases: [S35691]
kind: theorem
title: reduction (corrects S35549) - S0338 (gamma(m,m) = Omega(m^2)) gives chi(W_m (x) W_m (x) W_m) >= c m^2, hence S34138 with every eps < 1
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0320]
assumes: [S0338]
concludes: [S34138]
related: [S35549, S33281, S35547]
proofs: [attacks/round53-pg/10-triple-product.md, attacks/round53-pg/14-referee-10.md]
referees: []
superseded_by:
tags: [W-state, product, reduction, third-layer]
lean:
statement_sha: 5f08133bb283a45e
---

## Statement

If S0338 holds, then there is $c>0$ with $\chi(W_m\otimes W_m\otimes W_m)\ge c\,m^2$ for all $m\ge1$. Consequently, for every $\epsilon$ with $0<\epsilon<1$, $\chi(W_m\otimes W_m\otimes W_m)\ge m^{1+\epsilon}$ for all large $m$, so S34138 holds.

## Description

Corrected form of S35549. That card claims S34138 with $\epsilon=1$, which needs $\chi(W_m^{\otimes3})\ge m^2$ for large $m$. Only $cm^2$ follows, and along this route $c\le c^{**}\le\lambda(1)=\frac12$. The proof is unchanged. The product bra $\langle1|_v\bigotimes_{u\ne v}\langle0|_u$ on the qubits of one block sends $W_m^{\otimes3}$ to $W_m\otimes W_m$, and stabilizer states to multiples of stabilizer states or $0$. So $\chi(W_m^{\otimes3})\ge\gamma(m,m)=\chi(W_m\otimes W_m)$. By S0320, S0338 is equivalent to $\gamma(m,m)=\Omega(m^2)$, and $\gamma\ge1$ covers the small $m$. More generally, any lower bound $\gamma(m,m)\ge f(m)$ passes to the triple product unchanged. No converse is known; see S35548 and the referee note on it.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Lemma 1.1(b) and Proposition 1.5(a); exponent clause corrected in `attacks/round53-pg/14-referee-10.md` (S35549 entry).

## History

- 2026-11-22 created in round 53 by referee 14 as the corrected form of S35549 (S35549 should get `superseded_by: S35691` if adopted, or be dropped).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
