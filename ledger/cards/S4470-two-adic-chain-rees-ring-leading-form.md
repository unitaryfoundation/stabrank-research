---
id: S4470
aliases: [S4470]
kind: proposition
title: The 2-adic chain of a full-support span counts Smith exponents, lies in Reed-Muller codes, and its leading forms are the Rees symbol
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100]
assumes: []
concludes: []
related: [S1481, S4374, S0763, S2107]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T05.md]
superseded_by:
tags: [round39, full-support, chain, reed-muller, smith-normal-form, symbol]
lean:
statement_sha: 85184d4b2b178355
---

## Statement

Let $\phi_1,\dots,\phi_s$ be independent $\mu_4$-valued Clifford phases on $\mathbb F_2^n$, $E$ the $2^n\times s$ matrix with these columns, $a_1\le\dots\le a_s$ its Smith exponents over $R$, $L=\sum_jR\phi_j$, and $C_t$ the reduction modulo $\varpi$ of $\varpi^{-t}(L\cap\varpi^tR^{2^n})$. Let $\mathcal S=\bigoplus_{T\subseteq[n]}R\,\varpi^{|T|}x^T$ inside the functions on $\mathbb F_2^n$, and $\Lambda=\mathbb F_2[u_1,\dots,u_n]/(u_j^2)$, graded by degree. Then:

1. $\dim C_t=\#\{i:a_i\le t\}$.
2. $\mathcal S$ is a subring containing all $\mu_4$-valued Clifford phases, $\mathcal S/\varpi\mathcal S=\Lambda$ with $u_j=\varpi x_j$, and the reduction $\sigma:\mathcal S\to\Lambda$ satisfies $\sigma(\phi\phi')=\sigma(\phi)\sigma(\phi')$, with $\sigma(\epsilon\, i^{x^TBx})$ depending only on $B$ modulo 2 for $\epsilon\in\mu_4$.
3. If $\sum_lz_l\phi_l=\varpi^th$ with $z_l\in R$, $h\in R^{2^n}$, then $\sigma(\sum_lz_l\phi_l)$ vanishes in degrees below $t$, $\deg_{\mathbb F_2}\bar h\le t$, and the degree-$t$ part of $\bar h$ equals the degree-$t$ part of $\sigma(\sum_lz_l\phi_l)$ with $u_j$ read as $x_j$. In particular $C_t\subseteq\mathrm{RM}(t,n)$.

## Description

The chain of the line "2-adic chain" made precise. $\mathcal S$ is a Rees ring, with $u_j^2=\varpi u_j$. The phase $i^{x^TBx}$ is the product of the factors $1+(i^{B_{jj}}-1)x_j$ and $1+((-1)^{B_{jk}}-1)x_jx_k$, each in $\mathcal S$. Clause 3 compares coefficients: if $g=\sum\gamma_Tu^T=\varpi^th$, then $h_T=\gamma_T\varpi^{|T|-t}$, and $h$ is integral exactly when all $h_T$ are, by Moebius inversion. This gives S4374(1) and the full-support case of S1481 in one line. Clause 3 with $h=\delta_0$ gives depth at least $n$, and if the depth is exactly $n$ then $\sum_l\bar z_l\sigma(\phi_l)=u_1\cdots u_n$. If the depth exceeds $n$, the symbol sum is $0$ and carries no information.

Checks: $s=1$: $C_t=\langle\mathbf 1\rangle$. $\{1,(-1)^x\}$ on $\mathbb F_2$: exponents $0,2$, $C_2=\langle1,x\rangle$. $\{1,i^x\}$: exponents $0,1$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 1, Proposition 1.1.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T05.md`): Correct. Smith basis over the DVR gives clause 1; the product formula with $-2x_jx_k=iu_ju_k$ and $(i^a-1)/\varpi\in R$ gives clause 2; $h_T=\gamma_T\varpi^{\lvert T\rvert-t}$ with Moebius integrality gives clause 3. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L03-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
