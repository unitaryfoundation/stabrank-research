---
id: S43148
aliases: [S43148]
kind: theorem
title: reduction - a positive answer to CONF (S43146) gives c_T >= 121/1728 > 7/100, answering S43105, through the configuration bound S43147 and the spectral point S43101
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S43146-configuration-tensors
uses: [S0300, S43147, S43101]
assumes: [S43146]
concludes: [S43105]
related: [S43102, S43103, S43104]
proofs: [attacks/auto-S43146-configuration-tensors/README.md#04-reduction]
referees: [attacks/auto-S43146-configuration-tensors/referees.md#05-referee-s43147-s43148, attacks/auto-S43146-configuration-tensors/referees.md#06-referee-s43147-s43148-second]
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, reduction]
lean:
statement_sha: 5f41fc1167f7cf4f
---

## Statement

If the question [[S43146]] has a positive answer, then $c_T\ge\frac{121}{1728}>\frac7{100}$, and $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every $n\ge1$; so [[S43105]] has a positive answer.

## Description

**Proof** (`attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 2).
- **The bound.** By multiplicativity, $\phi(M_{P,Q})=2^{P(t_B+t_C)+Qt_A}$. [[S43147]] with $b=2P$ gives
$$\tfrac1{2Pm}\log_2\chi(|T\rangle^{\otimes2Pm})\ \ge\ \tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1+\frac{Q-\log_2|G|}{2P}\ \ge\ \frac{27}{64}.$$
- **The point.** [[S43101]] at $k=\frac{27}{32}$ supplies a point with $k\,t_A+t_B+t_C\ge1+k+\frac1{4k}$. Since $t_A\ge0$, this gives the rate $\frac12(1+\frac{27}{32}+\frac8{27})-1=\frac{121}{1728}=0.070023$.
- **The exponent.** [[S0300]] (the limit equals the infimum) transfers this to $c_T$ and to every $n$.

**What it rests on.**
- [[S43101]] is an unchecked import, as for [[S43103]]: VW26's lower bound on $\omega(1,k,1)$, which at $k=1$ would say $\omega\ge\frac94$.
- Nothing else from VW26 is used. Its claimed formula at $k>1$ enters only the Description of [[S43146]], to say how many Paulis a positive answer would need ($Q\ge\frac85P$ from the lower half; the upper half only says this may be attainable).

**Calibration.** The constant $\frac{37}{64}$ in [[S43146]] is set so that $k=2c$ lands just above $0.07$. The same proof gives the rate $c-\frac12+\frac1{16c}$ for any $c\in(\frac14,\frac12]$. That is $0.0804$ at $c=0.4375$, which is what a target with $Q=2P$ would give if its border rank matched the claimed asymptotic rank.

## Evidence

`attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 2.

## History

- 2026-12-02 proved by agent B (round `attacks/auto-S43146-configuration-tensors`); awaiting a referee.
- 2026-12-02 two fresh-context referees, working independently:
  - `05-referee-s43147-s43148.md`: Correct with minor fixes;
  - `06-referee-s43147-s43148-second.md`: Correct.
  Both redid the value of $M_{P,Q}$, the bound $c\ge\frac{27}{64}$, the choice $k=\frac{27}{32}$, the arithmetic $\frac{121}{1728}>\frac7{100}$ and the passage through [[S0300]]. Both note the dependence on the unchecked [[S43101]]. The minor fix applied: the necessary condition $Q\ge\frac85P$ in the Description comes from the claimed lower bound at $k>1$, not from the upper half of VW26. Status set to refereed.
