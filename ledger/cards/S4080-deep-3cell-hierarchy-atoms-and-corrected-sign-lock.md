---
id: S4080
aliases: [S4080]
kind: theorem
title: Deep 3-cells off U_<=T* - 2+1 hierarchy, gap-delta phase atoms at every e_3, and the gap-1 sign lock without a density claim
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2400]
assumes: []
concludes: []
related: [S2401, S2122, S2241, S2242, S2243, S2402, S2403, S2404, S2405, S3820, S4081]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round36-referee/referee-N01.md]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [deep-3-cell, valuation-hierarchy, phase-atom-confinement, successor]
lean:
statement_sha: 28285b63d7bea629
---

## Statement

In the setting of [[S2400]], let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ be ordered so that $e_1\ge e_2\ge e_3\ge e_{\mathrm{sh}}+1$ ($e_j=-v_\varpi(c_{l_j})$), put $A_{123}=A_{l_1}\cap A_{l_2}\cap A_{l_3}$, $C_T^{\mathrm{deep}}=\{x:\{l\in H_{\mathrm{deep}}:x\in A_l\}=T\}$ and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\{x:|\{l\in H_{\mathrm{deep}}:x\in A_l\}|\ge4\}$, and suppose $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$. Write $c_{l_j}=\varpi^{-e_j}u_j$ with $u_j\in R^\times$. For $x\in A_{123}$ put $\omega_{12}(x)=\bar\tau_{l_1}(x)\tau_{l_2}(x)$ and $\omega_{13}(x)=\bar\tau_{l_1}(x)\tau_{l_3}(x)$, and for $\zeta\in\mu_4$ put $Q_{12}(\zeta)=\{x\in A_{123}:\omega_{12}(x)=\zeta\}$. Let $\zeta_{12}\in\mu_4$ be the unique element with $u_2\equiv-u_1\bar\zeta_{12}\pmod{\varpi^3}$, and put $H_{12}^{\mathrm{even}}=Q_{12}(\zeta_{12})\sqcup Q_{12}(-\zeta_{12})$, $H_{12}^{\mathrm{odd}}=Q_{12}(i\zeta_{12})\sqcup Q_{12}(-i\zeta_{12})$, $\mathcal X=U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}})$. Then:

0. **(Unit pair profile.)** $v_\varpi(u_1+u_2\zeta_{12})\ge3$, $v_\varpi(u_1-u_2\zeta_{12})=2$, and $v_\varpi(u_1\pm iu_2\zeta_{12})=1$.
1. **(Hierarchy.)** By [[S2400]](1), $|T_{\max}(T)|=2$, so $e_1=e_2>e_3\ge e_{\mathrm{sh}}+1$ and $\delta:=e_1-e_3\ge1$. At every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$,
   $$u_1+u_2\omega_{12}(x)+\varpi^\delta u_3\omega_{13}(x)\in\varpi^{e_1-e_{\mathrm{sh}}}R.$$
2. **(Gap $\delta\ge3$.)** Every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ has $v_\varpi(u_1+u_2\omega_{12}(x))\ge3$ and $\omega_{12}(x)=\zeta_{12}$. So $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\subseteq Q_{12}(\zeta_{12})$ and $A_{123}\setminus Q_{12}(\zeta_{12})\subseteq\mathcal X$.
3. **(Gap $\delta=2$, every $e_3\ge e_{\mathrm{sh}}+1$.)** Every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ has $v_\varpi(u_1+u_2\omega_{12}(x))=2$ and $\omega_{12}(x)=-\zeta_{12}$. So $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\subseteq Q_{12}(-\zeta_{12})\subseteq H_{12}^{\mathrm{even}}$ and $A_{123}\setminus Q_{12}(-\zeta_{12})\subseteq\mathcal X$; in particular $H_{12}^{\mathrm{odd}}\subseteq\mathcal X$.
4. **(Gap $\delta=1$.)**
   - (a) Every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ has $v_\varpi(u_1+u_2\omega_{12}(x))=1$, which for $\omega_{12}(x)\in\mu_4$ holds if and only if $\omega_{12}(x)\in\{i\zeta_{12},-i\zeta_{12}\}$. So $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\subseteq H_{12}^{\mathrm{odd}}$ and $H_{12}^{\mathrm{even}}\subseteq\mathcal X$.
   - (b) If $e_3\ge e_{\mathrm{sh}}+2$, let $\kappa_1,\kappa_3\in\mu_4$ satisfy $u_1\equiv\kappa_1$ and $u_3\equiv\kappa_3\pmod{\varpi^2}$, and write $\omega_{12}(x)=s(x)i\zeta_{12}$ with $s(x)\in\{\pm1\}$. Then at every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$,
     $$\kappa_1i^{(1+s(x))/2}+\kappa_3\omega_{13}(x)\equiv0\pmod{\varpi^2}.$$
