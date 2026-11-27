---
id: S40162
aliases: [S40162]
kind: conjecture
title: Conj RDS_eta - robust direct sum for leverage - near-maximal leverage at the m units costs m^eta times the same leverage at one point; weaker than SOFT-LEV and still gives a superquadratic full-support rank of W_m
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4460, S40161]
assumes: []
concludes: []
related: [S39984, S39983, S39981, S40160, S2303, S39601, S39063, S4484]
proofs: []
referees: []
superseded_by:
tags: [conjecture, leverage, robust-rank, full-support, W-state, gain, NORM-BASED, direct-sum, open, round61]
lean:
statement_sha: 69bf4f59f4e2b219
---

## Statement

With $v(m)$ and $q(m)$ as in S40161: there are $\eta>0$ and $m_0$ with $v(m)\ge m^\eta\,q(m)$ for all $m\ge m_0$.

## Description

NORM-BASED. The robust form of the multi-point leverage law S39984, proposed by referee 07 of round 61 in place of S39984 as the norm target. Both sides are robust leverage costs, so it contains no comparison between robust and exact point rank (S40161).

Restatement check (PROVED unless marked).
- **Gives FSW directly.** $\mathrm{fs}(W_m)\ge v(m)$ (S39984) and $q(m)\ge(m-\log_2m)^2/(288\log_2m+O(1))$ (S40161(b)), so $\mathrm{fs}(W_m)\ge m^\eta(m-\log_2m)^2/(288\log_2m+O(1))$. This is the FSW form of S39601(e) up to a $1-o(1)$ factor, and the argument never passes through $Q$.
- **Weaker than SOFT-LEV.** $v(m)\ge m^\eta Q(m-1)$ implies $v(m)\ge m^\eta q(m)$, because $q(m)\le Q(m-\lfloor\log_2m\rfloor)\le Q(m-1)$.
- **Does not give GAIN$_\eta$.** That would need $q(m)\ge Q(m-1)$, which is unknown and only goes the other way above. GAIN does not give RDS either. FSW is the goal, so this costs nothing.
- **Live range** $0<\eta\le1$: false for $\eta>1$ because $v\le m\,q$ (S40161(a)). No lower bound beyond $v\ge q$ is known (OPEN).
- **Not pinned.** The threshold $2^m/m$ is below the maximum $2^m$, so S39982 does not turn it into membership, and S39063-type circularity does not apply.
- **Not capped by S39981 or S40160.** The input is the leverage at $m$ fixed points of affine dimension $m-1$. Points inside a flat of dimension $d$ with $2^d\le m$ are all served by one span of cost $Q(m-d)$. So the content is the affine spread of the units, which no location-free scalar sees.
- **S4484** does not apply: there is no single target and no $\chi$ is forced.
- **Mod-4 calibration.** The ratio $|g(e_i)|^2/\mathbb E|g|^2$ reads the whole $\ell^2$ mass of $g$. For $f_4$ (S38645) it is about 4, far below $2^m/m$. So the condition reads weights $\ge5$.
- **Unit Gram form.** Let $U=\mathrm{span}\{\delta_{e_i}\}$, $M=P_UP_VP_U$ in the orthonormal basis $2^{m/2}\delta_{e_i}$, and $\hat w$ the normalized $W_m$. Then $K_V(e_i)=2^mM_{ii}$. Also $W_m\in V$ iff $M\hat w=\hat w$, while RDS and SOFT-LEV only ask for $M_{ii}\ge1/m$, a diagonal relaxation.

Plausibility (SKETCH). The same direct-sum question as GAIN, asked of robust leverage. The known constructions are the translates, $v\le m\,q$, and blocks of $\lfloor\log_2m\rfloor$ units, $v\le\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$ (S40161). A cheap span would need high-leverage functions that each serve many affinely spread units, i.e. robust $W_t$-like functions with $t\gg\log m$. No construction or obstruction is known.

## Evidence

`attacks/round61-gain/07-referee-03.md` §2.4.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **stalled**: companion check beyond `S40560` found no non-hull spectral/Walsh inequality on $M(V) = P_U P_V P_U$ separating $m$ affinely independent unit servers from `S40220`-type flat-indicator covers without beating $\gamma = 1/2$ on $q(m)$.

## History

- 2026-11-23 created in round 61 by referee 07 (refereeing line 03).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
