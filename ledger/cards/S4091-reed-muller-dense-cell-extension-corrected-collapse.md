---
id: S4091
aliases: [S4091]
kind: theorem
title: Reed-Muller dense-cell extension to the full flat, with the collapse stated in L_S(V_T) and by the Smith ceiling
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0100, S2100, S2142, S2240]
assumes: []
concludes: []
related: [S2421, S0420, S0425, S2107, S2108, S2143, S2144, S2161, S2162, S2220, S2221]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-21, attacks/round36-referee/referee-N02.md]
referees: [attacks/round36-referee/referee-N25.md]
superseded_by:
tags: [Dicke, reed-muller, venn-cell, punctured-cell, single-flat, smith-exponent, successor]
lean:
statement_sha: 931cb9778c0d4adc
---

## Statement

Let $t=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$ with $c_l\in K=\mathbb Q(i)$ and $\tau_l$ $\mu_4$-valued Clifford phases, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$. For any threshold $T_*\ge0$ and integer cutoff $e_{\mathrm{sh}}\ge0$, let $L=\{l\in[M]:\dim A_l\le T_*\}$, $H=[M]\setminus L$, $U_{\le T_*}=\bigcup_{l\in L}A_l$, $H_{\mathrm{sh}}=\{l\in H:v_\varpi(c_l)\ge-e_{\mathrm{sh}}\}$, $H_{\mathrm{deep}}=\{l\in H:v_\varpi(c_l)\le-e_{\mathrm{sh}}-1\}$. For any non-empty $T\subseteq H_{\mathrm{deep}}$ with $A_T=\bigcap_{l\in T}A_l\ne\emptyset$ of dimension $d=\dim A_T$, let $U_T^{H_{\mathrm{deep}}}=\bigcup_{l\in H_{\mathrm{deep}}\setminus T}(A_T\cap A_l)$, $V_T=\mathrm{span}_K\{\tau_l\mathbf 1_{A_T}:l\in T\}$, $\rho_T=\dim_KV_T\le|T|$, let $I(T)\subseteq T$ be a spanning subset of size $\rho_T$, $r_\lambda(T)\le\rho_T$ the linear parity rank of [[S2142]], and $g_T^{\mathrm{deep}}(x):=\sum_{l\in T}c_l\tau_l(x)$ on $A_T$. Then:

1. **(Polynomial indicator of non-integrality.)** The indicator $P_T^{\mathrm{bad}}:A_T\to\mathbb F_2$ with $P_T^{\mathrm{bad}}(x)=1\iff g_T^{\mathrm{deep}}(x)\notin\varpi^{-e_{\mathrm{sh}}}R$ is an $\mathbb F_2$-polynomial on $A_T$ of degree $\le2\rho_T+r_\lambda(T)\le3\rho_T\le3|T|$ (and $\le2\rho_T$ if the phases are real up to a common unit), with $\mathrm{supp}(P_T^{\mathrm{bad}})\subseteq(A_T\cap U_{\le T_*})\cup U_T^{H_{\mathrm{deep}}}$.
2. **(Full-flat integrality extension.)** If $\big|(A_T\cap U_{\le T_*})\cup U_T^{H_{\mathrm{deep}}}\big|<2^{d-(2\rho_T+r_\lambda(T))}$, then $P_T^{\mathrm{bad}}\equiv0$, so $g_T^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in A_T$.
3. **(Replacement on the flat.)** Under (2), with $a_{\max}$, $L_S$ as in [[S0100]] and $s$ the Smith ceiling of [[S2100]](ii):
   - (a) $\varpi^{e_{\mathrm{sh}}+a_{\max}(V_T)}g_T^{\mathrm{deep}}\mathbf 1_{A_T}\in L_S(V_T)$. The stabilizer states of $V_T$ used may live on proper subflats of $A_T$.
   - (b) There are $(\tilde c_{T,l})_{l\in I(T)}$ with $v_\varpi(\tilde c_{T,l})\ge-(e_{\mathrm{sh}}+s(\rho_T))$ and $\sum_{l\in I(T)}\tilde c_{T,l}\tau_l=g_T^{\mathrm{deep}}$ on $A_T$. In particular, if $\{\tau_l|_{A_T}\}_{l\in T}$ are $K$-linearly independent, then $\max_{l\in T}(-v_\varpi(c_l))\le e_{\mathrm{sh}}+s(|T|)$.

## Description

Successor of S2421. Clauses 1 and 2 are the root's text; almost every user needs only those, or nothing. Clause 3 of the root read $a_{\max}(V_T)$ as an exponent over the basis $\{\tau_l\}_{l\in I(T)}$, but [[S0100]] defines it over $L_S(V_T)$. The two differ: $c_1=c_2=\frac12$ on $1,(-1)^{x_1}$ has $a_{\max}=0$ and depth $2$. `attacks/round36-referee/referee-N02.md` gives the legal decomposition with $n=8$, $k=1$, $T_*=1$, $e_{\mathrm{sh}}=0$. The slip is at route line 103. [[S2100]]'s Description records the same distinction ($a_{\max}=0$, $e(B^{\mathrm{cell}})=5$). The root's $\bar s$ was undefined; here it is $s$.

Proof. (1) The atoms of the phases in $I(T)$ partition $A_T$, $g_T^{\mathrm{deep}}$ is constant on each, and each atom indicator has degree $\le2\rho_T+r_\lambda(T)$: a product of $\rho_T$ quadratic factors and $r_\lambda(T)$ independent affine factors (Description of [[S2142]], route Theorem 2.1). Off $(A_T\cap U_{\le T_*})\cup U_T^{H_{\mathrm{deep}}}$ the low pieces and the other deep pieces vanish, so $g_T^{\mathrm{deep}}=\mathbf 1_{\Lambda_k}-t_{\mathrm{sh}}^H\in\varpi^{-e_{\mathrm{sh}}}R$. This is [[S2240]](1), whose proof needs no $T_*\ge k$. (2) Reed-Muller distance on $A_T\cong\mathbb F_2^d$.

(3a) $\varpi^{e_{\mathrm{sh}}}g_T^{\mathrm{deep}}\mathbf 1_{A_T}\in V_T\cap R^{2^n}=L_{V_T}$, and $\varpi^{a_{\max}(V_T)}L_{V_T}\subseteq L_S(V_T)$ by definition. (3b) Apply [[S2100]](ii) to the family $\{\tau_l\mathbf 1_{A_T}\}_{l\in I(T)}$: its one realised set is $I(T)$ with region $A_T$, and $\epsilon\le s(\rho_T)$. As $\varpi^{e_{\mathrm{sh}}}g_T^{\mathrm{deep}}$ is integral and lies in the $K$-column space, it is torsion modulo the column lattice, so $\varpi^{e_{\mathrm{sh}}+s(\rho_T)}g_T^{\mathrm{deep}}$ lies in that lattice. With independent phases $I(T)=T$ and the expansion is unique.

The root's S2420 was only a route parenthesis. S0420, S0425 bounded the false reading and move to `related`.

## Evidence

- `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`, Theorem 2.1.
- `attacks/round36-referee/referee-N02.md`, section 2 and the note on S2421.

## History

- 2026-10-30 created in round 36 by agent Z2 as successor of S2421.
- 2026-10-30 attacks/round36-referee/Z2-report.md: successor of S2421.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N25.md`): Correct. Clauses 1-2 re-derived from atoms and Reed-Muller distance. (3a) is the definition of $a_{\max}$. (3b) follows from $\mu_4$ nonsingular submatrices. The $T_*\ge k$ range gap in S2240 closes in one line. |
