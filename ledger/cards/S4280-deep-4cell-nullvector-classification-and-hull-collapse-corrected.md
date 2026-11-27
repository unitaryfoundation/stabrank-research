---
id: S4280
aliases: [S4280]
kind: theorem
title: Deep 4-cell nullvector classification on parity sub-hulls and hull collapse under the Phi_T of S4020
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S2620, S2621, S3381, S3760, S3761, S3762, S3970, S3971, S3987, S4010, S4019, S4020]
assumes: []
concludes: []
related: [S3383, S3203, S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041, S4122]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md, attacks/round35-repair/W2-L-note.md, attacks/round36-referee/referee-N84.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [Dicke, deep-4-cell, nullvector-classification, unit-modulus-indicator, degree-collapse, round36, successor]
lean:
statement_sha: a717d8cb470717ff
---

## Statement

Work in the setting of [[S3760]] and [[S3970]] with all $c_l\in\mathbb Q(i)^\times$, and with $H_{\mathrm{deep}}$ and $\varpi^3$-normalization as in [[S4010]](5). Let $T=\{l_1,l_2,l_3,l_4\}\in\binom{H_{\mathrm{deep}}}4$ be a $\varpi^3$-normalized active deep 4-cell (or a 4-element phantom-reduced set $T_{\mathrm{red}}$ on $A_T$, [[S3970]], [[S3971]](3), with parities taken over it) with $\Omega_T^\circ\ne\emptyset$ and ordered valuations $e_1\ge e_2\ge e_3\ge e_4\ge1$. Let $F_*(T,a)=\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ)$ be any non-empty parity sub-hull anchored at $x_0\in\Omega_{T,a}^\circ$, of dimension $d_*(T,a)$. Let $\Sigma_T$ be the sum $\Sigma$ of [[S3987]] with $I=\{l_1,\dots,l_4\}$, $b_l=c_l$, and put $\Sigma_T(q):=\sum_{j=2}^4q_{1j}c_{l_j}\zeta_{1j}^*$ for $q\in\{0,1\}^3$. Across the three hierarchies of [[S4019]]:

1. **(Hierarchy I, $2+1+1$: $e_1=e_2>e_3>e_4\ge1$, so $e_1\ge3$ and $e_3\ge2$.)** The valuations $-e_1<-e_3<-e_4\le-1$ are strictly distinct, so for every $q\ne0$, $v_\varpi(\Sigma_T(q))=\min\{-e_j:q_{1j}=1\}$. Consequently:
   - **(a)** Whenever $e_3\ne2$ and $e_4\ne2$, $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ has degree $0$; and across all of Hierarchy I, $|\mathrm{supp}_{F_*(T,a)}(P_T^{\ne0})|\ge\frac14|F_*(T,a)|=2^{d_*(T,a)-2}$.
   - **(b)** Every $x\in\mathrm{supp}_{F_*(T,a)}(P_T^{\in R^\times})\supseteq\Omega_{T,a}^\circ$ satisfies $\hat q_{12}(x)=\hat q_{13}(x)=0$ (and $\hat q_{14}(x)=0$ when $e_4\ge2$). Thus on every affine subflat $F\subseteq F_*(T,a)$ containing $x_0$, either $\hat q_{12}|_F\not\equiv0$ or $\hat q_{13}|_F\not\equiv0$ (Branch A: that polynomial has degree $\le2$, and its support on $F$ has at least $2^{\dim F-2}$ points, disjoint from $\Omega_{T,a}^\circ$), or $\hat q_{12}|_F\equiv\hat q_{13}|_F\equiv0$ (Branch B: $\deg_{\mathbb F_2}(P_T^{\in\mu_4}|_F)\le2$ and $|\mathrm{supp}_F(P_T^{\in\mu_4})|\ge2^{\dim F-2}$).
2. **(Hierarchy II, $2+2$: $e_1=e_2>e_3=e_4\ge1$.)** By [[S3381]](1), $\hat q_{12}(x)=0$ on $\mathrm{supp}_{F_*(T,a)}(P_T^{\in R^\times})\supseteq\Omega_{T,a}^\circ$.
   - **(a)** If $e_3=e_4=1$ (so $e_1=e_2\ge2$): on all of $F_*(T,a)$, $P_T^{\in R^\times}=1\oplus\hat q_{12}$ has degree $\le2$; and on an affine subflat $F\subseteq F_*(T,a)$ containing $x_0$ with $\hat q_{12}|_F\equiv0$ (Branch B), $P_T^{\in R^\times}|_F\equiv1$ and $P_T^{\ne0}|_F\equiv1$ have degree $0$, while $\deg_{\mathbb F_2}(P_T^{\in\mu_4}|_F)\le4$.
   - **(b)** If $e_3=e_4\ge2$ (so $e_1=e_2\ge3$): both $\hat q_{12}(x)=0$ and $\hat q_{13}(x)\oplus\hat q_{14}(x)=0$ hold on $\mathrm{supp}_{F_*(T,a)}(P_T^{\in R^\times})\supseteq\Omega_{T,a}^\circ$ (and on $F_*(T,a)\cap(C_T^H\setminus U_{\le T_*})$ when $e_3\ge3$). Consequently, on every affine subflat $F\subseteq F_*(T,a)$ containing $x_0$, either $\hat q_{12}|_F\not\equiv0$ or $(\hat q_{13}\oplus\hat q_{14})|_F\not\equiv0$ (Branch A: that polynomial has degree $\le2$ and support on $F$ of at least $2^{\dim F-2}$ points), or $\hat q_{12}|_F\equiv0$ and $\hat q_{14}|_F\equiv\hat q_{13}|_F$ (Branch B: $\deg_{\mathbb F_2}(P_T^{\in\mu_4}|_F)\le2$ and $|\mathrm{supp}_F(P_T^{\in\mu_4})|\ge2^{\dim F-2}$).
