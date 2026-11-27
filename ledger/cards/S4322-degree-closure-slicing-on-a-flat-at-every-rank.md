---
id: S4322
aliases: [S4322]
kind: theorem
title: Slicing on a flat at every full-support rank when the congruent sum has low digit degree
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0047, S2620, S2880, S3783, S3797, S4170, S4320]
assumes: []
concludes: []
related: [S3025, S3880, S3881, S3882, S3885, S4041, S4325]
proofs: [attacks/round38-prove/P01-note.md#S4322]
referees: [attacks/round38-prove/referee-Q01.md]
superseded_by:
tags: [Dicke, subflat-closure, full-support-absorption, reed-muller, round38]
lean:
statement_sha: 660023f184b0c677
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]] ($k\ge2$), let $F\subseteq\mathbb F_2^n$ be an affine flat of dimension $d>T_*$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F)\ne\emptyset$ and $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$. Let $\rho:=\dim_{\mathbb Q(i)}\mathrm{span}\{\tau_l|_F:l\in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}$, let $r$ be the relative linear-part rank of this family on $F$ ([[S2620]]), and put $A:=2(\rho-1)+r$. If
$$2(d-a_N)>(k+A)(e_{\mathrm{sh}}+2),$$
then, with $E=U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$, one has $(F\cap\Lambda_k)\setminus E\subseteq\mathrm{cl}_k(E)$, and
$$|F\cap\Lambda_k|\le|L(F)|\,D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k).$$

## Description

A new regime for the slicing inequality of S3881, S3882, S3885, with no bound on $\rho$. At $e_{\mathrm{sh}}=0$ the condition is $d\ge a_N+k+A+1$.

Proof idea. Those cards expand $g$ into rays and pay for the rays' depth. This card does not expand $g$. After dividing by one phase, $\varpi^{e_{\mathrm{sh}}}g$ is a function of $\rho-1$ relative phases, so each of its $\varpi$-adic digits is a Boolean function of degree $\le A$ on $F$. In the closure pairing the witness $p_1$ of degree $\le k$ times a digit has degree $\le k+A$, and S4170(1) at that degree bounds the sum over the isolating flat. At $e_{\mathrm{sh}}=0$ this is parity: $g\bmod\varpi$ has degree $\le A$, and $p_1g$ sums to zero over a flat of dimension $>k+A$.

Compared with S3882: the slope in $e_{\mathrm{sh}}$ is worse, $\frac{k+A}2$ against $\frac k2$, so it serves small $e_{\mathrm{sh}}$. At $e_{\mathrm{sh}}=0$, $k=7$, $\rho\le4$ it holds at every $d>T_*=a_N+17$, whatever $a_{\max}(V)$ is, while S3882 needs $d\ge r+a_N+24$. So it covers part of S3023(2b), the regime S3025 could not prove. At $e_{\mathrm{sh}}=0$, $k=5$, $\rho\le3$ it holds at every $d>T_*=a_N+12$.

X2's Example E does not contradict it: there $\rho=4096$ and $d-a_N=5$.

## Evidence

`attacks/round38-prove/P01-note.md`, section S4322.

## History

- 2026-10-31 created in round 38 by agent P01.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q01.md`): Correct. Digits have degree $\le A$; S4170(1) at parameter $K$ gives $v(\Sigma_t)\ge e+1$. I re-derived the transfer of S2880 to $F$. Checked $k=2$, $\rho=1$, $e_{\mathrm{sh}}=0$, $S\subseteq E$. |
- 2026-10-31 attacks/round38-prove/P01-report.md: new slicing regime by digit degree, every rank; covers part of S3023(2b) at $e_{\mathrm{sh}}=0$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
