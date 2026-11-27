---
id: S39600
aliases: [S39600]
kind: conjecture
title: Conj FSW_eps - the full-support stabilizer rank of W_m is at least m^(2+eps) for all large m
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S39601, S39602, S39603, S39404, S39401, S4483, S4484, S2303, S39400]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, uncertainty-principle, AND, direct-sum, open, round60]
lean:
statement_sha: d18ba61d3f61712b
---

## Statement

There is $\epsilon>0$ such that $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$ for all large $m$, where $\mathrm{fs}(f)$ is the least number of full-support stabilizer states ($\mathbb Z_4$-quadratic phases on $\mathbb F_2^m$) whose span contains $f$.

## Description

The shape-sensitive uncertainty input of round 60. [[S39401]] shows that support-size uncertainty is the AND case. FSW instead asks for the phase count of the specific sparse target $W_m=\sum_i\delta_{e_i}$, and that count is not a function of $|\mathrm{supp}|$. With $Q(c)=\mathrm{fs}(|0^c\rangle)$ and the gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)\in[1,\lfloor m/2\rfloor+2]$ ([[S39601]]):
- QUP ([[S39404]]) implies FSW.
- A polynomial gain $G(m)\ge m^{\epsilon'}$ implies FSW$_\epsilon$ for every $\epsilon<\epsilon'$ (with [[S2303]](3)).
- FSW implies only $Q(m-1)\ge\mathrm{fs}(W_m)/(m/2+2)$, so it is not known to imply QUP.

The gain is exactly the information that the point reduction discards: whether the $m$ single-unit flats of $W_m$, each a copy of the AND problem on $m-1$ bits, can share phases.

Use. With the $Q$-weighted stall compression [[S39602]] it gives TG$'$ ([[S39603]]) with no QUP. So the W-specific route needs this single-block statement, not superquadratic AND.

Restatement check.
- Not implied by any card read. S2303(3) gives only $\mathrm{fs}(W_m)\ge Q(m-1)=\Omega(m^2/\log m)$.
- Not a growth or stall statement, so S38721 does not apply.
- It is a statement about one block; it does not bound $\chi$ of anything by itself, since $\chi(W_m)=\lceil m/2\rceil$.
- [[S4484]] at $k=1$ (a gain $g$ forces $\chi(W_m)\ge g$) allows gains up to $m/2$, so it does not block the gain route.
- It is the $k=1$ case of round 39's open question on $\mathrm{fs}(D^n_k)$ beyond quadratic (`attacks/round39-fullsupport/README.md`); whether round 39's barriers (annihilator tests, Cayley flattenings, peak arguments) bite at $k=1$ is unchecked.
- Not base-uniform, and not a scalar growth law (S39063, S39064).

Upper bounds: $\mathrm{fs}(W_m)\le\lfloor m/2\rfloor Q(m-1)+(m\bmod2)Q(m)$ ([[S4483]]) and $\le2^{\lceil m/2\rceil}$ ([[S4481]]). Nothing refutes even $G(m)\ge cm$.

## Evidence

`attacks/round60-skeleton-uncertainty/06-referee-01.md` §2.2.

## History

- 2026-11-23 created in round 60 by referee 06 (of line 01).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