3. **(Hierarchy III, $4+0$: $e_1=e_2=e_3=e_4=e\ge1$.)**
   - **(a)** If $e=1$: $P_T^{\in R^\times}|_{F_*(T,a)}\equiv1$ and $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ have degree $0$. For $|T|=4$ in the setting of [[S4010]], the same holds on $F_*(T)$.
   - **(b)** If $e\ge2$: $\varpi^e\Sigma_T(x)\equiv\hat q_{12}(x)\oplus\hat q_{13}(x)\oplus\hat q_{14}(x)\pmod{\varpi R}$, so $\hat q_{12}(x)\oplus\hat q_{13}(x)\oplus\hat q_{14}(x)=0$ at every $x\in\mathrm{supp}_{F_*(T,a)}(P_T^{\in R^\times})\supseteq\Omega_{T,a}^\circ$ (and on $F_*(T,a)\cap(C_T^H\setminus U_{\le T_*})$ when $e\ge3$). Thus on every affine subflat $F\subseteq F_*(T,a)$ containing $x_0$, either $(\hat q_{12}\oplus\hat q_{13}\oplus\hat q_{14})|_F\not\equiv0$ (Branch A: that polynomial has degree $\le2$ and support on $F$ of at least $2^{\dim F-2}$ points), or $\hat q_{14}|_F\equiv(\hat q_{12}\oplus\hat q_{13})|_F$ (Branch B: $\deg_{\mathbb F_2}(P_T^{\in\mu_4}|_F),\deg_{\mathbb F_2}(P_T^{\in R^\times}|_F),\deg_{\mathbb F_2}(P_T^{\ne0}|_F)\le4$ and $|\mathrm{supp}_F(P_T^{\in\mu_4})|\ge2^{\dim F-4}$).
4. **(Unsplit full hull.)** Let $|T|=4$ in the setting of [[S4020]] (so $T_*\ge k$, [[S4010]]), with $\Phi_T$ of [[S4020]]. On any affine subflat $F\subseteq F_*(T)$ containing $x_0\in\Omega_T^\circ$ with $\Phi_T|_F\equiv0$, $\deg_{\mathbb F_2}(P_T^{\in\mu_4}|_F)\le6$, and $\le5$ when $e_1=e_2\ge e_3+2$.

## Description

Successor of [[S3383]] (referee N84: Wrong). Clauses 1-3 are its sealed text. Only clause 4 failed, and only in type II: sealed S3203 has $\Phi_T=\tilde\lambda_{34}\oplus\mathbf 1_{\delta=1}$ there, which is linear, so its Branch B removes no quadratic bit. N84 gives two explicit decompositions, with $e=(4,4,2,2)$ of degree 6 and $e=(3,3,1,1)$ of degree 7, both with $\Phi_T\equiv0$.

What changed:

- Clause 4 uses the $\Phi_T$ of [[S4020]], for all three types. Branch (B) there makes $\overline{\tau_{l_1}}g_T^H|_F$ a function of at most four bits, and $P_T^{\in\mu_4}$ is a function of it. At $\delta\ge2$, which forces type I or II, one affine bit goes. N84's second decomposition under this $\Phi_T$ has degree 5, so the bound is sharp.
- Clause 4 needs $|T|=4$ and $T_*\ge k$, the setting of [[S4010]]. The proof of S4020 does not use $T_*\ge k$, and it would run for a core, but neither reading is sealed there, so neither is claimed here.
- The parenthesis of 3(a) rests on the proof of [[S4019]] in `attacks/round35-repair/W2-L-note.md`: on $F_*(T)$, $\varpi\overline{\tau_{l_1}}g_T^H\equiv\varpi\pmod{\varpi^2}$, so $g_T^H$ is a unit. S4019's sealed text says only $g_T^H\ne0$. The route cited S3203(1).
- Refuted citations are gone: S3160 is now [[S3970]], [[S3971]]; S2683 and S3203 are now [[S4019]]. The undefined label $D_{\mathrm{eff}}^*$ of 1(a) is dropped. $\Sigma_T$ is now defined, by [[S3987]].

Proof of clauses 1-3: route 07 Theorem 4.1, read through [[S3987]] with $I=\{l_1,\dots,l_4\}$, $b_l=c_l$; N84 rechecked the valuations case by case.

## Evidence

- `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md`, Theorem 4.1 (clauses 1-3).
- `attacks/round36-referee/referee-N84.md`, notes on S3383 (the two decompositions, the repair).
- `attacks/round35-repair/W2-L-note.md`, sections S4019 and S4020.
- `scripts/r32_07_unit_modulus_cascade_verify.py`, Suite 4, tests clauses 1-3 only (no check of clause 4).

## History

- 2026-10-31 created in round 36 by agent Y12 as successor of S3383 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: successor of S3383, clause 4 under the $\Phi_T$ of S4020; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Minor. Clauses 1-3 rechecked by valuations; clause 4 is S4020(B). Only slip: for $T_{\mathrm{red}}$, S3987 is sealed for strata over all of $T$, so it is rerun on coarser strata. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
