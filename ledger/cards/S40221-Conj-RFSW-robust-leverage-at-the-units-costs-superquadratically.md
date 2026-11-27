---
id: S40221
aliases: [S40221]
kind: conjecture
title: Conj RFSW_eps - near-maximal leverage at the m units costs m^(2+eps) phases; the disjunction of RDS and robust AND, implied by both, and it implies FSW
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S39984, S40161]
assumes: []
concludes: []
related: [S40162, S40220, S39600, S40160, S39982, S2303, S4484]
proofs: []
referees: []
superseded_by:
tags: [conjecture, leverage, robust-rank, full-support, W-state, NORM-BASED, open, round61]
lean:
statement_sha: b5457fbefd91d6f9
---

## Statement

With $v(m)$ as in S39984: there is $\epsilon>0$ with $v(m)\ge m^{2+\epsilon}$ for all large $m$.

## Description

NORM-BASED. The weakest statement in the leverage family that gives FSW, proposed by referee 09 of round 61 as the norm line's target in place of RDS (S40162).

Restatement check (PROVED unless marked).
- **Gives FSW:** $\mathrm{fs}(W_m)\ge v(m)$, since $W_m\in V$ gives $K_V(e_i)\ge2^m/m$. So RFSW$_\epsilon$ ⇒ FSW$_\epsilon$ (S39600).
- **Implied by RDS$_\eta$** for every $\epsilon<\eta$: $v\ge m^\eta q$ and $q(m)\ge(m-\log_2m)^2/(288\log_2m+O(1))$ (S40161(b)). Implied by SOFT-LEV (S39984) the same way.
- **Implied by robust AND**, $q(m)\ge m^{2+\epsilon}$ for large $m$, because $v\ge q$ (S40161(a)).
- **Equivalent to RDS where it matters.** If $q(m)\le m^{2+o(1)}$, then RFSW$_\epsilon$ ⇔ RDS$_{\epsilon}$ up to $o(1)$ in the exponent. So RFSW is "RDS or robust AND", and it cannot fail in the robust-AND world where RDS might fail harmlessly (S40162 failure mode 1, referee 09).
- **Not implied by AND, FSW or GAIN** as far as known: $v$ may lie far below $\mathrm{fs}(W_m)$ (per-unit servers need not be one function, nor exact). This is the diagonal relaxation of the unit Gram form ($M_{ii}\ge1/m$ instead of $M\hat w=\hat w$, S40162) and the one failure mode the norm language cannot remove (SKETCH).
- **Not refuted.** Upper bounds $v(m)\le m(q(m)-1)+1$ and $v(m)\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil Q(m-\lfloor\log_2m\rfloor)$ (S40220) are consistent with it, since $Q(n)\ge n^{2-o(1)}$. The cheapest known spans serve at most $\lfloor\log_2m\rfloor+1$ units each.
- **Not pinned** (threshold $2^m/m<2^m$, S39982), so S39063-type circularity does not apply. **Not capped** by S39981 or S40160: the input is leverage at $m$ affinely independent points, which no point-extremal scalar sees. **S4484** is silent: no single target, no $\chi$ forced.
- **Mod-4 calibration:** $f_4$ has ratio about 4 at each unit, far below $2^m/m$, so the condition reads weights $\ge5$; the weight-window class of S39944 fails it robustly (referee 09, SKETCH).
- **Not a growth or stall statement**, not about the tower, and not a restatement of S0023 or TG$'$: it is a single-block statement, and like FSW it reaches S0023 only together with SBP$^{\rm fs}$ (S39751, S39752).

## Evidence

`attacks/round61-gain/09-referee-referee-cards.md` §1.6, §2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **stalled**: companion check beyond `S40560` found no non-hull spectral/Walsh inequality on $M(V) = P_U P_V P_U$ separating $m$ affinely independent unit servers from `S40220`-type flat-indicator covers without beating $\gamma = 1/2$ on $q(m)$.

## History

- 2026-11-23 created in round 61 by referee 09 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
