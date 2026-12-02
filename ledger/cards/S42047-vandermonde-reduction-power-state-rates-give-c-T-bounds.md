---
id: S42047
aliases: [S42047]
kind: theorem
title: Vandermonde reduction - cheap power states (|0>+lambda|1>)^l for enough lambda give lower bounds on c_T through the ball-cover theorem
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-vandermonde-heights
uses: [S0001, S0300, S42163]
related: [S42161, S42164, S42084, S42052, S42049, S41810]
proofs: [attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights]
referees: [attacks/auto-S42161-vandermonde-heights/referees.md#02-referee-s42047-a, attacks/auto-S42161-vandermonde-heights/referees.md#03-referee-s42047-b]
superseded_by:
tags: [T-state, exponent, T-count, reduction]
lean:
statement_sha: 403e700a1f9ff1c5
---

## Statement

Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $\theta=42895/10^5$, $\alpha=46010/10^5$, $A=0.02298134$, $h$ the binary entropy and $c_T=\lim_n\frac1n\log_2\chi(|T\rangle^{\otimes n})$. A *stabilizer map* from $m$ to $l$ qubits is $v\mapsto(I_l\otimes\langle0^a|)\,C\,(v\otimes|0^b\rangle)$ with $C$ a Clifford unitary on $m+b=l+a$ qubits. For $\lambda\in\mathbb C$ let $P_\lambda=|0\rangle+\lambda|1\rangle$, let $m_l(\lambda)\in\mathbb Z_{\ge0}\cup\{\infty\}$ be the least $m$ such that $P_\lambda^{\otimes l}$ is a nonzero multiple of the image of $|T\rangle^{\otimes m}$ under a stabilizer map, and let $r(\lambda)=\lim_{l\to\infty}m_l(\lambda)/l$ (the limit exists and equals $\inf_lm_l/l$).

If $\Lambda\subset\mathbb C$ is finite, $c>0$, and $\delta_\lambda\in[0,1/2)$ for $\lambda\in\Lambda$ satisfy $\sum_{\lambda\in\Lambda}\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+c\,r(\lambda)<A$ for every $\lambda\in\Lambda$, then $c_T\ge c$.

## Description

What it says. Every function of the Hamming weight on $\{0,\dots,N\}$ is a combination of the $N+1$ functions $\binom wk\lambda^{w-k}$ ($k<d_\lambda$, $\sum d_\lambda=N+1$; confluent Vandermonde), and $\sum_x\binom{|x|}k\lambda^{|x|-k}|x\rangle$ is a sum of $\binom Kk$ product states $|1\rangle^S\otimes P_\lambda^{\otimes S^c}$. Taking $N=K-t_K$, the state that is $1$ on the Hamming ball of radius $t_K$ and $0$ on weights $t_K<w\le K-t_K$ satisfies the hypotheses of [[S42163]] and is a sum of $\sum_\lambda2^{h(\delta_\lambda)K}$ product states, each made from about $r(\lambda)K$ $T$ states. Comparing with [[S42163]] gives the bound.

Meaning. This is a route to [[S41810]] that bypasses [[S42161]] (which asks for $2^{o(K)}$ terms): one pays the entropy $h(\delta_\lambda)$ for the number of terms and needs only many single-qubit values $\lambda$ whose power states are cheap. $\lambda=0$ ($r=0$) is the computational-basis decomposition and can carry only $\delta_0<h^{-1}(A)=0.00224$. How far the route can go is bounded in [[S42052]] and [[S42049]]; the remaining question is [[S42050]].

Proof (pointer `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Section 1: Lemma 1.1, Lemma 1.2, Theorem 1.3).

Does not move [[S41800]] or [[S41810]] by itself: it is a reduction, and the known values of $r$ are far too few ([[S42049]]).

## Evidence

`attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Theorem 1.3.

## History

- 2026-12-02 created by agent A (claim PR #49, ids S42047-S42079).
- 2026-12-02 refereed by two fresh-context referees, both Correct with minor fixes (`attacks/auto-S42161-vandermonde-heights/referees.md#02-referee-s42047-a`; `attacks/auto-S42161-vandermonde-heights/referees.md#03-referee-s42047-b`, who proved the Statement independently before reading the proof). Fixed in the proof file after the reports, outside the Statement: $m_l\le m_{l+1}$ (so the rate limit exists also when some $m_l=\infty$), and $\varepsilon<1/2-\max_\lambda\delta_\lambda$ in Theorem 1.3.
