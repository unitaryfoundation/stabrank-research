---
id: S47420
aliases: [S47420]
kind: theorem
title: Friedrichs floor for lists mixing concentration bases - if a stabilizer list splits into groups L_X, L_Y, L_Z with total sigma-support dimension at most delta n in group sigma, the group spans are nearly orthogonal and the gap to U_r is at least 2^(-delta n) - 6(kappa^2 + sqrt(theta) + theta) - 2 kappa - 2 eps_0
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-mixed-concentration
uses: [S2303, S46460, S46461, S46462, S46466, S47380]
assumes: []
concludes: []
related: [S46463, S46465, S44260, S47381]
proofs: [attacks/auto-S46463-mixed-concentration/README.md#02-proof-mixed-concentration]
referees: [attacks/auto-S46463-mixed-concentration/referees.md#03-referee-s47420-s47421]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, conditioning, NORM-BASED]
lean:
statement_sha: 6ec5370fb6e9ed67
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), let $\mu$ be as in [[S46461]], let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ as in [[S2303]], and let $\ell_\sigma(s)$ be the dimension of the support of a stabilizer state $s$ in the $\sigma$-eigenbasis, $\sigma\in\{X,Y,Z\}$. Assume $\epsilon_0<\frac12$. Let $V_2$ be spanned by a finite list of stabilizer states partitioned into three groups $L_X,L_Y,L_Z$ (some possibly empty) with $\sum_{s\in L_\sigma}\ell_\sigma(s)\le\delta n$ for each $\sigma$, and put $V_\sigma=\mathrm{span}\,L_\sigma$,
$$w=\sum_\sigma\sum_{s\in L_\sigma}2^{\ell_\sigma(s)},\quad\theta=|K_r|\mathcal B(w)2^{-n},\quad\kappa=\big(w\,\mathcal B(w)\,2^{-n}\big)^{1/2},\quad\varphi=2^{-\delta n},\quad\eta=6(\kappa^2+\sqrt\theta+\theta).$$
If $\kappa<\frac12$ and $\varphi>\eta+2\kappa+2\epsilon_0$, then $V_2=V_X\oplus V_Y\oplus V_Z$, $U_r\cap V_2=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$, and
$$\mu(U_r,V_2)\ \ge\ \varphi-\eta-2\kappa-2\epsilon_0 .$$

## Description

Toward Conj FF ([[S46463]]). This extends [[S47380]](2), which is the case of one nonempty group (with $\theta$ in place of $\sqrt\theta$), to lists whose terms are concentrated in different Pauli bases.

*Conventions.* The sums written $\oplus$ in the Statement are direct but not orthogonal. For the empty list, put $\mathcal B(0):=1$; then $V_2=0$ and the claim is trivial.

**Proof** (`02-proof-mixed-concentration.md`).
- *Spread across groups.* Support uncertainty ([[S46462]], proof, Lemma 3.2) gives $c_\sigma(s)\le\ell_\tau(s)$ for $s\in L_\tau$, $\tau\ne\sigma$. So in the $\sigma$-basis every $v\in V_\tau$ is a combination of at most $w$ full-support $\mathbb Z_4$-quadratic phases (Lemma B of [[S47380]]), and S2303(2) bounds its peak by $\mathcal B(w)2^{-n}\|v\|^2$.
- *Near-orthogonality.* Every $u\in V_\sigma$ lives on at most $w$ points of the $\sigma$-basis, which gives cosine $\le\kappa$ between different group spans. The three-term frame inequality then gives $\|\sum g_\sigma\|^2\ge(1-2\kappa)\sum\|g_\sigma\|^2$.
- *Each ball.* The ball $\sigma$ sees its own group through the Cauchy–Binet floor [[S46466]](2), and the other groups only up to $\theta$. The component of $g\perp U_r\cap V_2$ inside $H^\sigma_r\cap V_\sigma$ is at most $\kappa$ times the other groups.
- *Sum.* The three-ball form [[S47380]](1) turns the sum into the gap.

At $r\le n/30$, $\mathcal B(w)\le2^{0.23n}$ and $w\le2^{0.1n}$, the error terms total at most $2^{6-0.2795n}$. So $\mu\ge2^{-\delta n-1}$ for $\delta<0.1023$, $n\ge300$ (see [[S47421]]).

Not covered: lists with spread terms as well (the spread case is a separate pull request) and groups whose total support dimension exceeds $\delta n$. NORM-BASED.

## History

- 2026-12-09 created by the S46463 mixed-concentration claim, run 133 (PR 218, stacked on PR 217).
- 2026-12-09 refereed: Correct with minor fixes (fresh-context referee, `03-referee-s47420-s47421.md`). Wording fixes applied: the empty list, direct (not orthogonal) sums, normalisation in step 4, the conclusion $V_2=\bigoplus V_\sigma$ in the proof file. Status set to refereed.
