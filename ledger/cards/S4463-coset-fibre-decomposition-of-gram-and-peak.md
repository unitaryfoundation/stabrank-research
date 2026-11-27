---
id: S4463
aliases: [S4463]
kind: theorem
title: Coset fibre decomposition - G of a union of cosets is a direct sum over fibres, peak = 1/nu times a K-term peak on the fibre, and lambda_min of an independent group
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4460]
assumes: []
concludes: []
related: [S2385, S2300]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T03.md]
superseded_by:
tags: [gram, peak, additive-structure, chevalley-warning, full-support, round39]
lean:
statement_sha: 75e6719382ea7c9e
---

## Statement

Let $W$ be the group of phases normalised at $x_0$, $H\le W$ a finite subgroup, $Q:\mathbb F_2^n\to\widehat H$, $Q(x)(h)=h(x)$, $F_y=Q^{-1}(y)$, $\nu(y)=|F_y|2^{-n}$, $F$ the fibre through $x_0$, $\nu_0=\nu(Q(x_0))$. Let $\theta_1,\dots,\theta_K\in W$ lie in distinct cosets and $S=\bigcup_t\theta_tH$. Then (a) $\mathrm{span}S=\bigoplus_y\mathrm{span}(\theta_t|_{F_y})$. (b) $G(S)$ is unitarily equivalent to $\bigoplus_y|H|\nu(y)G^{(y)}$, $G^{(y)}=(\mathbb E_{F_y}\bar\theta_t\theta_{t'})_{t,t'}$, zero when $F_y=\emptyset$. (c) $K_{\mathrm{span}S}(x_0)=\nu_0^{-1}\max_b|\sum_tb_t|^2/\mathbb E_F|\sum_tb_t\theta_t|^2$. (d) If $H\cong\mathbb Z_2^a\times\mathbb Z_4^b$ is linearly independent as a list of functions, then $\lambda_{\min}(G(H))=|H|\min_y\nu(y)\ge2^{-a-b}\ge|H|^{-1}$, $K_{\mathrm{span}H}(x_0)=\nu_0^{-1}\le2^{2a+3b}\le|H|^2$, and every sublist $S\subseteq H$ has $\lambda_{\min}(G(S))\ge\lambda_{\min}(G(H))$.

## Description

Additive structure as a decomposition, not a bound. Clause (d) is tight on the tower ($\lambda_{\min}=1/|H|$, $K=|H|^2$) and on $h=i^{x_1+x_2+x_3}$ ($\lambda_{\min}=\frac12$, $K=8$); the bound $2^{2a+3b}$ is the term $2^{2d+\ell'}$ of S2385. By (d), the exponential smallness of S4461 needs $\langle S\rangle$ dependent. Clause (c) names what is missing after a group is paid for: a $K$-term peak on a quadratic variety $F$, for which no bound is known beyond restriction to a flat. Proof: $\mathrm{span}H$ is the space of functions constant on fibres, Fourier transform in $H$ blockwise, Warning's second theorem for (d).

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Sections 2, 3.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T03.md`): Correct. $\mathrm{span}H$ is the functions constant on fibres, and the unitary is a blockwise Fourier transform. A $4\times4$ example with $\theta_2=(-1)^{x_1}$ gave spectrum $\{2,1,1,0\}$ both ways. Degrees give (d). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
