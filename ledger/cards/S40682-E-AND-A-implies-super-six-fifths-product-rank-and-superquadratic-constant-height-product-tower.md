---
id: S40682
aliases: [S40682]
kind: theorem
title: E-AND_A implies P_0(m,m) >= m^(3A/(2A+1)) and superquadratic constant-height product W-tower; c_Q > 0 implies P_0(m,m) >= m^(3/2)/sqrt(log m)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S33590, S33862, S39561]
assumes: []
concludes: []
related: [S33375, S39784, S40680, S40681]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-state, W-tower, product-class, robust-rank, AND, reduction, round62]
lean:
statement_sha: d5cf3f971cc70d12
---

## Statement

With $E_\infty(d)$ as in [[S39561]], $\chi^{(g)}(W_a)$ as in [[S33862]], $P_0(m,m)$ as in [[S33590]], and $\chi_{\mathrm{prod}}(W_m^{\otimes J})$ the fully-product stabilizer rank of $W_m^{\otimes J}$:
- (a) If there exist $A>2$, $c_*>0$, and $d_0\ge 1$ such that $E_\infty(d)\ge c_* d^A$ for all $d\ge d_0$ (Conjecture `E-AND_A`, [[S39784]]), then there exists $c_1=c_1(A,c_*,d_0)\in(0,\frac12]$ such that $\chi^{(g)}(W_a)\ge c_1(ag^2)^{\frac{A}{2A+1}}$ for all integers $a,g\ge 1$. Consequently $P_0(m,m)\ge\frac{c_1}{2}m^{\frac{3A}{2A+1}}$ (strictly beating $m^{6/5}$ for every $A>2$), and for every $J\ge 1$ and $m\ge 1$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)\ \ge\ c_1^{2A+1}\,m^{A-(A-1)\left(\frac{2A}{2A+1}\right)^{J-1}},$$
  which exceeds $\Omega(m^{2+\epsilon})$ (for any $\epsilon\in(0,A-2)$) at constant height $J=O_{A,\epsilon}(1)$.
- (b) If there exist $c>0$ and $d_0\ge 1$ such that $E_\infty(d)\ge 2^{cd}$ for all $d\ge d_0$, then there exists $c'=c'(c,d_0)>0$ such that $\chi^{(g)}(W_a)\ge c'\frac{\sqrt a\,g}{\sqrt{\log_2(2ag)}}$ for all $a\ge 2$ and $1\le g\le 2^{a/4}$, yielding $P_0(m,m)\ge\Omega(m^{3/2}/\sqrt{\log m})$ and $\chi_{\mathrm{prod}}(W_m^{\otimes J})\ge\Omega_J\big(m^{(J+1)/2}/(\log m)^{(J-1)/2}\big)$ for every fixed $J\ge 1$ (crossing $m^2$ at $J=4$).

## Description

Purely non-NORM-BASED conditional extension of the Robust Shell-$E_\infty$ proof ([[S40680]]): replacing [[S40484]](b) by a stronger point-rank lower bound $E_\infty(d)\ge c_* d^A$ ($A>2$) or $2^{cd}$ immediately pushes $P_0(m,m)$ strictly past $m^{6/5}$ (up to $m^{3/2}/\sqrt{\log m}$) and drives the fixed point of the constant-height product $W$-tower from $m^2$ to $m^A>m^2$. Because no open card states the specific intermediate exponents in the conclusions, `assumes`/`concludes` are left empty and [[S39784]] is linked in `related`.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.1 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
