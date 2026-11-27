---
id: S4495
aliases: [S4495]
kind: theorem
title: a symmetric function is a combination of full-support phases of defect at most delta iff its weight function is a polynomial of degree at most delta on each residue class mod 4; the layer needs exactly N_k - 1
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S1663, S4490]
assumes: []
concludes: []
related: [S1664, S1666, S4496, S4499]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T10.md]
superseded_by:
tags: [symmetry, full-support, Dicke, defect, round39]
lean:
statement_sha: 7f999b56f45d9fc9
---

## Statement

For $\delta\ge0$ let $\mathcal P_\delta$ be the space of $F:\{0,\dots,n\}\to\mathbb C$ whose restriction to each residue class mod 4 is a polynomial of degree at most $\delta$, and for $F\ne0$ let $\delta(F)$ be the least such $\delta$. Let $\delta(\phi)$ be the defect of [[S1663]]. For $\omega\in\mu_4$, $E\subseteq[n]$ put $\phi_{E,\omega}(x)=\omega^{|x|}(-1)^{|x_E|}$, and $\mathcal F_\delta=\{\phi_{E,\omega}:\omega\in\mu_4,\ |E|\le\delta\}$. Let $f(x)=F(|x|)$ on $\mathbb F_2^n$.

1. If $f$ is a linear combination of normalised full-support phases of defect at most $\delta$, then $F\in\mathcal P_\delta$.
2. If $F\in\mathcal P_\delta$, then $f\in\mathrm{span}\,\mathcal F_\delta$.
3. Always $\delta(F)\le\lfloor n/4\rfloor$, and for $f=\mathbf 1_{\Lambda_k}$, $\delta(F)=N_k-1$, where $N_k=\#\{w\in[0,n]:w\equiv k\bmod4\}\ge\lfloor(n+1)/4\rfloor$.
4. For every decomposition $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ into normalised phases, $\sum_j2^{\delta(\phi_j)}\ge2^{\lfloor n/2\rfloor}$. So some term has defect at least $\lfloor n/2\rfloor-\log_2s$.

## Description

The exact form of the mod 4 wall of round 15 for full-support phases. Clause 1 is the averaging argument of S1666 and of S4488 (line L04): a phase of defect $d$ averages over the layer $w$ to $\sum_a\Pr[x_\Delta=a\mid|x|=w]\,\theta_a(w-|a|)$, with $\theta_a$ of period 4 on all integers and the probability a polynomial of degree $d$ in $w$. No interior window is needed here, unlike S1666, whose pieces may be local.

Clause 2 is the new direction. $\mathrm{Av}\,\phi_{E,\omega}(w)=\omega^w\kappa_{|E|}(w)$, where $\kappa_e$ has exact degree $e$, its leading coefficient being $(-2)^e/n^{\underline e}$. So these span $\omega^w$ times all polynomials of degree at most $\delta$, and the discrete Fourier transform on $\mathbb Z_4$ separates the residue classes. Only products of one-qubit phases are used.

Clause 3 is Lagrange interpolation; on the class of $k$, the function $[w=k]$ needs degree exactly $N_k-1$. So the threshold has no dependence on $k$ beyond rounding, for all $0\le k\le n$.

Clause 4 is [[S4490]](1) on the span of $\lfloor n/2\rfloor$ disjoint pairs: a twin pair gives a vector in the radical of the class on that span. The proof gives the sharper $\sum_j2^{u_j}\ge2^p$ for any $p$ disjoint pairs, with $u_j$ the number of pairs that are not twin pairs of $\phi_j$. That form is an equality on the tower, with the pairs taken as its blocks. For small $s$ clause 4 beats clause 3 by a factor near 2.

Tests: $n=3$: $\delta_0=\frac14\sum_\omega\omega^{|x|}$, $\delta=0$. $n=4$: $\delta_0=\frac18\sum_\omega(\phi_{\emptyset,\omega}+\frac14\sum_k\phi_{\{k\},\omega})$, checked at all weights. $n=4$, $k=1$: $N_1=1$, $\delta=0$.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 6 (Theorem 6.1, Proposition 6.3).

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T10.md`): Correct. Falling-factorial average with period-4 slices; $\kappa_e$ leading coefficient $(-2)^e/n^{\underline e}$ plus the $\mathbb Z_4$ transform; Lagrange; twin pairs lie in the radical on $Z$. Tests at $n=3,4$ recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
