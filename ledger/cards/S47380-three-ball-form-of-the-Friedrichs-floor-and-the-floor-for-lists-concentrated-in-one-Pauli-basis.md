---
id: S47380
aliases: [S47380]
kind: theorem
title: Three-ball form of the Friedrichs floor - ||P_(U_r) g||^2 is the sum of the three Hamming-ball projections up to a factor 1 +- 2 eps_0; a stabilizer span with total Z-support dimension at most delta n and sum of 2^(Z-support dimension) equal to w has gap at least 2^(-delta n) - 2 theta - 2 eps_0 against U_r
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-concentrated-states
uses: [S0001, S2303, S35820, S36820, S46460, S46461, S46462, S46466]
assumes: []
concludes: []
related: [S46463, S46465, S44260, S37570]
proofs: [attacks/auto-S46463-concentrated-states/README.md#02-proof-one-basis-concentrated]
referees: [attacks/auto-S46463-concentrated-states/referees.md#03-referee-s47380-s47381]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, conditioning, NORM-BASED]
lean:
statement_sha: 10ab6728d508c95f
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), let $\mu$ be as in [[S46461]], and let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ as in [[S2303]]. Write $P_\sigma=P_{H^\sigma_r}$ for $\sigma\in\{X,Y,Z\}$, $\Sigma(g)=\sum_\sigma\|P_\sigma g\|^2$, and let $\ell_\sigma(s)$ be the dimension of the support of a stabilizer state $s$ in the $\sigma$-eigenbasis. Assume $\epsilon_0<\frac12$.

1. For every vector $g$: $(1-2\epsilon_0)\|P_{U_r}g\|^2\le\Sigma(g)\le(1+2\epsilon_0)\|P_{U_r}g\|^2$.
2. Let $V_2$ be spanned by stabilizer states $s_1,\dots,s_k$ with $\sum_j\ell_Z(s_j)\le\delta n$. Put $w=\sum_j2^{\ell_Z(s_j)}$ and $\theta=|K_r|\,\mathcal B(w)\,2^{-n}$. If $2^{-\delta n}>2\theta+2\epsilon_0$, then $U_r\cap V_2=H^Z_r\cap V_2$ and
$$\mu(U_r,V_2)\ \ge\ 2^{-\delta n}-2\theta-2\epsilon_0 .$$
The same holds with $Z$ replaced by $X$ or by $Y$.

## Description

Toward Conj FF ([[S46463]]).

Part 1 turns FF into an uncertainty principle for the three mutually unbiased Pauli bases restricted to the Hamming balls $K_r$. Up to an additive $O(\epsilon_0)=2^{-\Omega(n)}$, the gap $\mu(U_r,V_2)$ is the least value of $1-\Sigma(g)$ on unit $g\in V_2\ominus(U_r\cap V_2)$. Its lower half is the frame inequality in the proof of [[S46460]].

Part 2 settles FF for lists concentrated in one basis. Their total support dimension in that basis is at most $\delta n$, and $w=o(n^2/\log n)$ makes the other two balls negligible.
- *The other two balls.* Support uncertainty $\ell_X+\ell_Z\ge n$ (proof of [[S46462]], Lemma 3.2) gives $c_X,c_Y\le\ell_Z$ for the support codimensions. So in the $X$ and $Y$ bases each term is a combination of at most $2^{\ell_Z}$ full-support $\mathbb Z_4$-quadratic phases (the expansion in the proof of [[S36820]]). The $\ell^\infty$ uncertainty of S2303(2) bounds $\|P_Xg\|^2,\|P_Yg\|^2$ by $\theta\|g\|^2$.
- *The concentrated ball.* The Cauchy–Binet floor of [[S46466]](2) gives $\|P_Zg\|^2\le1-2^{-\delta n}$.

Part 1 then turns these three bounds into the gap. [[S46466]](3) needs $V_1\subseteq H^Z_r$; here $V_1$ may be any near-symmetric span (see [[S47381]]). Not covered: lists that mix terms concentrated in different bases. NORM-BASED.

## History

- 2026-12-09 created by the S46463 concentrated-states claim, run 131 (PR 217).
- 2026-12-09 refereed Correct by a fresh-context referee (`03-referee-S47380-S47381.md`). Its two wording fixes to the proof file are applied: the phase in Lemma B is written $i^{m\cdot v+2q(v)}$, and the lower-bound line of Lemma A has a modulus. The referee notes that only the lower half of part 1 needs $\epsilon_0<\frac12$.
