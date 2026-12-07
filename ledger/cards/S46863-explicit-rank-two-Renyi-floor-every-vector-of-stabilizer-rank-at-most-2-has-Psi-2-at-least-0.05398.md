---
id: S46863
aliases: [S46863]
kind: proposition
title: explicit rank-two Renyi floor - every unit vector of stabilizer rank at most 2, on any number of qubits, has Psi_2 >= (1 - 2^(-5/2))^4 / (2 (2 + 2^(-4))^2) = 0.05398 = 2^(-4.211), with a floor for each Lagrangian distance
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43108-separated-renyi
uses: [S41400, S44140]
related: [S43108, S42225, S41480]
proofs: [attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi]
referees: [attacks/auto-S43108-separated-renyi/referees.md#05-referee-s46863]
superseded_by:
tags: [stabilizer-renyi, NORM-BASED]
lean:
statement_sha: 6020917247c77361
---

## Statement

Let $\Psi_2$ be as in [[S41400]]. Every unit vector $f$, on any number of qubits, with stabilizer rank $\chi(f)\le2$ satisfies
$$\Psi_2(f)\ \ge\ \psi_2^*:=\frac{(1-2^{-5/2})^4}{2(2+2^{-4})^2}=0.053982\ldots=2^{-4.211\ldots}.$$
More precisely, let $f\in\mathrm{span}(s_1,s_2)$ with stabilizer states $s_1,s_2$ at Lagrangian distance $d$.
- If $s_1\perp s_2$, then $\Psi_2(f)\ge\max(\frac18,2^{-d-1})$.
- If $s_1\not\perp s_2$ and $d\ge1$, then $\Psi_2(f)\ge\max\big(2^{-d},\ (1-2^{-d/2})^4/(2(2+2^{1-d})^2)\big)$.

## Description

[[S42225]] gives the rank-2 normal form, a closed form and tail bounds, and numerically finds no rank-2 state below $0.0947$. This card gives a uniform explicit floor that holds for every $n$, at degree $\log_2(1/\psi_2^*)=4.211<5$. So tensor powers of a rank-2 state cannot refute [[S43108]] through the count $\chi(f^{\otimes m})\le2^m$. Such a refutation would need $\chi(f^{\otimes m})\le2^{0.843m}$, which this card does not exclude. Here $d$ is the Lagrangian distance of [[S44620]]. Rank one is the case $\Psi_2=1$. The floor is not sharp: the best known rank-2 value is about $0.0947$ (degree $3.401$, S42225).

**Proof** (`01-agent-renyi.md`, Proposition R2).
- Non-orthogonal pair: the signs agree on $L_1\cap L_2$, so $f$ lies in the hull, a code of dimension $2^d$, and the code floor of [[S41400]](3) gives $2^{-d}$. The frame inequality of [[S44140]](1) gives the second term, with $\lambda_{\min}(G)\ge1-2^{-d/2}$.
- Orthogonal pair: [[S44140]](2) gives $\frac18$, and the hull has dimension $2^{d+1}$.
- The minimum over all cases is at $d=5$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43108, run 99, PR 202, ids S46860-S46899); awaiting a referee.
- 2026-12-07 fresh-context referee `05-referee-S46863`: Correct. It checked the hull dimensions, the frame inequality (re-derived), $\sum_ip_i\ge1-2^{-d/2}$, $S=2+2^{1-d}$ and the orthogonal $1/8$. The minimum is the non-orthogonal $d=5$ case at $0.0539825$. The closed form of [[S42225]] at $r=5$ stays above the floor. Required fix: the Description claimed that no tensor power of a rank-2 state refutes [[S43108]], which does not follow; it is reworded to the count $\chi(f^{\otimes m})\le2^m$ (applied here and in the proof file). Optional fixes applied: define $d$, mention rank one. Novelty: modest, a corollary of [[S41400]] and [[S44140]] that raises the floor from about $0.046$ (S42225 tails plus the code floor) to $0.05398$. Status refereed.
