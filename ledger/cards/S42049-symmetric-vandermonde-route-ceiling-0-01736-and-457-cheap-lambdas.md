---
id: S42049
aliases: [S42049]
kind: theorem
title: barrier - the symmetric Vandermonde route cannot prove c_T >= 0.01736, and at 0.014 it needs at least 457 values lambda in Q(zeta_8) of T-rate strictly between 1 and 1.6415
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-vandermonde-heights
uses: [S0001, S42047, S42052, S42163]
related: [S42161, S42050, S41810]
proofs: [attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights, attacks/auto-S42161-vandermonde-heights/height_count.py]
referees: [attacks/auto-S42161-vandermonde-heights/referees.md#05-referee-s42049]
superseded_by:
tags: [T-state, exponent, T-count, barrier]
lean:
statement_sha: d78b28d08cd1c8d5
---

## Statement

Notation of [[S42047]] and [[S42048]]; $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$, $\beta=h(\alpha\theta)$. For $\lambda\in\mathbb C$ and $k\ge0$ let $\varphi_{\lambda,k}(w)=\binom wk\lambda^{w-k}$ on $\{0,\dots,K\}$ (with $0^0=1$), and $\varphi_{\infty,k}(w)=[w=K-k]$. A *symmetric Vandermonde certificate for $c$* is a finite set $\Lambda\subset\mathbb C\cup\{\infty\}$ with $r(\infty):=0$ together with, for infinitely many even $K$, integers $d_\lambda(K)\ge0$ and a function $f_K$ in the span of $\{\varphi_{\lambda,k}:\lambda\in\Lambda,\ k<d_\lambda(K)\}$ such that $\psi_K=\sum_{x\in\{0,1\}^K}f_K(|x|)|x\rangle$ is nonzero at every $x$ with $|x|\le t_K$ and has at most $2^{\beta K}$ nonzero amplitudes, and such that $\delta_\lambda=\limsup_Kd_\lambda(K)/K$ satisfies $\delta_\lambda\le1/2$ and $h(\delta_\lambda)+c\,r(\lambda)\le A$ for every $\lambda\in\Lambda$.

If a symmetric Vandermonde certificate for some $c\ge0.014$ exists, then:
1. $\sum_{\lambda\in\Lambda\setminus\{0,\infty\}}h^{-1}\big(\max(0,A-c\,r(\lambda))\big)\ge1-2\alpha\theta$, where $h^{-1}$ is the inverse of $h$ on $[0,1/2]$;
2. $\Lambda$ contains at least $457$ values $\lambda\in\mathbb Q(\zeta_8)$ with $1<r(\lambda)<1.6415$;
3. $c<0.01736$.

## Description

What it says. Item 1: a weight function that is nonzero at weight $t_K$ and vanishes on the middle layers (which the support bound forces) is an exponential polynomial with a long run of zeros, so the nonzero finite $\lambda$ must carry total multiplicity at least $(1-2\alpha\theta)K-O(\log K)$ (recurrence argument, Lemma 3.1). Items 2 and 3 combine this with the rate bounds of [[S42052]] (the corrected form of [[S42048]], whose notation the Statement cites; only $r$ and $\mathbb Q(\zeta_8)$ are used from it) and an exact census of $\mathbb Q(\zeta_8)$ by height (`height_count.py`): 329 values of height at most 2 besides $0$ (5 stabilizer), and 16377 of height at most $2^{1.625}$. At $c=0.014$ the values of rate at most 1 supply at most $0.258$ of the required $0.605$, and each value of larger rate supplies less than $h^{-1}(A-0.014)=0.000761$.

Meaning. Heights and nullity do not bar [[S42047]] at $0.014$ (they cap the route at $0.01736$). The route reaches $0.014$ only if hundreds of $\lambda\in\mathbb Q(\zeta_8)$ have amortised exact $T$-rate below $1.6415$, while only the twelve Clifford images of $T$ have known rate below 2 (single-copy Clifford+$T$ synthesis gives integer rates). The question is recorded as [[S42050]].

Limits. Only symmetric (weight-function) decompositions are covered; non-symmetric sums $\sum_\lambda\lambda^{|x|}q_\lambda(x)$ with multilinear $q_\lambda$ of degree $<d_\lambda$ are not.

Proof (pointer `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Section 3: Lemmas 3.1, 3.2 and Theorem 3.3; census `attacks/auto-S42161-vandermonde-heights/height_count.py`).

Does not move [[S41800]] or [[S41810]]; it is a barrier for one route to [[S41810]].

## Evidence

`attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Section 3. Census: `uv run --with numpy python attacks/auto-S42161-vandermonde-heights/height_count.py 1.6415 0.014` (under a second; output quoted in the README).

## History

- 2026-12-02 created by agent A (claim PR #49, ids S42047-S42079).
- 2026-12-02 refereed Correct with minor fixes by a fresh-context referee (`attacks/auto-S42161-vandermonde-heights/referees.md#05-referee-s42049`): Lemmas 3.1, 3.2 and item 1 correct as written; the census script read and found complete; by hand 9 values of height 1, 57 with $\log_2H\le1/2$, 329 with $H\le2$; $h^{-1}$ values and the arithmetic checked; 1913, 16377 and $c^*=0.017359$ accepted from the script. Defect 1 (proof of item 2 used $A/c\le1.6415$, false since $A/0.014=1.6415243$) repaired in the proof file with the referee's ideal-count tail bound, outside the Statement; item 2 holds (at least 458). Defect 2 (height formula of [[S42048]]) handled by [[S42052]].