5. **(Leader parity.)** $\omega_{12}(x)^2$ is constant on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$: it equals $\zeta_{12}^2$ if $\delta\ge2$ and $-\zeta_{12}^2$ if $\delta=1$.

## Description

Successor of S2401. Clauses 1 to 3 and the first bullet of clause 4 of the root stand (`attacks/round36-referee/referee-N01.md`); users cite those.

What was wrong. The second bullet of S2401(4). Its density $\le1/4$ fails: N01 gives a deep 3-cell at $n=3$, $k=1$, $T_*=1$, $e_{\mathrm{sh}}=0$ whose cell is all of $A_{123}$. The route says density $1/4$ only "whenever the two forms are independent"; the card dropped that. Its sign lock had exponent $(1-s)/2$; the slip is at route 06 line 159, and $\kappa_1,\kappa_3$ were undefined.

What changed. The density claim is gone: no density bound survives. Clause 4(b) has exponent $(1+s)/2$ and $\kappa_j$ defined modulo $\varpi^2$. The hypothesis $e_1\ge e_{\mathrm{sh}}+3$ of the root's Regime A is automatic and removed. Clause 3 gives the single atom at every $e_3\ge e_{\mathrm{sh}}+1$, not only $e_3\ge e_{\mathrm{sh}}+2$ (N01, Clauses that stand, and its S2403 note 1); S2642 at $\delta=2$, $e_3=e_{\mathrm{sh}}+1$ needs this. Clause 0 is route Lemma 2.1(2), and S2403, S2404 use it. Clause 5 is the form the users of "leader parity is constant" cite.

Proof. Clause 0: by definition of $\zeta_{12}$, the identity $u_1-u_2\zeta_{12}=2u_1-(u_1+u_2\zeta_{12})$, and $u_2\zeta_{12}\equiv-u_1\pmod{\varpi^3}$ with $v_\varpi(1\mp i)=1$. Clause 1: [[S2400]](1) and [[S2240]](1) multiplied by $\varpi^{e_1}\bar\tau_{l_1}(x)$. Clause 2: $\min(\delta,e_1-e_{\mathrm{sh}})\ge3$. Clause 3: $e_1-e_{\mathrm{sh}}\ge3$, and $\varpi^2u_3\omega_{13}(x)$ has exact valuation $2$. Clause 4(a): $e_1-e_{\mathrm{sh}}\ge2$, and $\varpi u_3\omega_{13}(x)$ has exact valuation $1$. Clause 4(b): $e_1-e_{\mathrm{sh}}\ge3$, so $u_1(1-s(x)i)+\varpi u_3\omega_{13}(x)\equiv0\pmod{\varpi^3}$; divide by $\varpi$, with $(1-si)/(1+i)=-i,1$ at $s=1,-1$, and $-i\equiv i\pmod{\varpi^2}$. The containments in $\mathcal X$: a point of $A_{123}\setminus\mathcal X$ has active deep set exactly $T$. Clause 5 is immediate from clauses 2 to 4(a).

At the normalized units of S2342, $\zeta_{12}=-1$, $\kappa_j=1$, and clause 4(b) is the sign lock of S2681(4c) and of S4028.

## Evidence

- `attacks/round31-argon/06-outside-layer-3cell-protrusion.md`, Lemma 2.1, Theorem 2.2.
- `attacks/round36-referee/referee-N01.md`, S2401 notes 1 to 7.

## History

- 2026-10-30 created in round 36 by agent Z1 as successor of S2401.
- 2026-10-30 attacks/round36-referee/Z1-report.md: successor of S2401.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. Clauses 0-5 recomputed from S2240(1), S2400(1); exponent $(1+s)/2$ in 4(b) confirmed by $(1-si)/(1+i)$; $e_3=e_{\mathrm{sh}}+1$ case of clause 3 holds since $e_1-e_{\mathrm{sh}}=3$. |
