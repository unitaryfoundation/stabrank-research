---
id: S3854
aliases: [S3854]
kind: theorem
title: Base-level forced non-vanishing and singleton-overhead Kraft law on the zero-support kernel subflat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2303, S2620, S2621, S2761, S2781, S2782, S2960]
assumes: []
concludes: []
related: [S2961, S2962, S2963, S2964]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md#thm-21, attacks/round35-repair/W2-D-note.md#sec-6]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [singleton-pinning, reed-muller, kraft-inequality, successor]
lean:
statement_sha: 1db3f45c6a6da9f2
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb C\setminus\{0\}$, $T_*\ge0$, and $L,H,U_{\le T_*},C_T^H,g_T^H$ as in `S2621`. For non-empty $S\subseteq H$ and a non-empty flat $F\subseteq A_S$ let $\rho_S(F):=\dim_{\mathbb C}\mathrm{span}\{\tau_l|_F:l\in S\}$ and
$$b^*(S,F):=\begin{cases}0&|S|=1,\\2&|S|=2,\\\min\big(2(\rho_S(F)-1)+r_{\lambda,\mathrm{rel}}(S,F),\ 12\sqrt{\rho_S(F)\log_2(2\rho_S(F))}\big)&|S|\ge3,\end{cases}$$
and $b^*(m):=\min\big(3(m-1),12\sqrt{m\log_2(2m)}\big)$ for $m\ge3$, $b^*(1)=0$, $b^*(2)=2$, so that $b^*(S,F)\le b^*(|S|)$. Let $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$, let $E_0:=E_{\ker}^{(0)}(x_0)\subseteq A_T$ (`S2761`), $d_0:=\dim E_0$, and let $c_{E_0}$, $\mathrm{Ref}_H(A_T,x_0)$ be as in `S2960`. Then $P(y):=\mathbf 1_{g_T^H(y)\ne0}$ on $E_0$ has $P(x_0)=1$ and support inside $\{x_0\}\cup(E_0\cap U_{\le T_*})\cup\bigcup_{l'\in\mathrm{Ref}_H(A_T,x_0)}(E_0\cap A_{l'})$, and
$$\sum_{\substack{l'\in\mathrm{Ref}_H(A_T,x_0)\\E_0\cap A_{l'}\ne\emptyset}}2^{-c_{E_0}(A_{l'})}\ge2^{-b^*(T,E_0)}-\frac{1+|L|\,2^{\min(d_0,T_*)}}{2^{d_0}}.$$

## Description

Clause 1 of S2961, confirmed by R10, and all that S2962 and S2963 need from the root. At $x_0$, $g_T^H=1$ by `S2621`(1). Off $x_0$, $E_0$ misses $\Lambda_k$ by `S2761`(2), so $g_T^H=0$ on the cell part; `S2960`(3) kills the non-refining flats. The support lower bound $2^{d_0-b^*(T,E_0)}$ is `S2620`(3) and `S2303`(2) for $|T|\ge3$. For $|T|=2$ with complex coefficients, `S2781` as sealed is for $\mathbb Q(i)$; the note gives R10's two-line repair. The parenthetical of the root on $E_{\mathrm{pair}}^{(0)}$ is dropped; the two uses go through the inclusion $E_{\mathrm{pair}}^{(0)}\subseteq E_{\ker}^{(0)}$.

## Evidence

Route 34 Theorem 2.1(1); `attacks/round35-repair/referee-R10.md`, section S2961.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2961.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Minor. Every step checks, including the $\lvert T\rvert=2$ repair for complex $c_l$. Sealed text does not define $r_{\lambda,\mathrm{rel}}(S,F)$; read it as S2620's quantity on $A=F$, any basis choice. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
