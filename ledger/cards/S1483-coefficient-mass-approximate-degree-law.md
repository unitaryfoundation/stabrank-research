---
id: S1483
aliases: [S1483]
kind: proposition
title: coefficient-mass law - deg_eps(f) = O((L/eps) log(L/eps)) with L the sum of |c_i|, independent of the number of terms
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001]
related: [S1421, S1425, S1480, S0340]
proofs: [attacks/round29-depth/44-approx-degree.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [approximate-degree, coefficients, sampling, round29]
lean:
statement_sha: 0a6822144594b588
---

## Statement

If $f:\mathbb F_2^n\to\{0,1\}$ equals $\sum_ic_is_i$ with $c_i\in\mathbb C$ and $s_i$ unnormalised stabilizer states (values in $\{0\}\cup\mu_4$), and $L=\sum_i|c_i|$, then for every $\epsilon\in(0,\frac12)$ there is an $\mathbb F_2$-polynomial of degree at most $(48L/\epsilon+2)(\lceil\log_2(64L^2/\epsilon^2+2/\epsilon)\rceil+3)$ agreeing with $f$ on all but an $\epsilon$ fraction of $\mathbb F_2^n$; if every $s_i$ has full support, degree $3(48L/\epsilon+2)$ suffices.

## Description

Sample $k=\lceil32L^2/\epsilon\rceil$ terms with probability $|c_i|/L$ and replace each by a random sign with mean $\mathrm{Re}(u_is_i(x))$ ($u_i=c_i/|c_i|$), a Boolean function of the term's three features; the count $N$ of $+1$'s determines $f$ on most $x$ through $N\bmod2^j$ with $2^j\approx48L/\epsilon$, and a function of $N\bmod2^j$ has degree $<2^j$ in the bits (Lucas); flats are replaced by Razborov's products. Unlike [[S1421]] it uses the linear relation (unbiasedness $\mathbb E\sigma=f/L$), so it escapes the pointwise cap [[S1480]]: $\delta_0=2^{-n}\sum_y(-1)^{y\cdot x}$ has $2^n$ terms but $L=1$. With Smolensky, the least coefficient mass of MOD$_3$ is $\ge c\sqrt n/\log n$. It gives [[S1425]] only if some decomposition has $L\le C\chi^\gamma$ with $\gamma<1/4$; Cramer's rule gives only $L\le M^{M/2+1}$ for a rank-attaining one.

## Evidence

`attacks/round29-depth/44-approx-degree.md` Proposition 3.4.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 refereed Correct by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section S1483): unbiasedness $\mathbb E\sigma=f/L$, Chebyshev with $k=\lceil32L^2/\epsilon\rceil$, the two $N$-windows inside an interval of length $3k/(4L)$, $2^j\le48L/\epsilon+2$, Lucas ($N\bmod2^j$ is a polynomial in $e_{2^b}$, $b<j$, of degree $\le2^j-1$), the bits $b_t=\beta_t(1+\mathbf 1_A)+\mathbf 1_AG_t(\ell,q)$ of degree $\le3$ in $x$, and Razborov's product with $s=\lceil\log_2(2k/\epsilon)\rceil$ re-derived; the output is an $\mathbb F_2$-polynomial (all steps are $\mathbb F_2$ operations; the real numbers enter only in choosing the samples), and $\deg_\epsilon$ is the uniform-measure $\mathbb F_2$ notion. ($f\equiv0$ is trivial; otherwise $L\ge1$.) Status set to refereed.
