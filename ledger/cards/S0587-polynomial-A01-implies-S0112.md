---
id: S0587
aliases: [S0587]
kind: theorem
title: a polynomial law A_01(M) <= C M^theta, theta < 3/10, implies the layer depth conjecture S0112
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0004, S0041, S0100, S0585]
assumes: [S0386]
concludes: [S0112]
related: [S0381, S0382, S0111, S0045]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [reduction, exchange, 0/1-target, Dicke]
statement_sha: 442bcfdec728fa9d
---

## Statement

If $A_{01}(M)\le CM^\theta$ for all $M$ with constants $C$ and $\theta<\frac3{10}$ (the first question of [[S0386]], answered positively), then for all $n$, $e^{\min}(\mathbf 1_{\Lambda_5})\le C\,\chi(D^n_5)^\theta$, i.e. [[S0112]] holds. Unconditionally, $e^{\min}(\mathbf 1_{\Lambda_5})\le A_{01}(\chi(D^n_5))$ for every $n$.

## Description

$\mathbf 1_{\Lambda_5}$ is a $0/1$ vector with $\chi(\mathbf 1_{\Lambda_5})=\chi(D^n_5)$ ($D^n_5$ is a positive multiple of it, [[S0004]], [[S0041]]), so its exchange-minimal depth is at most the supremum $A_{01}(\chi(D^n_5))$ by the definition [[S0585]]. The reduction isolates what the $0/1$ lever must deliver: not a gap $A_{01}(M)<A(M)$ at individual $M$ but a polynomial growth law for $A_{01}$ with exponent below $3/10$ (for $A(M)$ itself the same law is the conjecture [[S0156]]/[[S0426]], and only $M\log_2M$ is proved, [[S0103]]). Through [[S0111]] the conclusion gives the goal [[S0045]]. The hypothesis is the positive answer to the first clause of [[S0386]] only; the second clause ($A_{01}=A$) is not used.

## Evidence

`attacks/round28-amax/03-target-relative.md` Prop 4.1.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
