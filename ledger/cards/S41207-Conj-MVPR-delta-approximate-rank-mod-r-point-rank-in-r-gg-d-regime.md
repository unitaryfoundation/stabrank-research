---
id: S41207
aliases: [S41207]
kind: conjecture
title: Conj MVPR_delta(alpha) - approximate-rank mod-r vector-valued point-rank above 4/3 in the r >> d, L_Psi << d regime
status: stated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S40920, S40926, S41081, S41200, S41201, S41202, S41204]
proofs: []
referees: []
superseded_by:
tags: [point-rank, approximate-rank, entangled-terms, conjecture, open, round62]
lean:
statement_sha: ee615d6dcf0fa14e
---

## Statement

For fixed parameters $\delta\in(0,1)$ and $\alpha>\frac43$ (with $\alpha\in(\frac43,2]$ the subquadratic regime): there exist constants $c=c(\alpha,\delta)>0$ and $C=C(\alpha,\delta)\ge 0$ such that for all integers $w\ge d\ge 2$ and $r\ge 0$, every disjoint finite qubit set $R$, every nonzero vector $\Psi\in\mathbb C^{\mathbb F_2^{|R|}}$ with approximate stabilizer rank $\chi_\delta(\hat\Psi)\ge 2r+1$ ([[S0040]], $\hat\Psi:=\Psi/\|\Psi\|_2$), and every exact decomposition
$$|0^w\rangle_F\otimes|\Psi\rangle_R\ =\ \sum_{j=1}^r a_j\,|s_j\rangle\ +\ \sum_{t\in S_F}c_t\,|t\rangle$$
by (arbitrarily entangled) stabilizer states $s_1,\dots,s_r$ and $t\in S_F$ on $F\cup R$ ($|F|=w$) satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$, one has
$$|S_F|\ \ge\ c\,\frac{d^\alpha}{(\log_2(2d))^C}.$$

## Description

Approximate-rank relaxation of Conjecture `MVPR(\alpha)` ([[S40926]]), strictly bypassing the continuous-norm barrier [[S41081]](a) (since $\Psi_\varepsilon=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$ violates $\chi_\delta(\hat\Psi_\varepsilon)\ge 2r+1$).

Restatement check:
1. Target-independent and non-circular: purely about $|0^w\rangle\otimes|\Psi\rangle$, with no mention of $W_m$ or Dicke states.
2. Tightly anchored and sharply localized by Wave-4 theorems: **already proved unconditionally at full quadratic $\alpha=2$** whenever $L_\Psi=\log_2(1/F_S(\Psi))\ge d$ for all $r\ge 0$ ([[S41201]]) AND whenever $r<\lfloor\frac{d-2\log_2(1/\delta)}{8\log_2(2K)}\rfloor$ with zero dimension gap ([[S41202]]), and unconditionally proved at $\alpha=\frac43$ for all $r,\Psi$ ([[S40920]](b)). Thus the ONLY remaining open window is $d/\log d\lesssim r\ll d^2$ with $L_\Psi\ll d$ and at least $\Omega(B/\log K)$ middle terms below every dimension $B\le d$ ([[S41202]](b)).
3. Calibrated against known barriers and constructions: [[S41204]](b)–(c) show why keeping $X_u$ on the RHS in Shell-$E_\infty$ locks $r\gg d$ and why code-merging Subcase 2b hits the $Z$-projection annihilation wall at $r/q_0\gtrsim L_\Psi$; [[S41204]](d) shows `MVPR_\delta(2)` fed with [[S39060]] alone only ties $N^{4/3}$, so `MVPR_\delta(\alpha)` at $\alpha\in(\frac43,2]$ is genuinely intermediate and not a disguised restatement of [[S0622]] or [[S0023]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: Exact stabilizer-code capture laws ([[S41560]]) + Perturbed Code-Capture Split Decomposition ([[S41441]]) push full quadratic MVPR(2) strictly past r = d/log d for W_m (when m >> d^2) and by a polynomial factor Theta(J log(Jm/(d+5J))) for W_m^(x)J and D^n_k ([[S41442]]), while [[S41442]](c) proves pure R-span orthogonalization collapses at r=1 for entangled S_mid, leaving open only the inverse-polynomial capture regime (Psi = W_m at m = Theta(r log r), d/log d <= r << d^2).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
