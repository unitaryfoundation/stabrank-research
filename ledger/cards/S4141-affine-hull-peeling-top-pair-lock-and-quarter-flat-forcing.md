---
id: S4141
aliases: [S4141]
kind: theorem
title: Affine-hull codimension-1 peeling, deep 3-cell top-pair phase lock, and quarter-flat forcing with the shallow-piece branch corrected
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0047, S2240, S2342, S2781, S3800, S4080, S4090]
assumes: []
concludes: []
related: [S2784, S2344, S2484, S3820, S4017, S2149, S4262]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round36-referee/referee-N10.md, attacks/round36-referee/Z7-note.md#s4141]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round36, 3-cells, affine-hull, codimension-1, phase-locking, successor]
lean:
statement_sha: 68e00f215f2417a9
---

## Statement

In the setting of [[S2240]], let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ ($n\ge k\ge2$) with $c_l\in\mathbb Q(i)$, and write $B_l:=A_T\cap A_l$.

1. **(Cell hull and codimension-1 forcing)** Let $T\subseteq H$ with $C_T^H\setminus U_{\le T_*}\ne\emptyset$, pick $x_0\in C_T^H\setminus U_{\le T_*}$, and let $F_*(T):=\mathrm{aff}_{\mathbb F_2}(C_T^H\setminus U_{\le T_*})\subseteq A_T$ have dimension $d_*(T)$. Then $|(C_T^H\setminus U_{\le T_*})\cap\Lambda_k|\le h_{(C_T^H\setminus U_{\le T_*})\cap\Lambda_k}(k)\le D_k(d_*(T))$, and every $l\in[M]\setminus T$ with $B_l\cap F_*(T)\ne\emptyset$ has $\mathrm{codim}_{F_*(T)}(B_l\cap F_*(T))\ge2$. Moreover, let $S_1(T):=\{l\in H\setminus T:\mathrm{codim}_{A_T}(B_l)=1\}$, with $B_l=\{x\in A_T:\alpha_l(x)=1\}$ and $\alpha_l(x_0)=0$. For any $l_1,\dots,l_s\in S_1(T)$ with $d\alpha_{l_1},\dots,d\alpha_{l_s}$ linearly independent on $A_T$,
$$A_{T\cup\{l_1,\dots,l_s\}}=B_{l_1}\cap\dots\cap B_{l_s}=\{x\in A_T:\alpha_{l_1}(x)=\dots=\alpha_{l_s}(x)=1\}\subseteq A_T\cap\mathrm{Ov}_{|T|+s}(H)$$
is a non-empty affine subflat of $A_T$ of exact dimension $\dim A_T-s$.

