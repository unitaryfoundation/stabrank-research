---
id: S41208
aliases: [S41208]
kind: conjecture
title: Conj FSQP(alpha) - Fourier-sparse quadratic-phase point-rank lower bound on F_2^w
status: stated
priority: parked
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0039]
assumes: []
concludes: []
related: [S4394, S40921, S40926, S41206]
proofs: []
referees: []
superseded_by:
tags: [point-rank, quadratic-phases, Fourier, AND, conjecture, open, round62]
lean:
statement_sha: 31639b2792b7f01b
---

## Statement

For a parameter $\alpha\in(1,2]$: there exist constants $c>0$ and $C\ge 0$ such that for all integers $w\ge 2$, $s\ge 1$ with $w_{\mathrm{eff}}:=w-\lfloor\log_2 s\rfloor\ge 2$, and every exact identity on $\mathbb F_2^w$ of the form
$$\delta_{0^w}(x)\ =\ \sum_{t=1}^M i^{q_t(x)}\,f_t(x),$$
where $q_1,\dots,q_M$ are $\mathbb Z_4$-quadratic forms on $\mathbb F_2^w$ and $f_1,\dots,f_M:\mathbb F_2^w\to\mathbb C$ are functions of Fourier sparsity $|\mathrm{supp}(\hat f_t)|\le s$, one has
$$M\ \ge\ c\,\frac{w_{\mathrm{eff}}^\alpha}{(\log_2(2w_{\mathrm{eff}}))^C}.$$

## Description

Pure Boolean harmonic-analysis problem isolated by [[S41206]](a) as the exact obstruction to lifting [[S40921]](c) (low-Schmidt-rank middle-shell point-rank) from $M(R_{\mathrm{mid}}+1)\ge\Omega(d^2/\log d)$ to $M\ge\Omega((d-\log_2(R_{\mathrm{mid}}+1))^2/\log d)$ independently of $R_{\mathrm{mid}}$ (for full-support $S_F$).

Restatement check:
1. Purely about Boolean harmonic analysis on $\mathbb F_2^w$ (no $W$-states, Dicke states, or entanglement).
2. Tightly anchored at both ends: upper-bounded by $M\le E(w-\lfloor\log_2 s\rfloor)$ (splitting $\mathbb F_2^w=\mathbb F_2^{\lfloor\log_2 s\rfloor}\times\mathbb F_2^{w-\lfloor\log_2 s\rfloor}$ and taking $f_t(x_1,x_2)=c_t\delta_0(x_1)$), lower-bounded by $M s\ge w^2/(32\log_2(2w))$ ([[S4394]](A)), sharply lower-bounded at $M=2$ by $4s^3+s>2^w$ ([[S41206]](b), tight to within $1$ at $w=2,s=1$), and lower-bounded for all $M$ by $(2Ms)^{3^{M-1}}\ge 2^{w-1}$ ([[S41206]](c), ruling out $M=O(1)$ for every $s=\mathrm{poly}(w)$).
3. Non-circular and subquadratic: for $\alpha\in(1,2]$ it is consistent with $E(w)=\Omega(w^2/\log w)$ and does not imply [[S0622]] or [[S0023]] (even at $s=1$, where it reduces to [[S4394]](A) / [[S2303]](3)).

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: Simultaneous totally-isotropic subspace restriction proves M >= w / floor(log2((2M-1)s)) completely non-NORM-BASED ([[S41445]]), exponentially upgrading [[S41322]] from log_3 w to Omega(w/log(ws)) and M=2 to s >= (1/3) 2^(ceil(w/2)), while [[S41446]] proves the bent M=2 uncertainty bound max(s_1,s_2) >= 2^(w/2)-1, gives an explicit w=6, M=2, s=8 witness refuting M >= E(w_eff) (w_eff=3, M=2 < 4=E(3)), and rules out uniform-coefficient s=2^(w/2) bent M=2 witnesses for all w=2k >= 14; superlinear alpha > 1 at s = poly(w) and non-uniform large-s calibration remain open.

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
