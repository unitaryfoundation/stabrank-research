---
id: S4281
aliases: [S4281]
kind: theorem
title: Master relative-phase degree bound, anchor difference formula with the relation, and active-cell Kraft sum, corrected
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S2620, S2621, S3760, S3761, S3762, S3765, S3768, S3770, S3772, S3861, S4090]
assumes: []
concludes: []
related: [S3460, S0622, S0023, S4030]
proofs: [attacks/round32-krypton/11-writeup-2adic-flat-web-and-single-flat-log-law.md, writeup/flat_web_slicing_and_log_law.tex, attacks/round36-referee/referee-N87.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [2-adic, flat-web, relative-phase, degree-bound, reed-muller, kraft-inequality, anchor-difference, writeup, successor]
lean:
statement_sha: 1424944c39bc3b22
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ ($c_l\in\mathbb Q(i)\setminus\{0\}$) be an exact stabilizer flat-phase decomposition on $\mathbb F_2^n$, and fix $T_*\ge0$ with $L$, $H$, $U_{\le T_*}$, $C_T^H$, $g_T^H$, $P_T^{\ne0}$ as in [[S2621]] and $D_k$ as in [[S4090]]. Let $T=\{l_1,\dots,l_m\}\subseteq H$ ($m\ge1$) with $A_T\ne\emptyset$, $d=\dim A_T$. In affine coordinates $u\in\mathbb F_2^d$ on $A_T$ write $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ on $A_T$ with $\kappa_l\in\mu_4$, $\lambda_l$ linear in $u$ and $\deg_{\mathbb F_2}q_l\le2$. Let $\rho_T(A_T):=\dim_{\mathbb C}\mathrm{span}\{\tau_l|_{A_T}:l\in T\}$ and $r_{\lambda,\mathrm{rel}}(T,A_T):=\dim_{\mathbb F_2}\mathrm{span}\{\lambda_l\oplus\lambda_{l_1}:l\in T\}$. Then $r_{\lambda,\mathrm{rel}}(T,A_T)\le\rho_T(A_T)-1\le m-1$.

1. **(Relative-phase degree bound.)** For any $\mu_4$-invariant $\mathcal S\subseteq\mathbb C$, the indicator $P_{T,\mathcal S}(x):=\mathbf 1_{\{g_T^H(x)\in\mathcal S\}}$ on $A_T$ has
   $$\deg_{\mathbb F_2}(P_{T,\mathcal S})\le D_T:=2(\rho_T(A_T)-1)+r_{\lambda,\mathrm{rel}}(T,A_T)\le3(\rho_T(A_T)-1)\le3(m-1).$$
   On each relative parity subflat $A_{T,a}=\{x\in A_T:\lambda_{l_j}(x)\oplus\lambda_{l_1}(x)=a_j\ (2\le j\le m)\}$, $\deg_{\mathbb F_2}(P_{T,\mathcal S}|_{A_{T,a}})\le2(\rho_T(A_T)-1)\le2(m-1)$.
2. **(Outside-layer zero-vanishing and active-cell Kraft sum.)** On $C_T^H\setminus U_{\le T_*}$, $P_T^{\ne0}=\mathbf 1_{\Lambda_k}$. Whenever $\Omega_T^\circ:=(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$, the incident punctures $\mathcal I_H(T)=\{l'\in H\setminus T:A_T\cap A_{l'}\ne\emptyset\}$, with $c_{l'}(T)=\mathrm{codim}_{A_T}(A_T\cap A_{l'})\ge1$, satisfy
   $$\sum_{l'\in\mathcal I_H(T)}2^{-c_{l'}(T)}\ge\frac{|U_T^H|}{2^d}\ge2^{-D_T}-\frac{D_k(d)+|A_T\cap U_{\le T_*}|}{2^d}\ge2^{-3(m-1)}-\frac{D_k(d)+|L|2^{T_*}}{2^d}.$$