2. **(Top-pair lock at all gaps)** Let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ be $\varpi^3$-normalized ($c_{l_i}=\varpi^{-e_i}(1+\varpi^3r_i)$, [[S2342]](1)) with $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, so $e_1=e_2>e_3\ge e_{\mathrm{sh}}+1$ ([[S4080]](1)). On $A_{123}$ write $\overline{\tau_{l_1}}\tau_{l_2}=i^{\tilde\lambda_{12}}(-1)^{\tilde q_{12}}$ and $\overline{\tau_{l_1}}\tau_{l_3}=i^{\tilde\lambda_{13}}(-1)^{\tilde q_{13}}$, with bits $\tilde\lambda_{1j}$ affine and $\deg_{\mathbb F_2}\tilde q_{1j}\le2$. Then at every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$:
   - **(a) Gap $e_1-e_3=1$:** $\overline{\tau_{l_1}(x)}\tau_{l_2}(x)\in\{i,-i\}$, so $\tilde\lambda_{12}(x)=1$; and whenever $\varpi^{e_1}t_{\mathrm{deep}}(x)\equiv0\pmod{\varpi^3}$ (which holds on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ when $e_3\ge e_{\mathrm{sh}}+2$, and on $(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k$ when $e_{\mathrm{sh}}=0$, $e_3=1$), $\tilde q_{12}(x)\oplus\tilde\lambda_{13}(x)=0$.
   - **(b) Gap $e_1-e_3\ge2$:** $\overline{\tau_{l_1}(x)}\tau_{l_2}(x)\in\{1,-1\}$, so $\tilde\lambda_{12}(x)=0$; and whenever $\varpi^{e_1}t_{\mathrm{deep}}(x)\equiv0\pmod{\varpi^3}$, $\tilde q_{12}(x)=0$ if $e_1-e_3=2$ and $\tilde q_{12}(x)=1$ if $e_1-e_3\ge3$.

3. **(Quarter-flat forcing)** Let $T$ be as in clause 2 and let $F\subseteq A_{123}$ be an affine flat on which $(\tilde\lambda_{12},\ \tilde q_{12}\oplus\mathbf 1_{e_1-e_3=1}\tilde\lambda_{13})$ is non-constant.
   - **(a)** If $e_1\ge e_{\mathrm{sh}}+3$ (in particular if $e_3\ge e_{\mathrm{sh}}+2$, or if $e_1-e_3\ge2$), then $\big|F\cap\big(U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}})\big)\big|\ge2^{\dim F-2}$.
   - **(b)** If $e_{\mathrm{sh}}=0$, then $\big|F\cap\big(U_{\le T_*}\cup\mathrm{Ov}_4(H)\big)\big|\ge2^{\dim F-2}-D_k(\dim F)$.

## Description

Successor of S2784, which is Wrong in one branch of clause 3 only. Clauses 1 and 2 stand. On $H$ at $e_{\mathrm{sh}}=0$ with $e=(2,2,1)$, the root claimed the bound with $\mathrm{Ov}_4(H_{\mathrm{deep}})$. Referee N10 gives $n=10$, $k=2$: a shallow piece absorbs the lock-violating points, $\mathrm{Ov}_4(H_{\mathrm{deep}})$ is empty, and the sealed text reads $0\ge3$. The lock holds only off $\Lambda_k$ on $C_T^H$, and a point in a shallow piece lies in $C_T^{\mathrm{deep}}$ with $t_{\mathrm{deep}}$ a unit.

What changed. Clause 3(a) covers every case with $e_1\ge e_{\mathrm{sh}}+3$, where the congruence holds at every point of $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, so the $-D_k$ term goes. Clause 3(b) takes $\mathrm{Ov}_4(H)$ in place of $\mathrm{Ov}_4(H_{\mathrm{deep}})$. The only case 3(a) misses at $e_{\mathrm{sh}}=0$ is $e=(2,2,1)$, the case of the counterexample.

In clause 2 the middle term $\lambda_{l_1}\oplus\lambda_{l_2}$ of the root is dropped: it equals $\tilde\lambda_{12}$ only up to a constant fixed by the $\mu_4$ factors, and $\lambda_l$ is not in the setting of S2240. The refuted S2344 is replaced by S4080(1), the standing part of S2401; S2484 by S3800; S2420(1) by S4090(1). S0047 is added for $h$. S2781(1) stays for the degrees of $\tilde q_{1j}$; S2242 and S2780 were never invoked.

## Evidence

- `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md`, Section 5, Theorem 5.1.
- `attacks/round36-referee/referee-N10.md`, sections 2 and 4, S2784.
- `attacks/round36-referee/Z7-note.md`, section S4141: the proof of clause 3.

## History

- 2026-10-30 created in round 36 by agent Z7, successor of S2784.
- 2026-10-30 attacks/round36-referee/Z7-report.md: successor of S2784.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. Clauses 1, 2 recomputed mod $\varpi^3$. Clause 3: $\lvert S\rvert\le\frac34\lvert F\rvert$ directly; (a) lock at every cell point when $e_1\ge e_{\mathrm{sh}}+3$; (b) lock off $\Lambda_k$ on the high cell. |
- 2026-10-31 Not needed: Z7's degree-2 argument replaces it (referee N89); moved to related; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
