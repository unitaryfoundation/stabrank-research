---
id: S4116
aliases: [S4116]
kind: theorem
title: Necessary conditions on 3-cells of H_>=3, codimension drop for low intersection flats, and fixed-k bounds at mu0 = 2, 3 with the family on H_deep
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0041, S2240, S2342, S2400, S2620, S3906, S4026, S4061, S4062, S4080, S4115, S4220]
assumes: []
concludes: []
related: [S2625, S2403, S2405, S2421, S0023, S0622]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md#sec-5, attacks/round36-referee/referee-N05.md, attacks/round36-referee/Z4-note.md#sec-2]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [Dicke, low-dimension-cells, component-disjointness, codimension-drop, fixed-k, successor]
lean:
statement_sha: 0666afc1b2ef3c65
---

## Statement

In the setting of [[S4115]] at $e_{\mathrm{sh}}=0$ (so $H_{\mathrm{deep}}=H_{\ge1}$), with $\varpi^3$-normalized pieces ([[S2342]]), write $T_*=T_*(\mu_0)$, and for $T\subseteq H_{\ge3}$ let $C_T^{\ge3}:=\{x:\{l\in H_{\ge3}:x\in A_l\}=T\}$.

1. **(3-cells of $H_{\ge3}$.)** Let $T=\{l_1,l_2,l_3\}\in\binom{H_{\ge3}}3$, $e_1\ge e_2\ge e_3\ge3$, $e_j=-v_\varpi(c_{l_j})$, $A_{123}=A_T$.
   - (a) If $C_T^{\ge3}\setminus U_{\le T_*}\ne\emptyset$, then $e_1=e_2>e_3$.
   - (b) If moreover $e_1\ge e_3+3$, then $v_\varpi(c_{l_1}-c_{l_2})=-e_3$, the pieces $l_1,l_2$ lie in distinct connected components $\mathcal K(l_1)\ne\mathcal K(l_2)$ of $\Gamma_2^{\mathrm{deep}}$, and $e_3=-v_\varpi(c_{r_{\mathcal K(l_1)}}-c_{r_{\mathcal K(l_2)}})$.
   Since $C_T^{\mathrm{deep}}\subseteq C_T^{\ge3}$, the replacement $\tilde f_T$ of [[S4115]](2) can be chosen $\equiv0$ for every such $T$ violating (a) or (b).
   - (c) Let $r_T:=\sum_{j=1}^3\hat c_{l_j}\tau_{l_j}$ on $A_{123}$, with $\hat c_l$ as in [[S4115]](1). If $\dim A_{123}>T_*+\lceil\log_2M\rceil+8$ and $\dim(A_{123}\cap A_l)\le T_*$ for every $l\in H_{\ge3}\setminus T$, then $r_T(x)\in\varpi^{-2}R$ for all $x\in A_{123}$, and $\varpi^4r_T$ is an $R$-combination of stabilizer states in $\mathrm{span}\{\tau_{l_j}|_{A_{123}}\}_{j\le3}$.

2. **(Codimension drop.)** Let $S\subseteq H$, $|S|\ge2$, with $A_S\ne\emptyset$ and $\dim A_S\le T_*$; in particular $S$ may be any index set of a flat of $\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},[3,\mu_0],T_*)$. Then for every spanning tree $\mathcal T$ on $S$ rooted at $l_1\in S$, with edges directed away from the root,
   $$\sum_{(u,v)\in E(\mathcal T)}\mathrm{codim}_{A_u}(A_u\cap A_v)\ge\dim A_{l_1}-T_*,\qquad\sum_{l\in S}(n-\dim A_l)\ge n-T_*.$$
   In particular, if $\Delta\ge1$ and every edge of a spanning tree on $S\subseteq H$ rooted at $l_1$ has relative codimension $\le\Delta$, and $A_S\ne\emptyset$, $\dim A_{l_1}>T_*+(|S|-1)\Delta$, then $\dim A_S>T_*$.

