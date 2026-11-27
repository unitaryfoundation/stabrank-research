---
id: S39984
aliases: [S39984]
kind: conjecture
title: Conj SOFT-LEV_eta - multi-point leverage law - a phase span with leverage at least 2^m/m at every unit e_1..e_m needs m^eta Q(m-1) phases; the unpinned norm form of GAIN
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4460]
assumes: []
concludes: []
related: [S39981, S39982, S39983, S39600, S39601, S2303, S4483, S4484, S39063]
proofs: []
referees: []
superseded_by:
tags: [conjecture, leverage, full-support, W-state, gain, NORM-BASED, uncertainty-principle, open, round61]
lean:
statement_sha: 5894da0587f052f7
---

## Statement

For a space $V$ of functions on $\mathbb F_2^m$ let $K_V(x)=\max_{0\ne g\in V}|g(x)|^2/\mathbb E|g|^2$ (S4460). Let $v(m)$ be the least $s$ such that the span $V$ of some $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^m$ has $K_V(e_i)\ge2^m/m$ for every $i\le m$, and $Q(c)$ the least number of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^c$ spanning $\delta_0$. Conjecture: there are $\eta>0$ and $m_0$ with $v(m)\ge m^\eta Q(m-1)$ for all $m\ge m_0$. (Lossy form: $v(m)\ge m^\eta Q(m-d(m))$ with $d(m)\le(1-c)m$, $c>0$ fixed.)

## Description

NORM-BASED. The one door that round 61 line 03 found open inside the norm language: location-sensitive leverage that is not pinned at its maximum $2^m$. Location-free scalars are capped at gain $2$ (S39981); pinned leverage is a count (S39982, S39983).

Restatement check.
- Implies GAIN$_\eta$ ($\mathrm{fs}(W_m)\ge m^\eta Q(m-1)$) and hence FSW (S39601(e)): $W_m\in V$ gives $K_V(e_i)\ge|W_m(e_i)|^2/\mathbb E|W_m|^2=2^m/m$, so $v(m)\le\mathrm{fs}(W_m)$. The lossy form implies FSW since $Q(cm)\ge c^2m^2/(288\log_2m+O(1))$ (S2303).
- Not a restatement of GAIN: different functions of $V$ may serve different units. One function serving every unit is forced to be $\sum_ic_i\delta_{e_i}$ with $|c_i|$ constant (S39982(b)), so the freedom is real. Whether $v(m)\ll\mathrm{fs}(W_m)$ is unknown.
- Not pinned: the threshold is below the maximum $2^m$ of $K_V$, so S39982 does not reduce it to membership; S39063-type circularity does not apply.
- Not capped by S39981: its input is a span with $m$ fixed locations, not a scalar of one function.
- Not refuted. Upper bounds: $v(m)\le\mathrm{fs}(W_m)\le(\lfloor m/2\rfloor+2)Q(m-1)$; and with $b=\lfloor\log_2m\rfloor$ and the coordinates cut into $\lceil m/b\rceil$ blocks $B$ of size $\le b$, the functions $\delta_0^{([m]\setminus B)}\otimes\mathbf 1_B$ (cost $\le Q(m)$ each, S4483) have ratio $2^{m-|B|}\ge2^m/m$ at every unit of $B$, so $v(m)\le2\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$. Hence the conjecture is false for $\eta\ge1$; the live range is $0<\eta<1$.
- Known lower bound: only Sinha–Lovitz at one unit, $\mathcal B(v(m))\ge2^m/m$ (S2303(2)), the point bound on $m-\log_2m$ bits. Even $v(m)\ge Q(m-1)$ is open: no restriction argument is known that turns such a $V$ into a span of a point on $m-O(1)$ bits (SKETCH).
- QUP does not imply it as far as known (same reason). S4484 does not apply (no single target).

Meaning. A multi-point leverage law: one span cannot carry near-maximal leverage at $m$ affinely independent points for $m^{o(1)}$ times the price of one point. It is a span-level direct-sum statement in the language of S2303, and it is open even without the gain.

## Evidence

`attacks/round61-gain/03-many-flats-norm.md` §2.

## History

- 2026-11-23 created in round 61 by line 03.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
