---
id: S39100
aliases: [S39100]
kind: conjecture
title: Conj SML_loc corrected - S38982 with the width function r0(m) required only for m >= m0 (as stated, 2 <= r0(m) <= m/4 is impossible for m <= 7); at every partial-block stall some optimal decomposition loses c0 r chi(W_m^j)/m dimensions under a move of width r <= r0(m); implies PBIL_eta (S39101)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38982, S38980, S38983, S39101, S38762, S38984, S38985, S38986, S37852]
proofs: []
referees: []
superseded_by:
tags: [W-tower, partial-block, move-law, shared-move, conjecture, correction]
lean:
statement_sha: 34dba20f24f1ac5f
---

## Statement

There are $c_0>0$, $\eta\in(0,1]$, $\epsilon\in(0,1]$, an integer $m_0\ge8$, and integers $r_0(m)$ for $m\ge m_0$ with $2\le r_0(m)\le\frac m4$, such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)<(1+\eta)g$ there exist a set $B$ of $f(c)$ stabilizer states whose span contains $\Psi\otimes W_c$, an integer $r$ with $1\le r\le r_0(m)$, and a linear map $M$ that sends stabilizer states to stabilizer states or $0$, with $M(\Psi\otimes W_c)=\kappa\,\Psi\otimes W_{c-r}$ for some $\kappa\ne0$, such that $|B|-\dim\mathrm{span}\{Mb:b\in B\}\ge c_0\,r\,g/m$.

## Description

The conjecture S38982 (line 10, round 59) with one quantifier repaired. S38982 asks for a function $r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$ for every $m$, which does not exist ($m\le7$), so it is false as written. Here $r_0$ is required only for $m\ge m_0$, and $m_0\ge8$. Nothing else changes. Implies PBIL$_\eta$ (S38980) by S39101, hence TG$'$ by S38981.

Restatement checks (referee 13, `13-referee-10.md` §1.2).
1. Stronger than PBIL$_\eta$ (width bounded, a witnessing map required). Neither implies nor is implied by SML$_\exists$ (S38762), which has the larger hypothesis $f(c)\le2g$ but no width bound.
2. Not a collapse witness at stalls (S38721). The single-stage demand is consistent with $f(c)<(1+\eta)g$ whenever $f(c)-g\ge c_0rg/m$. Every witness has $r<\eta m/c_0$, since the drop is at most $f(c)-f(c-r)\le f(c)-g<\eta g$. So the width bound is a genuine restriction only for $r_0(m)<\eta m/c_0$.
3. Vacuous under product optimality: then $f(c)=\lceil c/2\rceil g\ge2g$ for $c\ge3$, and no $c$ is a stall.
4. Risk: it fails at $c$ whenever $f(c)-f(c-r)<c_0rg/m$ for all $r\le r_0$ (LC, S38680(1)). A staircase $f$ on $[\frac m2,m]$, starting from $g$, with steps of length $2r_0$ and jumps $\lceil 2c_0r_0g/m\rceil$, satisfies PBIL$_\eta$ and every known constraint on $f$. If $c_0<\eta$, every $c\le m$ is stalled for it, and it violates this conjecture. Whether $\chi$ realizes such a staircase is unknown.
5. Proofs by single-Pauli cluster certificates of forest-group moves need $r_0(m)\ge\log_2(g/m^2)+O(\log\log m)$, by S38986 within its scope (Pauli-kills only).

## Evidence

`attacks/round59-bk-star/13-referee-10.md` §1.2 (defect, restatement checks, staircase); `attacks/round59-bk-star/10-shared-moves.md` §1.1, §2.2 (original).

## History

- 2026-11-23 created in round 59 (wave 2) by referee 13 as the corrected form of S38982.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