3. **(In-layer anchor difference formula.)** For each $a\in\mathbb F_2^{m-1}$ with $\Omega_{T,a}^\circ=\Omega_T^\circ\cap A_{T,a}\ne\emptyset$, fix an anchor $x_0\in\Omega_{T,a}^\circ$, set $\eta_0=\overline{\tau_{l_1}(x_0)}$, $\zeta_{1j}^*=\overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0)$ and $F_*(T,a):=\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ)$. Then there are unique functions $\hat q_{1j}:F_*(T,a)\to\{0,1\}$ with
   $$\overline{\tau_{l_1}(x)}\tau_{l_j}(x)=(-1)^{\hat q_{1j}(x)}\zeta_{1j}^*\qquad\forall x\in F_*(T,a),$$
   they have degree $\le2$ and vanish at $x_0$, and for all $x\in F_*(T,a)$,
   $$\overline{\tau_{l_1}(x)}\,g_T^H(x)=\eta_0-2\sum_{j=2}^m\hat q_{1j}(x)\,c_{l_j}\zeta_{1j}^*.$$
   In particular, with $e_j=-v_\varpi(c_{l_j})$, $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ on all shallow cells ($e_j\le1$), all active deep 2-cells ($m=2$, $e_1=e_2\ge3$), and all active deep 3-cells ($m=3$, $e_1=e_2>e_3\ge1$) with $e_1,e_3\ne2$, while $|\mathrm{supp}(P_T^{\ne0}|_{F_*(T,a)})|\ge\frac14|F_*(T,a)|$ across all active deep 3-cells.

## Description

Successor of [[S3460]] (referee N87: Wrong, on one word). The sealed clause 3 asked for "unique boolean polynomials" satisfying the displayed formula alone. That display does not determine the tuple $\hat q_{1j}$. N87's example: $n=2$, $k=1$, $T_*=0$, $A_1=A_2=A_3=\Lambda_1$, $\tau_1=\tau_3=(-1)^{x_1}$, $\tau_2=1$, $c=(-1,1,1)$, $x_0=(0,1)$; both $(\hat q_{12},\hat q_{13})=(x_1,0)$ and $(0,x_1)$ satisfy it. Here uniqueness is for the relation $\overline{\tau_{l_1}}\tau_{l_j}=(-1)^{\hat q_{1j}}\zeta_{1j}^*$, as in [[S3761]] and in the tex theorem; the display then follows ([[S3762]]).

Other changes, none in the mathematics. The sealed text left $\lambda_l$ undefined; here it is linear in coordinates on $A_T$, the tex's form. This matters: with affine $\lambda_l$ and constants counted, $\tau_2=i\tau_1$ breaks $r_{\lambda,\mathrm{rel}}\le\rho_T-1$. Constants are a free choice by [[S3760]], so strata and hulls are unchanged as sets. Citations of refuted S2622, S2981 are gone, and `uses` drops S0047, S2240, which the section 2 proofs never invoke.

Proof of $r_{\lambda,\mathrm{rel}}\le\rho_T-1$, which the tex asserts without proof when the span runs over all of $T$ (N87): let $\ell_j=\lambda_{l_j}\oplus\lambda_{l_1}$, $j\in J$, be independent. Take a primitive $R$-relation among $\tau_{l_1}$, $\tau_{l_j}$ ($j\in J$), divide by $\tau_{l_1}$ and reduce modulo $\varpi^2$, where signs vanish. The vector $(\ell_j)_{j\in J}$ takes all values, so flipping one coordinate gives $\varpi\mid b_j$; then modulo $\varpi$, $\varpi\mid b_1$. This contradicts primitivity.

Clause 1 is [[S2620]], whose rank over a basis is at most the one here; clause 2 is [[S2621]] plus a union bound; clause 3 is [[S3761]], [[S3762]], with the "In particular" in [[S3765]], [[S3768]], [[S3770]], [[S3772]].

## Evidence

- `writeup/flat_web_slicing_and_log_law.tex`, Section 2; `attacks/round32-krypton/11-writeup-2adic-flat-web-and-single-flat-log-law.md`.
- `attacks/round36-referee/referee-N87.md`, notes on S3460 (the example, the rank repair).

## History

- 2026-10-31 created in round 36 by agent Y12 as successor of S3460 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: successor of S3460, uniqueness stated for the relation of S3761; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Correct. S2620 on $A_T$ and $A_{T,a}$, S2621(2) plus union bound, S3761-S3762. The new $r_{\lambda,\mathrm{rel}}\le\rho_T-1$ argument rechecked; all "In particular" cases recomputed from the anchor formula. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
