---
id: S47620
aliases: [S47620]
kind: theorem
title: Friedrichs floor counted on the supports - for k stabilizer states, ||P_U a||^2 <= theta_W ||a||^2 on their span with theta_W = sum_sigma min(|K_r|, 2 sum_j binom(l_sigma(s_j), <= r)) 2^(Lambda(k)+6-m_sigma)/(1-2 eps_0); equal support dimensions above n/15 give a floor 1 - 2^(-Omega(n)) at r = n/30
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-dimension-windows
uses: [S36660, S46460, S46461, S47580, S47581]
assumes: []
concludes: []
related: [S46463, S47340, S47380, S47420, S47540, S46465]
proofs: [attacks/auto-S46463-dimension-windows/README.md#02-proof-dimension-windows]
referees: [attacks/auto-S46463-dimension-windows/referees.md#03-referee-s47620]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: f8d2b079d75a06d6
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), $\mu$ as in [[S46461]] and $\Lambda$ as in [[S36660]], and let $V(\ell,r)=\sum_{i=0}^{\min(r,\ell)}\binom\ell i$. For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$ let $\ell_\sigma(s)$ be the dimension of the support of $s$ in the $\sigma$-eigenbasis. Let $s_1,\dots,s_k$ ($k\ge1$) be stabilizer states on $n$ qubits, $V=\mathrm{span}\{s_j\}$, $m_\sigma=\min_j\ell_\sigma(s_j)$, and
$$\theta_W=\frac1{1-2\epsilon_0}\sum_{\sigma\in\{X,Y,Z\}}\min\Big\{|K_r|,\ 2\sum_{j=1}^kV(\ell_\sigma(s_j),r)\Big\}\,2^{\Lambda(k)+6-m_\sigma}.$$
If $\epsilon_0<\frac12$, then $\|P_{U_r}a\|^2\le\theta_W\|a\|^2$ for every $a\in V$. If moreover $\theta_W<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_W$.

## Description

FF ([[S46463]]) for lists whose support dimensions are spread over a window in each basis, including part of the range that [[S47581]] leaves open.

New ingredient: a flat of dimension $\ell$ meets the Hamming ball of radius $r$ in at most $V(\ell,r)$ points (project onto an information set). The amplitudes of a vector of $V$ live on the union of the supports, so only the container points on that union count. [[S47581]] counted all of $K_r$. The minimum dimension $m_\sigma$ still enters through the peak bound [[S47580]]. The statement contains [[S47581]], since the $\min$ is at most $|K_r|$.

Size: let $r\le n/30$ and $k\le n^{2-\epsilon}$.
- If all states share their support dimension $\ell_\sigma\ge\beta n$ in each basis, with $\beta>\frac1{15}$, then $\theta_W\le2^{-\beta(1-h(1/(30\beta)))n+o(n)}$. [[S47581]] needed $\beta>h(1/30)=0.21084\ldots$.
- Example: lists of products of one type ($a_\sigma$ qubits in the $\sigma$-eigenbasis, any placement), whenever every $a_\sigma\le(\frac{14}{15}-c)n$.

Limits:
- A list mixing small and large support dimensions in one basis pays $V(L_\sigma,r)$ for the largest against $2^{m_\sigma}$ for the smallest.
- Support dimensions at most $n/15$ in some basis fall to the concentrated cases [[S47380]] and [[S47420]] only when they are small enough for those cards.
- Like [[S47581]], the length is limited to $k\le n^{2-\epsilon}$ by $\Lambda$.

## Evidence

Proof in `attacks/auto-S46463-dimension-windows/README.md#02-proof-dimension-windows`: the Lemma, then Steps 1 to 3, then the Size paragraph. NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 146, claim PR 223).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`03-referee-S47620.md`). It checked:
  - the Lemma, with $K_r=B_r\cup(\mathbf 1+B_r)$ as in [[S46460]];
  - Step 1 (the amplitudes as stabilizer functions on flats of dimension $\ell_\sigma(s_j)\ge m_\sigma$, [[S47580]] with $N=k$, $d=m_\sigma$; the case $m_\sigma=0$);
  - Step 2 with the factor $1/(1-2\epsilon_0)$, and the floor;
  - the Remark and the Size paragraph (spot check at $\beta=0.1$).

  Fixes applied, Statement unchanged:
  - $h(1/30)=0.21084\ldots$, not $0.2108$;
  - [[S47581]] moved from `related` to `uses`, since Step 1 borrows its Clifford argument;
  - the last step of Step 2 spelled out.
