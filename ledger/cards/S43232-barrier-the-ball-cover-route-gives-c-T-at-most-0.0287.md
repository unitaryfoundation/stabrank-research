---
id: S43232
aliases: [S43232]
kind: theorem
title: barrier - the ball-cover route (S42163, S41822, S42047, S42085) gives c_T at most 0.0287 with single circuits, ball-supported sums or Vandermonde certificates; 7/100 needs sums of at least two outputs on at most 0.3283 K T states, some leaving the ball
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-ball-cover-nullity
uses: [S42047, S42052, S42085, S42089, S42163, S42164, S41822, S43230, S43231]
related: [S43105, S42161, S42084, S42049]
proofs: [attacks/auto-S42161-ball-cover-nullity/README.md]
referees: [attacks/auto-S42161-ball-cover-nullity/referees.md#02-referee]
superseded_by:
tags: [T-state, exponent, T-count, barrier, stabilizer-nullity]
lean:
statement_sha: cefaa109827c45ff
---

## Statement

Let $A_0=0.02298134$, and let $\theta,\alpha,t_K$ be as in [[S42163]].
(a) If every $\psi_K$ in [[S42161]] is a single output (one summand) on $n_K\le\tau K+o(K)$ copies of $|T\rangle$, then $\tau\ge1$, so the bound $c_T\ge A_0/\tau$ of [[S42164]] is at most $A_0$.
(b) If $T_{\rm post}$ in [[S41822]](3) counts single postselected circuits, then $\tau_{\mathrm{Dicke}_2}\ge1$, so the bound of [[S41822]](3) is at most $0.02298384$.
(c) If $\Lambda$, $c$ and $(\delta_\lambda)$ satisfy the hypotheses of [[S42047]], then $c<A_0$.
(d) If [[S42084]] has a yes with $(\tau,\varepsilon)$ in which every summand of $\phi_{K,t_K}$ is supported in $\{x:|x|\le t_K\}$, then $(A_0-\varepsilon)/\tau<0.02864$.
(e) Hence each bound in (a)-(d) is below $7/100$. Through [[S42164]], $c_T\ge7/100$ needs a yes to [[S42161]] with $\tau\le A_0/0.07=0.32830\ldots$, and then, by (a) and [[S42089]](3) at $\varepsilon=0$, each $\psi_K$ has at least two summands and some summand is not supported in $\{x:|x|\le t_K\}$.

## Description

(a) is [[S43230]](3) and (b) is [[S43231]], both through the monotonicity of stabilizer nullity. (c): $h(\delta_\lambda)<A_0$ forces $\delta_\lambda<0.0025$, so the five stabilizer values $\{0,\pm1,\pm i\}$ carry less than $0.0125<1-\alpha\theta$. Hence $\Lambda$ holds another $\lambda$, of finite rate, in $\mathbb Q(\zeta_8)$ with $r(\lambda)\ge1$ by [[S42052]](2),(3), and $c<A_0/r(\lambda)$ when $c>0$. (d): [[S42089]](3) gives $\tau\ge0.80264-3.152835\varepsilon$, and $(A_0-\varepsilon)/(0.80264-3.152835\varepsilon)$ decreases on $[0,A_0]$ because $3.152835A_0<0.80264$; its value at $0$ is $0.028632\ldots$ (for $\varepsilon\ge A_0$ the ratio is at most $0$). (e): a $\psi_K$ of [[S42161]] fills the top layer of the ball, so [[S42089]](3) applies with $\varepsilon=0$ whenever all its summands lie in the ball, and gives $\tau\ge0.80264$.

Reading for [[S43105]]. Every certificate of [[S42047]] stays below $A_0$, whatever the rates (so [[S42782]] cannot help there), and the synthesis questions [[S42161]] and [[S42084]] (and [[S42086]], [[S42262]] through them) can reach $7/100$ only through sums of at least two outputs on at most $0.3283K+o(K)$ copies, some of them not supported in the ball (for [[S42084]], whose state lies in the ball, these must also cancel outside it). Not covered: such sums, and uses of [[S42163]] or [[S41822]] other than through outputs of $|T\rangle^{\otimes n}$.

## Evidence

`attacks/auto-S42161-ball-cover-nullity/README.md#01-ball-cover-nullity`, Theorem 8.

## History

- 2026-12-02 proved by agent D (claim S42161, PR 109).
- 2026-12-02 refereed Correct with minor fixes by a fresh-context referee (`02-referee.md`): constants and the use of S42047, S42089(3) checked; title and Reading reworded (cancellation outside the ball is forced only for S42084); (e) holds for all large $K$, as S42161 quantifies.
