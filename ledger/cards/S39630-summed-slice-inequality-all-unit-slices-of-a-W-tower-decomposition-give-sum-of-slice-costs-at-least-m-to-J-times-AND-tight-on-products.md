---
id: S39630
aliases: [S39630]
kind: lemma
title: summed slice inequality - over all m^J unit slices of a parity-projected decomposition of W_m^(x)J the slice costs sum to at least m^J fs(|0^(J(m-2))>), so |T| >= m^J fs(|0^(J(m-2))>) / max_t Lambda_t; tight on product decompositions with no AND input, equal to S39520 on terms of full support
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2303, S39520]
assumes: []
concludes: []
related: [S39524, S39525, S39522, S37976, S37977, S39401]
proofs: [attacks/round60-skeleton-uncertainty/07-referee-04.md]
referees: []
superseded_by: S39441
tags: [W-tower, slice, AND, full-support, covering, skeleton]
lean:
statement_sha: 310321261ac88e4e
---

## Statement

Let $m\ge3$, $J\ge1$, and let $T$ be a decomposition of $W_m^{\otimes J}$ (blocks $C_1,\dots,C_J$ of $m$ qubits) into stabilizer states whose $C_b$-supports consist of odd-weight strings for every $b$. For $q=(q_b)\in\prod_bC_b$ let $\Sigma_q=\bigotimes_b\langle1|_{q_b}$, let $c'_{t,q}$ be the codimension of $\mathrm{supp}\,\Sigma_qt$ in the slice domain $E^J_q\cong\mathbb F_2^{J(m-2)}$ of S39520 (when $\Sigma_qt\ne0$), and put $\Lambda_t=\sum_{q:\ \Sigma_qt\ne0}\mathrm{fs}(|0^{c'_{t,q}}\rangle)$ and $\mu_t=|\{q:\Sigma_qt\ne0\}|$. Then
$$\sum_{t\in T}\Lambda_t\ \ge\ m^J\,\mathrm{fs}(|0^{J(m-2)}\rangle),\qquad\mu_t\le\Lambda_t\le\mu_t\,\mathrm{fs}(|0^{J(m-2)}\rangle),$$
and consequently $|T|\ge m^J\,\mathrm{fs}(|0^{J(m-2)}\rangle)/\max_t\Lambda_t\ge m^J/\max_t\mu_t$.

## Description

Proof: S39520 at each $q$ (with $R=\emptyset$) gives $\mathrm{fs}(|0^{J(m-2)}\rangle)\le\sum_{t:\Sigma_qt\ne0}\mathrm{fs}(|0^{c'_{t,q}}\rangle)$; sum over the $m^J$ values of $q$ and exchange the sums. The bounds on $\Lambda_t$ hold because $1\le\mathrm{fs}(|0^c\rangle)\le\mathrm{fs}(|0^{J(m-2)}\rangle)$ for $0\le c\le J(m-2)$ (monotonicity). The last inequality is the covering count: every slice is met by some term.

Calibrations (PROVED):
- Product decompositions with pair factors $|e_i\rangle+|e_j\rangle$ ($m$ even): each term meets $2^J$ slices, each at a point, so $\Lambda_t=2^J\mathrm{fs}(|0^{J(m-2)}\rangle)$ and the bound is $(m/2)^J=|T|$. Tight, and the AND rank cancels.
- Terms with support all of $O^J$: $\Lambda_t=m^J$ and the bound is $\mathrm{fs}(|0^{J(m-2)}\rangle)$, i.e. S39520.
- A single slice ($q$ fixed) certifies at most $\mathrm{fs}(|0^{J(m-2)}\rangle)$, because every cost is at least 1. Summing over slices lifts this cap to $m^J\mathrm{fs}(|0^{J(m-2)}\rangle)$.

Reading. The slice route of line 04 (S39520, SC S39524) uses one slice and is therefore contained in the AND exponent. Using all slices it interpolates between a covering count for narrow terms (the slice-multiplicity mechanism of NS, S37976/S37977) and the AND bound for wide terms. The sufficient condition "some optimal $T$ has $\max_t\Lambda_t\le m^{J-2-\epsilon}\mathrm{fs}(|0^{J(m-2)}\rangle)$" gives $\chi(W_m^{\otimes J})\ge m^{2+\epsilon}$, hence S0023 via S38018 as in S39525; it is witnessed by products whenever they are optimal ($J\ge3$, $\epsilon<1$, $m$ large), whatever the AND rank is, and by full-support terms iff AND is beyond quadratic. Not carded as a conjecture: its narrow half is tower-rank (NS-type) content, its wide half is line 05's AND bound, and at a stall the split is decided by the cross-block support codimension (line 01 S39407, line 02). Novelty not claimed (a summed form of S39520).

## Evidence

`attacks/round60-skeleton-uncertainty/07-referee-04.md` §1.7.

## History

- 2026-11-23 created in round 60 by referee 07 (on line 04).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39441 (referee).