3. **(Fixed-$k$ bounds.)** Let $h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$, $\delta\in(0,1]$.
   - At $\mu_0=2$, $k\in\{3,4,5,7\}$, if $M=\chi(D^n_k)$, then $\chi(D^n_k)\ge\delta\binom nk/D_k(a_N-1+\lceil5k/2\rceil)=\Omega_{k,\delta}((n/\log n)^k)$.
   - At $\mu_0=3$, $e_*=e_{\mathrm{cell}}^*(3)$, $N_3^{\mathrm{lo}}:=|\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},[3,3],T_*(3))|$: $M+N_3^{\mathrm{lo}}\ge\delta\binom nk/D_k(T_*(3))=\Omega_{k,\delta}((n/\log n)^k)$.
   - At $\mu_0=3$, $k=7$, if $M=\chi(D^n_7)$, then $\chi(D^n_7)=\Omega_\delta((n/\log n)^{7/3})=\omega(n^{2.33})$.
   - At $\mu_0=3$, $k\in\{3,4,5\}$, $0<\epsilon\le k-2$, if $M=\chi(D^n_k)$ and $N_3^{\mathrm{lo}}=O(M^{k/(2+\epsilon)})$, then $\chi(D^n_k)=\Omega_{k,\epsilon,\delta}((n/\log n)^{2+\epsilon})$.

## Description

Corrected form of S2625, on [[S4115]]. Each conclusion is conditional on the Hilbert hypothesis of clause 3, as in S4062.

What was overclaimed in S2625 (`attacks/round36-referee/referee-N05.md`). Clause 3 at $k\in\{3,4,5\}$ took $N_3^{\mathrm{lo}}$ over $H_{\ge3}$, which is the unproved form of S2624(2). Here $N_3^{\mathrm{lo}}$ is over $H_{\mathrm{deep}}$. The cases $\mu_0=2$ and $k=7$ are unaffected, since $N_3^{\mathrm{lo}}\le\binom M3$ either way.

Other changes. Each $\chi$ conclusion now has $M=\chi(D^n_k)$. "$\chi\ge n^{2+\epsilon}$" read $(n/\log n)^{2+\epsilon}$. Clause 1 is stated on cells relative to $H_{\ge3}$, where extra active pieces of depth $\le2$ are allowed; the sealed "$\tilde f_T$ can be chosen zero unless" referred to the Moebius web of S2624(2). In (c), $d_{\mathrm{cut}}(3)$ is written out, depth $\le4$ comes from S0183 rather than S0425, and the states may live on subflats of $A_{123}$. The dead citations S2344(3), S2345(3), S2346 are replaced by S4080, S4061, S4062. S0052, S0623, S2343, S2403, S2420, S4031 were never invoked; S2400(1) and S0183 were invoked and unlisted.

Proof. (a), (b): apply S4080(1) and S4026 at $e_{\mathrm{sh}}=2$, where $H_{\mathrm{deep}}$ is $H_{\ge3}$ and the deep cell is $C_T^{\ge3}$. By S2342(3), $c_u-c_v\in R$ inside a component of $\Gamma_2^{\mathrm{deep}}$ at $e_{\mathrm{sh}}=0$. So $v_\varpi(c_{l_1}-c_{l_2})<0$ separates the components, and $c_{l_j}\equiv c_{r_{\mathcal K(l_j)}}$ mod $R$ gives the last equality. (c): `attacks/round36-referee/Z4-note.md`, section 2. Clause 2: S4061, and subadditivity of codimension on a non-empty intersection. Clause 3: at $\mu_0=2$ this is S4062 at $e_{\mathrm{sh}}=0$. At $\mu_0=3$ take $E_{\mathrm{ov}}$ equal to the overlap locus in [[S4115]](2), so that $\delta\binom nk\le(|L|+N_3^{\mathrm{lo}})D_k(T_*(3))$, with $D_k(T_*(3))=O_k((\log n)^k)$ by S3906. At $k=7$ use $N_3^{\mathrm{lo}}\le\binom M3$. At $k\in\{3,4,5\}$, $k/(2+\epsilon)\ge1$ gives $M+N_3^{\mathrm{lo}}=O(M^{k/(2+\epsilon)})$.

## Evidence

- `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md`, Theorem 5.2.
- `attacks/round36-referee/referee-N05.md`, sections 2 and 4, S2625.
- `attacks/round36-referee/Z4-note.md`, section 2.

## History

- 2026-10-30 created in round 36 by agent Z4 as corrected form of S2625.
- 2026-10-30 attacks/round36-referee/Z4-report.md: corrected form of S2625.
- 2026-10-31 Edge S0183 re-pointed to S4220: clause (c) uses only $a_{\max}\le2$ on the span of three states; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Minor. Every clause re-derived from S4080, S4026, S4115, S4220, S2620, S4061, S3906. Slip: $\Gamma_2^{\mathrm{deep}}$, $r_{\mathcal K}$ undefined, and S2342(3) needs component depth $\ge3$, which S2342(2) supplies. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
