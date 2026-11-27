---
id: S4117
aliases: [S4117]
kind: theorem
title: Shifted-cutoff component collapse eliminating shallow-e_3 and mixed-layer 3-cells, with the slicing threshold at a_N
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0041, S0047, S2240, S2342, S2343, S2640, S4060, S4080, S4081]
assumes: []
concludes: []
related: [S2643, S2346, S2403, S2405, S2644, S2645, S3906]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round36-referee/referee-N05.md]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [shifted-cutoff, component-collapse, 3-cell-elimination, mixed-layer-cap, zero-blowup, successor]
lean:
statement_sha: f98ff527de0177dc
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_ls_l$ on $\mathbb F_2^n$ ($n\ge k\ge2$, $c_l\in\mathbb Q(i)$, $s_l=\tau_l\mathbf 1_{A_l}$), fix a dimension threshold $T_*\ge k$ and an integer cutoff $e_{\mathrm{cut}}\ge0$, and define $L=\{l:\dim A_l\le T_*\}$, $H=\{l:\dim A_l>T_*\}$, $U_{\le T_*}=\bigcup_{l\in L}A_l$, $H_{\le m}=\{l\in H:-v_\varpi(c_l)\le m\}$, $H_{\ge m}=\{l\in H:-v_\varpi(c_l)\ge m\}$, and $T_H(x)=\{l\in H:x\in A_l\}$.

1. **(Flat-preserving collapse off $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$.)** Assume all pieces in $H_{\ge e_{\mathrm{cut}}+3}$ are $\varpi^3$-normalized via [[S2342]](1), and let $\widehat G_{\ge e_{\mathrm{cut}}+3}$ be the graph on $H_{\ge e_{\mathrm{cut}}+3}$ with an edge $\{l_1,l_2\}$ whenever some $x\in\mathbb F_2^n\setminus U_{\le T_*}$ has $T_H(x)\cap H_{\ge e_{\mathrm{cut}}+1}=\{l_1,l_2\}$. Setting $\tilde c_l:=c_l-c_{\mathrm{root}(\mathcal K)}$ on each connected component $\mathcal K$ of $\widehat G_{\ge e_{\mathrm{cut}}+3}$ and $\tilde c_l:=c_l$ for $l\in H_{\le e_{\mathrm{cut}}+2}$ (or applying [[S2640]](3) with $e_{\mathrm{sh}}=e_{\mathrm{cut}}$) produces $\tilde c_l\in\varpi^{-(e_{\mathrm{cut}}+2)}R$ for all $l\in H$ on the exact original high flats, such that
   $$\widetilde G_H^{(e_{\mathrm{cut}})}(x):=\sum_{l\in H}\tilde c_ls_l(x)=\mathbf 1_{\Lambda_k}(x)\qquad\forall x\in\mathbb F_2^n\setminus\big(U_{\le T_*}\cup\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\big).$$

2. **(Cells where the identity holds.)** With no auxiliary flats, $\widetilde G_H^{(e_{\mathrm{cut}})}(x)=\mathbf 1_{\Lambda_k}(x)$ holds on:
   - every 2-cell $C_{\{l_1,l_2\}}^H\setminus U_{\le T_*}$;
   - every $m$-cell $C_T^H\setminus U_{\le T_*}$ ($m\ge3$) with $|T\cap H_{\ge e_{\mathrm{cut}}+1}|\le2$;
   - in particular every 3-cell $C_{\{l_1,l_2,l_3\}}^H\setminus U_{\le T_*}$ with $e_1=e_2>e_3$ and $e_3\le e_{\mathrm{cut}}$, at every gap $\delta=e_1-e_3\ge1$;
   - at $e_{\mathrm{cut}}=2$, every 3-cell of the form in [[S4081]](3): meeting both $\Lambda_k$ and $\mathbb F_2^n\setminus\Lambda_k$ with $c_{l_2}=-\bar\zeta_{12}c_{l_1}$, which forces $e_3\le2$.

3. **(Slicing.)** Let $a_N:=\lceil\log_2\binom nk\rceil$ and $T_*:=a_N-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$. For every cover $E_{\mathrm{ov}}\supseteq\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\setminus U_{\le T_*}$,
   $$\binom nk\le|L|\,D_k\big(a_N-1+\lceil\tfrac k2(e_{\mathrm{cut}}+5)\rceil\big)+h_{E_{\mathrm{ov}}}(k).$$

## Description

Corrected form of S2643. Clauses 1 and 2 stand, and clause 3 is fixed.

What was overclaimed (`attacks/round36-referee/referee-N05.md`). S2643(3) has threshold $a_{N_{\mathrm{eff}}}-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$ with $N_{\mathrm{eff}}=\lfloor(e_{\mathrm{cut}}+2)/2\rfloor+2$. The symbol $a_{N_{\mathrm{eff}}}$ is defined nowhere. Its only definition, $a_m=\lceil\log_2m\rceil$ of S0620, gives a constant, far below what the proof reaches. The proof reaches $a_N$.

What changed. $a_N$ in clause 3, by [[S4060]] with $G=\widetilde G_H^{(e_{\mathrm{cut}})}$, $e=e_{\mathrm{cut}}+2$, $\mathcal F=\{A_l\}_{l\in L}$, $E=E_{\mathrm{ov}}$; this is W3-D's reading of S2643, and it is S4062's threshold. In clause 2 the two sealed brackets are gone: "$\tau_{l_2}=-\tau_{l_1}$ for $\delta\ge3$" needs $e_1\ge e_{\mathrm{cut}}+3$, and "$c_{l_1}-c_{l_2}\in\varpi^{-e_3}R$" fails for $e_3<0$ (N05). Neither is needed: such a cell has at most $2$ pieces in $H_{\ge e_{\mathrm{cut}}+1}$, so it lies off $\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$, and clause 1 applies. S2401, S2402 are now S4080, S4081, whose cap $e_3\le2$ is the one the last bullet uses; the sealed range of S2402(3) was false, the cap is not. S0052 is replaced by S4060. S0065, S2140, S2142, S2241, S2400, S2642 were never invoked.

Whether $a_N$ could be lowered is open: N05 flag 1 notes that the isolating product may give $k$ in place of $\lceil\log_2N\rceil$. Not chased here.

Proof. Clause 1: [[S2342]], [[S2343]] at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$; the off-overlap sum is unchanged, by route 18 Theorem 4.1. Clause 2: containment in the complement of $\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$, with [[S4081]](3) for the last bullet. Clause 3: above.

## Evidence

- `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Theorem 4.1.
- `attacks/round36-referee/referee-N05.md`, sections 2 and 4, S2643.

## History

- 2026-10-30 created in round 36 by agent Z4 as corrected form of S2643.
- 2026-10-30 attacks/round36-referee/Z4-report.md: corrected form of S2643.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. Clause 1 direct from S2342(2) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ plus S2240(2); clause 2 by containment; clause 3 is S4060 with $e=e_{\mathrm{cut}}+2$, whose $T$ equals sealed $T_*$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
