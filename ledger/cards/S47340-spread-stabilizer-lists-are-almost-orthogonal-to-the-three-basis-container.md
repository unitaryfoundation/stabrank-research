---
id: S47340
aliases: [S47340]
kind: theorem
title: Spread stabilizer lists are almost orthogonal to the three-basis container - ||P_(U_r) g||^2 <= 3 |K_r| B(w) 2^(-n) ||g||^2 / (1 - 2 |K_r| 2^(-n/2)), where w is the largest sum of 2^(support codimension) over the list in the X, Y or Z basis
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-three-basis-uncertainty
uses: [S0001, S2303, S35820, S36820, S46460, S46461]
assumes: []
concludes: []
related: [S46463, S46465, S46466, S46462, S37570]
proofs: [attacks/auto-S46463-three-basis-uncertainty/README.md#02-proof-spread-floor]
referees: [attacks/auto-S46463-three-basis-uncertainty/referees.md#03-referee-s47340-s47341]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: 57ca463580adcbd8
---

## Statement

Let $K_r$, $H^\sigma_r$ and $U_r=H^X_r+H^Y_r+H^Z_r$ be as in [[S46460]] ($0\le r<n/6$), let $\mu$ be as in [[S46461]], and let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ as in [[S2303]]. For a stabilizer state $s$ on $n$ qubits and $\sigma\in\{X,Y,Z\}$, let $c_\sigma(s)$ be the codimension of the support of $s$ in the $\sigma$-eigenbasis. For a nonempty list $\mathcal L=(s_1,\dots,s_k)$ of stabilizer states, put $w(\mathcal L)=\max_\sigma\sum_{j\le k}2^{c_\sigma(s_j)}$. Let $V_2=\mathrm{span}\,\mathcal L$, $\epsilon=|K_r|2^{-n/2}$ and $\theta=|K_r|\,\mathcal B(w(\mathcal L))\,2^{-n}$. If $\epsilon<\frac12$, then every $g\in V_2$ satisfies
$$\|P_{U_r}g\|^2\ \le\ \frac{3\theta}{1-2\epsilon}\,\|g\|^2 .$$
If moreover $3\theta<1-2\epsilon$, then $U_r\cap V_2=0$ and $\mu(U_r,V_2)\ge1-\frac{3\theta}{1-2\epsilon}$.

## Description

Partial answer to Conj FF ([[S46463]]), for lists that are spread in all three Pauli bases. Since $|K_r|\le2^{1+0.2109n}$ at $r\le n/30$, the gap is $1-2^{-\Omega(n)}$ whenever $12\sqrt{w\log_2(2w)}\le(0.789-\eta)n-4$, that is, for lists of weight $w=o(n^2/\log n)$. No floor $2^{-\delta n}$ is lost, against the product bound of [[S46466]], which needs the total support dimension in one basis to be at most $\delta n$.

Mechanism. The three containers are pairwise nearly orthogonal, since mutually unbiased product bases give $\|P_{H^\sigma_r}P_{H^\tau_r}\|\le\epsilon$. In each basis, a stabilizer state with support codimension $c$ is a combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases. The $\ell^\infty$ form of S2303(2) then bounds the mass of any combination on the $|K_r|$ points of $K_r$. This is the same mechanism as the uncertainty step of Lemma Q ([[S36820]]).

Not covered: lists with states of large support codimension in every basis, such as $|0\rangle^{\otimes n/3}|{+}\rangle^{\otimes n/3}|{+i}\rangle^{\otimes n/3}$. NORM-BASED.

## History

- 2026-12-09 created by the S46463 claim, run 129 (PR 216).
- 2026-12-09 refereed Correct by a fresh-context referee (`03-referee-S47340-S47341.md`). Its numeric remark ($\epsilon<\frac14$ holds from $n\ge11$, not $n\ge10$) concerns the proof file's numbers section, not the Statement, and is fixed there.
