---
id: S4318
aliases: [S4318]
kind: proposition
title: Lambda+ (straightening) route is Bravyi-Gosset-hard even target-relative, with the exact extent xi(T)^m
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round37-referee
uses: [S0001, S0004, S0040]
assumes: []
concludes: []
related: [S0059, S2300, S2301, S3424]
proofs: [attacks/round24-k5/05-straighten.md, attacks/round37-referee/referee-R22.md]
referees: [attacks/round37-referee/referee-R37.md]
superseded_by:
tags: [barrier, Dicke, successor, round37]
lean:
statement_sha: 81eb6c86e89b362e
---

## Statement

Let $\xi$ be the stabilizer extent, $\xi(T)=4-2\sqrt2$, so $\log_2\xi(T)=0.22844\ldots$. For a stabilizer-spanned $V$ let $\Lambda^+(V)=\max_S\lambda_{\min}(G_S)$ over stabilizer bases $S$ of $V$, $G_S$ the Gram matrix of unit vectors. Let $0<\delta<1$, $0\le\beta<\infty$, $q=((1-\delta)/(1+\delta))^2$, $\psi=D^n_5$, $m=n-6$.

1. (05 Prop 1.2) For $\epsilon>0$ let $\phi_\epsilon=(\psi+\epsilon|1^6\rangle|T\rangle^{\otimes m})/\sqrt{1+\epsilon^2}$. Then $\xi(\phi_\epsilon)\ge\frac{\epsilon^2}{1+\epsilon^2}\xi(T)^m$, by the witness $|1^6\rangle\otimes y_0$, and this is $\ge\frac{\epsilon^2}2\xi(T)^m$ for $\epsilon\le1$. Hence if $\Lambda^+(V)\ge(\dim V)^{-\beta}$ for the span $V$ of every minimum-length decomposition of every $\delta$-approximant of $\psi$, for all $n$, then $\chi(T^{\otimes m})\ge2^{\Omega(m)}$.
2. (05 Prop 1.3) If $R^{1+\beta}<q/F(\psi)$, then $\chi_\delta(\psi)>R$ if and only if $\Lambda^+(V)\ge(\dim V)^{-\beta}$ for every stabilizer-spanned $V$ with $\mathrm{dist}(\psi,V)\le\delta$ and $\dim V\le R$.

## Description

Corrected form of [[S0059]], whose literal decimal fails (`attacks/round37-referee/referee-R22.md`). R22 rated it Minor at $\xi(T)^m$; since the sealed decimal is false, round 37 treats it as Overclaimed.

What was wrong. S0059 sealed extent $\ge\epsilon^22^{0.2285m}/2$. The exact exponent is $\log_2(4-2\sqrt2)=0.228447$ ([[S3424]]), which rounds to $0.2284$. Since $\sqrt\xi$ is a norm, $\xi(\phi_\epsilon)\le(\sqrt N+\epsilon\,\xi(T)^{m/2})^2/(1+\epsilon^2)$ with $N=\binom n5$ and $\xi(D^n_5)\le N$; at $\epsilon=\frac12$, $m=2\cdot10^4$ this is below $\epsilon^22^{0.2285m}/2$. Also the factor $\frac12$ needs $\epsilon\le1$, which the route has from $\epsilon\le\delta<1$ and the sealed text omits. Bravyi-Gosset hardness is unaffected.

What changed. $2^{0.2285m}$ becomes $\xi(T)^m$, with the sharper factor $\epsilon^2/(1+\epsilon^2)$ and the range of $\frac12$ stated. The two propositions are written out, since S0059 left the classes and the cap unsealed. "Goal-equivalent" is clause 2. [[S0040]] enters `uses` for $F$ and $\chi_\delta$. Multiplicativity $\xi(T^{\otimes m})=\xi(T)^m$ is literature (Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019) and has no card here.

Proof. (1) Take $y_0$ an optimal dual witness for $T^{\otimes m}$, $|\langle y_0,s\rangle|\le1$ for unit stabilizers $s$. Then $y=|1^6\rangle\otimes y_0$ is a witness on $n$ qubits, and $\psi$ vanishes on $\{x_1=\dots=x_6=1\}$, so $|\langle y,\phi_\epsilon\rangle|^2=\frac{\epsilon^2}{1+\epsilon^2}\xi(T^{\otimes m})$. With $\epsilon=\delta$: $\|\psi-\phi_\epsilon\|\le\epsilon$, and an optimal span has $r\le N+\chi(T^{\otimes m})$. Fact 1.1, $\xi(\eta)\le r/\Lambda^+(V)$, gives $\frac{\delta^2}2\xi(T)^m\le r^{1+\beta}$. (2) For $\phi\in V$ with $\|\psi-\phi\|\le\delta$: $\frac{1-\delta}{1+\delta}\|\phi\|\le|\langle\psi,\phi\rangle|\le\sqrt{Fr/\Lambda^+(V)}\,\|\phi\|$, so $r\ge q\Lambda^+(V)/F$. If $\chi_\delta(\psi)>R$ the class is empty. If $\chi_\delta(\psi)\le R$, an optimal span with the hypothesis gives $r^{1+\beta}\ge q/F>R^{1+\beta}$, a contradiction.

## Evidence

- `attacks/round24-k5/05-straighten.md`, Fact 1.1, Props 1.2, 1.3.
- `attacks/round37-referee/referee-R22.md`, notes on S0059.

## History

- 2026-10-31 created in round 37 by agent Y15 as the corrected form of S0059.
- 2026-10-31 Created as corrected form of S0059: exact extent $\xi(T)^m$, both propositions written out, S0040 in uses; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R37.md`): Correct. Witness, extent value, Fact 1.1, $\lVert\psi-\phi_\delta\rVert\le\delta$, master inequality and both directions of clause 2 rederived. The only literature input is $\xi(T^{\otimes m})=\xi(T)^m$, which the card names. |
