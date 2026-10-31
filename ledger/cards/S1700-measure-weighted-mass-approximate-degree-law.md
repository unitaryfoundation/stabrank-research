---
id: S1700
aliases: [S1700]
kind: proposition
title: measure-weighted mass law - deg_eps(f) = O((L_mu/eps) log(L_mu/eps)) with L_mu = sum |c_i| 2^(-codim A_i / 2)
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1421]
related: [S1425, S1480, S1702, S1703]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md, attacks/round36-referee/referee-N98.md]
superseded_by:
tags: [approximate-degree, coefficients, extent, sampling, round30]
statement_sha: 7a0cee32e61778db
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ equal $\sum_ic_is_i$ with $c_i\in\mathbb C$ and $s_i=\mathbf 1_{A_i}\tau_i$ unnormalised stabilizer states (values in $\{0\}\cup\mu_4$, support the flat $A_i$), and let $L_\mu=\sum_i|c_i|\,2^{-\mathrm{codim}A_i/2}$. For every $\epsilon\in(0,\frac12)$ there is a polynomial $p\in\mathbb F_2[x_1,\dots,x_n]$ of degree at most $\frac{404L_\mu}{\epsilon}\big(2\log_2\frac{101L_\mu}{\epsilon}+1\big)$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform on $\mathbb F_2^n$.

## Description

The coefficient-mass law [[S1483]] with $L=\sum|c_i|$ replaced by the smaller $L_\mu=2^{-n/2}\sum_i|c_i|\|s_i\|_2$; minimised over decompositions, $L_\mu(f)=\sqrt{\delta(f)\xi(f/\|f\|_2)}$ with $\delta$ the density and $\xi$ the stabilizer extent. Proof: importance sampling with $p_i\propto|c_i|2^{-\lceil\kappa_i/2\rceil}$ and estimator $Y=\Lambda w_i\sigma$ ($w_i=2^{\lceil\kappa_i/2\rceil}$, $\sigma\in\{0,\pm1\}$ a random sign with mean $\mathrm{Re}(u_i\tau_i)$ on $A_i$), whose second moment averaged over $x$ is $\le\sqrt2L_\mu^2$; Chebyshev on average over $x$; the integer $S=\sum_tw_t\sigma_t$ modulo $2^j\approx L_\mu/\epsilon$ determines $f$ on good points; since the weights are powers of $2$, terms with $\mathrm{codim}\ge2j$ vanish modulo $2^j$, and the others enter through Lucas bits, with the flat indicators used exactly (no Razborov products). If $L_\mu^2\le\epsilon$ the density is $\le\epsilon$ and the zero polynomial is an $\epsilon$-approximant (for $L_\mu<\epsilon/(101\sqrt2)$ the displayed bound is negative, and the Statement is read with $\deg0=-\infty$). The $x$-degree count uses the normal form $\mathbf 1_Ai^\ell(-1)^q$ of [[S1421]]. Limits: the random sum of points on $m$ qubits shows no law in $L_\mu$ can beat $\log_2L_\mu-O(\sqrt{\log L_\mu})$, and no law in the weighted $\ell_2$ mass $\sum|c_i|^22^{-\mathrm{codim}A_i}$ exists. It gives [[S1425]] only through a decomposition with $L_\mu\le C\chi^\gamma$, $\gamma<\frac14$, and any such coefficient control is exponential-strength ([[S1702]], [[S1704]]).

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.1, Proposition 1.1.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 2): unbiasedness, second moment $\le\sqrt2L_\mu^2$, Chebyshev, the windows, the vanishing of codimension $\ge2j$ terms modulo $2^j$, Lucas degree $<2^{j+2}$, bit degree $\le2j+1$ and the constants $101$, $404$ re-derived. `uses` gains S1421 (normal form); Description note on the negative-bound regime. Statement unchanged. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N98.md`): Minor. Every constant and the Lucas degree count check; $2^j\le101L_\mu/\epsilon$ holds. Only slip: "$\deg_\epsilon f=0$" in the small case; where the bound is negative, $p=0$ needs $\deg0=-\infty$, as the Description says. |
- 2026-10-31 Per attacks/round36-referee/referee-N98.md, S1483 is never invoked and appears only as a comparison; the referee moves it to related.
