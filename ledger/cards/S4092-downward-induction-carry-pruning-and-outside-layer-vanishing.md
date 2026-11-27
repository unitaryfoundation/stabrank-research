---
id: S4092
aliases: [S4092]
kind: theorem
title: Downward-induction carry pruning with the Smith ceiling and full-web outside-layer cell vanishing
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2100, S2620, S4090, S4091]
assumes: []
concludes: []
related: [S2422, S2142, S2143, S2144, S2145, S2241, S2242]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-31, attacks/round36-referee/referee-N02.md, attacks/round36-referee/Z2-note.md#sec-2]
referees: [attacks/round36-referee/referee-N25.md]
superseded_by:
tags: [Dicke, downward-induction, carry-pruning, outside-layer-vanishing, reed-muller, venn-cell, successor]
lean:
statement_sha: 1faa0c6c20928632
---

## Statement

In the setting of [[S4091]], let $\mu_0\ge1$, and for $1\le m\le\mu_0+1$ put
$$d_{\mathrm{cut}}(m):=T_*+\frac32(\mu_0-m+1)(\mu_0+m)+(\mu_0-m+1)\big(\lceil\log_2M\rceil+1\big).$$
Let $\bar s(\mu_0):=\max_{1\le m\le\mu_0}s(m)$, with $s$ the Smith ceiling of [[S2100]](ii). A subset $T$ of $W$ ($W=H_{\mathrm{deep}}$ or $W=H$) is flat-closed if $T=\{l\in W:A_l\supseteq A_T\}$. Let $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}):=\{x:|\{l\in H_{\mathrm{deep}}:x\in A_l\}|\ge\mu_0+1\}$.

1. **(Carry pruning on $H_{\mathrm{deep}}$.)** For any flat-closed $T\subseteq H_{\mathrm{deep}}$ ($1\le|T|\le\mu_0$) whose proper flat-closed supersets $T'\supsetneq T$ satisfy $\dim A_{T'}\le d_{\mathrm{cut}}(|T|+1)$, if $\dim A_T>d_{\mathrm{cut}}(|T|)$, then $g_T^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in A_T$. In particular, suppose $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}=\emptyset$, no $l\in H$ has $-(e_{\mathrm{sh}}+\bar s(\mu_0))\le v_\varpi(c_l)\le-e_{\mathrm{sh}}-1$, and every nonempty $A_T$ ($T\subseteq H_{\mathrm{deep}}$, $|T|\le\mu_0$) has $K$-linearly independent restricted phases $\{\tau_l|_{A_T}\}_{l\in T}$. Then every nonempty $A_T$ ($T\subseteq H_{\mathrm{deep}}$, $1\le|T|\le\mu_0$) satisfies $\dim A_T\le d_{\mathrm{cut}}(|T|)$. The overlap hypothesis may be met after adding flats of dimension $\le T_*$ as pieces with coefficient $0$; $M$, $L$ and $U_{\le T_*}$ then count them.
2. **(Full-web outside-layer vanishing on $H$.)** Let $T\subseteq H$ ($1\le|T|\le\mu_0$) be flat-closed in $H$ such that every proper flat-closed superset $T'\supsetneq T$ in $H$ meeting $A_T\setminus U_{\le T_*}$ has $\dim A_{T'}\le d_{\mathrm{cut}}(|T|+1)$. Put $g_T^H:=\sum_{l\in T}c_l\tau_l$ on $A_T$. If $d=\dim A_T\ge d_{\mathrm{cut}}(|T|+1)+3|T|+\lceil\log_2M\rceil+2$ and $2^{d-3|T|-1}>D_k(d)$, then the indicators $B_T$ of $\{g_T^H=1\}$ and $P_T^{\ne0}$ of $\{g_T^H\ne0\}$ on $A_T$ vanish identically, so
   $$g_T^H(x)=0\quad\forall x\in A_T\qquad\text{and}\qquad\Big(A_T\setminus\big(U_{\le T_*}\cup\bigcup_{l\in H\setminus T}A_l\big)\Big)\cap\Lambda_k=\emptyset.$$

## Description

Corrected form of S2422, Gap in `attacks/round36-referee/referee-N02.md`. The first sentence of clause 1, clause 2 and the closed form of $d_{\mathrm{cut}}$ (it equals the route's recursion $d_{\mathrm{cut}}(m)=d_{\mathrm{cut}}(m+1)+3m+\lceil\log_2M\rceil+1$, $d_{\mathrm{cut}}(\mu_0+1)=T_*$) are the root's. Clause numbers are kept, since users cite S2422(2).

What was wrong. The "in particular" rested on S2421(3), which is false, and on $\bar s$, which was undefined. The only definition found is deprecated S2148, $\bar s(2)=0$, and under it the clause is false (N02: $n=13$, $\mu_0=2$). The $a_{\max}$ ceiling $\bar s(4)=4$ fails at $\mu_0\ge4$ too, since the $L_B$ exponent on the 48 patterns of S0425 is $5$.

What changed. $\bar s$ is the Smith ceiling, by [[S4091]](3b). The band hypothesis is explicit; it is the literal reading of the root's "if $H_{\mathrm{deep}}=\dots$" in the setting of S2421, and N02 shows that band pieces cannot be treated as shallow. The overlap hypothesis now sits on the "in particular" only: neither sentence 1 nor clause 2 uses it, and S2687 applies clause 2 without it. The absorbing remark says that $M$ counts the absorbed flats. $B_T$, $P_T^{\ne0}$ are defined here; S2142 does not state them, and their degree $\le2\rho_T+r_\lambda(T)$ is [[S2620]](2).

Proof. Sentence 1: route Theorem 3.1(1); the count gives $|(A_T\cap U_{\le T_*})\cup U_T^{H_{\mathrm{deep}}}|<M2^{d_{\mathrm{cut}}(|T|+1)}\le2^{\dim A_T-3|T|-2}$, then [[S4091]](2). The "in particular": `attacks/round36-referee/Z2-note.md` section 2. Clause 2: route Theorem 3.1(2), using [[S4090]](1) for $|A_T\cap\Lambda_k|$ and Reed-Muller distance.

## Evidence

- `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`, Theorem 3.1.
- `attacks/round36-referee/referee-N02.md`, sections 2, 3 and the note on S2422.
- `attacks/round36-referee/Z2-note.md`, section 2.

## History

- 2026-10-30 created in round 36 by agent Z2 as corrected form of S2422.
- 2026-10-30 attacks/round36-referee/Z2-report.md: corrected form of S2422.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N25.md`): Correct. Sentence 1 and clause 2 hold by a full count, with no overlap hypothesis. Z2-note section 2 proves the second sentence by strong downward induction; all three cases checked. Closed form equals the recursion. |
