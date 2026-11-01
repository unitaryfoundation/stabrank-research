---
id: S4483
aliases: [S4483]
kind: proposition
title: fs(f) <= sum_i Q(codim A_i) <= chi(f) Q(n); S_fs(n) <= S(n) Q(n); exponent bound c_fs <= min(1/2, c_Q + c_sym)
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0300, S0330, S4481]
assumes: []
concludes: []
related: [S0030, S0064, S4260, S4484]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T07.md]
superseded_by:
tags: [full-support, stabilizer-rank, upper-bound, transfer, round39]
lean:
statement_sha: e7ca22991530cdd3
---

## Statement

Let $Q(m)$ be the full-support rank of $|0^m\rangle$, $Q(0)=1$. Let $f=\sum_{i\le r}c_is_i$ on $\mathbb F_2^n$ with $s_i$ stabilizer states of support an affine flat $A_i$. Then $\mathrm{fs}(f)\le\sum_{i\le r}Q(\mathrm{codim}\,A_i)$. In particular $\mathrm{fs}(f)\le\chi(f)\,Q(n)$ for every $f\ne0$, and $S_{\mathrm{fs}}(U)\le S(U)\,Q(n)$ for every subspace $U$, with $S$ as in S0300 and $S_{\mathrm{fs}}$ as in S4480. With $c_{\mathrm{fs}}=\lim\frac1n\log_2S_{\mathrm{fs}}(n)$ and $c_Q=\lim\frac1n\log_2Q(n)$, which exist by Fekete, $c_Q\le c_{\mathrm{fs}}\le\min(\frac12,\ c_Q+c_{\mathrm{sym}})\le\min(\frac12,\ c_Q+\frac14\log_23)$.

## Description

$\mathbf 1_A=\delta_0\circ L$ for an affine surjection $L$ onto $\mathbb F_2^{\mathrm{codim}A}$, and a phase on $A$ extends to $\mathbb F_2^n$ through an affine retraction onto $A$. So $s_i$ takes $Q(\mathrm{codim}A_i)$ phases. $Q$ is nondecreasing by restriction to a coordinate hyperplane. For the exponents: [[S4481]](1), and [[S0330]] with $a=1$ gives $S(m+4)\le3S(m)$.

Read backwards: $\chi(f)\ge\mathrm{fs}(f)/Q(n)$, the one general way in which full-support rank in the computational basis bounds $\chi$ from below. Compare [[S4260]], which uses the rotated target.

Checks: $f=\delta_0$, equality. $f$ a phase, bound 1. $f=\mathbf 1^n_1$ with coordinates paired: $\mathrm{fs}(W_n)\le\lfloor n/2\rfloor Q(n-1)+(n\bmod2)Q(n)$. With [[S0064]], $\mathrm{fs}(D^n_3)\le(\frac1{14}+o(1))\binom n3Q(n)$.

A construction that uses a decomposition of $\delta_0$ only as a black box, by affine substitution, phases, products and sums, is exactly a stabilizer decomposition priced as here. By [[S0030]] at $k=1$ it has at least $\lceil n/2\rceil$ summands.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 4.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T07.md`): Correct. Extension of $\tau$, pullback of $\delta_0$, $c=0$, monotonicity of $Q$, Fekete and the S0330 exponent step all check. |
