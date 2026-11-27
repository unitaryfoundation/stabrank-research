---
id: S4143
aliases: [S4143]
kind: theorem
title: Seven constraints on deep 3-cells of the cutoff-2 discrepancy locus, with sized symplectic dichotomy and hull pruning
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S2342, S2620, S2621, S2681, S2682, S2820, S2821, S2824, S2840, S2841, S2880, S4080, S4147, S4151, S4153, S4156, S4141]
assumes: []
concludes: []
related: [S3222, S2643, S2687, S2844, S2862, S4142, S4141, S2149]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md, attacks/round36-referee/Z7-note.md#s4143]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round36, Dicke, deep-3cells, component-collapse, layer-hull, successor]
lean:
statement_sha: 615f809361f70999
---

## Statement

Let $k\ge3$ be fixed, $e_{\mathrm{sh}}=0$, $T_*=a_N-1+\lceil5k/2\rceil=O_k(\log n)$ ([[S4147]]), and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$, $c_l\in\mathbb Q(i)$, be $\varpi^3$-normalized on $H_{\mathrm{deep}}=\{l\in H:v_\varpi(c_l)\le-1\}$ ([[S2342]]). Put $H_{\ge m}:=\{l\in H:-v_\varpi(c_l)\ge m\}$. Let $\Delta_3\subseteq\mathrm{Ov}_3(H_{\ge3})\setminus U_{\le T_*}$ be the discrepancy locus of the exchange of [[S2880]] taken at shallow cutoff $2$ (its deep web is $H_{\ge3}$, its graph $\widehat\Gamma_2^{\mathrm{deep}}$ lives on $H_{\ge5}$). Every $x\in\Delta_3$ lies in $\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$ or in a unique deep 3-cell $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ with $T=\{l_1,l_2,l_3\}\subseteq H_{\ge3}$, $e_1\ge e_2\ge e_3$. For every such $T$:

1. **(Hierarchy)** $e_1=e_2>e_3\ge3$, and whenever $c_{l_1}-c_{l_2}\in\varpi^{-2}R$, $\delta:=e_1-e_3\in\{1,2\}$. No such $T$ has $\delta\ge3$ with $\{l_1,l_2\}\in E(\widehat\Gamma_2^{\mathrm{deep}})$.
2. **(Coherent pairs)** If $c_{l_1}-c_{l_2}\in R$, then $\tau_{l_2}|_{A_{123}}\not\equiv-\tau_{l_1}|_{A_{123}}$.
3. **(Atom confinement, [[S2681]], [[S2682]])** At $\delta=1$: $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\subseteq H_{123}^{\mathrm{odd}}\cap\{\hat q_{12}=\ell_{13}\}$ and $H_{123}^{\mathrm{even}}\setminus U_{\le T_*}\subseteq\mathrm{Ov}_4(H_{\ge e_1-1})$. At $\delta=2$: $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\subseteq Q_{123}(+1)$ and $(H_{123}^{\mathrm{odd}}\sqcup Q_{123}(-1))\setminus U_{\le T_*}\subseteq\mathrm{Ov}_4(H_{\ge e_1-2})$.
4. **(Sized symplectic dichotomy)** Let $2r_{12}=\mathrm{rank}_{\mathbb F_2}(B_{\beta_{12}}|_{W_{12}^0\times W_{12}^0})$ and $d_{123}=\dim A_{123}$. If $d_{123}\ge T_*+\lceil\log_2(16|L|)\rceil$ and $2^{d_{123}}\ge16D_k(d_{123})$, then either $\mathrm{codim}_{A_{12}}(A_{123})\ge r_{12}$, or at least $\frac18|A_{123}|$ points of $A_{123}\setminus(\Lambda_k\cup U_{\le T_*})$ lie in $\mathrm{Ov}_4(H_{\mathrm{deep}})$.
5. **(Layer hull)** If $A_{123}\cap\Lambda_k\ne\emptyset$, then on $A_{123}^{(k)}=\mathrm{aff}(A_{123}\cap\Lambda_k)$, of dimension $d_T^{(k)}=d^{(k)}(A_{123})$: $C_0(A_{123}^{(k)})=\emptyset$, $s_0(A_{123}^{(k)})=0$, $0\notin A_{123}^{(k)}$ for odd $k$, $d_{\min}(\bar A_{123,0}^{(k)})\ge4$, and
$$|A_{123}\cap\Lambda_k|\le\min\Big(D_{k-r_1}(d_T^{(k)}),\ \big(1+(\tfrac{k-1}2+\tfrac1k)s_{\max}^{(k)}(A_{123})\big)D_{k-1}(d_T^{(k)})\Big).$$
6. **(Hull pruning)** This clause holds for every $T\in\binom H3$ with $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$. If $d_4^{\mathrm{hull}}\ge T_*$ and $\dim(A_{T\cup\{l'\}}\cap A_{123}^{(k)})\le d_4^{\mathrm{hull}}$ for all $l'\in H\setminus T$, then $d^{(k)}(A_{123})\le d_4^{\mathrm{hull}}+k+8+\lceil\log_2M\rceil$.
7. **(Disjoint pairs and sunflowers)** Let $E_T:=(C_T^{\mathrm{deep}}\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$ and $F_T^{(k)}:=\mathrm{aff}_{\mathbb F_2}(E_T)$. If $E_T$ has no disjoint pair, then $|E_T|\le kD_{k-1}(\dim F_T^{(k)})$. Otherwise, for any disjoint pair $x_1,x_2\in E_T$, the map $x\mapsto x_1+x_2+x$ sends all but at most $\binom{2k}k$ points of $E_T$ injectively into $F_T^{(k)}\setminus\Lambda_k$. If moreover $|E_T|\ge f(k,3)+1$, then at least $\binom{|E_T|}3/\big(M_{\mathrm{sf}}(k)\binom{f(k,3)+1}3\big)$ distinct 3-sunflower sums of $E_T$ lie in $F_T^{(k)}\setminus\Lambda_k$ ([[S2841]]). All these sums avoid every codimension-1 puncture of $A_{123}$ by a piece of $L\cup(H_{\mathrm{deep}}\setminus T)$.

## Description

Successor of S3222, which is Wrong in clause 4 only. N10's example ($k=3$, $n=100$, three deep pieces, $e=(6,6,5)$, $c=0<r_{12}=1$, $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$) shows that clause 4 needs size hypotheses: S2861(2) can land entirely in $U_{\le T_*}$.

What changed.
- $\Delta_3$ is now the discrepancy of the exchange at cutoff $2$. At cutoff $0$ a cell $(3,3,2)$ stays in $\Delta_3$ and "$e_3\ge3$" fails.
- Clause 4 carries the hypotheses and rests on S4153, the corrected form of S2862: its alternative $c\ge r_{12}+\gamma$ gives the weaker $c\ge r_{12}$ here, and if $c<r_{12}$ its protrusion branch holds. S2862 itself is Wrong: at $c=r_{12}$ neither sealed alternative need hold (N13), but that case lies in the first alternative here.
- Clause 5 carries $A_{123}\cap\Lambda_k\ne\emptyset$.
- Clause 7: the sunflower count carries $|E_T|\ge f(k,3)+1$, because S2844 is Wrong without it (N12); the symbol $d_T^{(k)}$ of the root meant two things, here $\dim F_T^{(k)}$ is written out; "all codimension-1 punctures" is limited to the family that misses $E_T$.

Clause 1 no longer needs S2402 or S2643: triples with $e_3\le2$ are outside $\mathrm{Ov}_3(H_{\ge3})$ by definition. S2784 and S2825 are not invoked; clause 6 is the count of S4142(2) with degree $6$ from S2621(1), and clause 7 needs S4151(1), S2840(3), S2841(3) and S4156(1). S2401 is replaced by S4080, S2842 by S4156, S2844 by S4151, S2862 by S4153. S2687 was never invoked.

No slicing inequality is stated here. The exchange at cutoff $2$ closes only at $T_*\ge a_N-1+\lceil7k/2\rceil$ (S2880(3)), which is not this $T_*$.

## Evidence

- `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md`, Theorem 4.2.
- `attacks/round36-referee/referee-N10.md`, S3222; `attacks/round36-referee/referee-N12.md`, S2844; `attacks/round36-referee/referee-N13.md`, S2862.
- `attacks/round36-referee/Z7-note.md`, section S4143.

## History

- 2026-10-30 created in round 36 by agent Z7, successor of S3222.
- 2026-10-30 attacks/round36-referee/Z7-report.md: successor of S3222.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Minor. All seven clauses hold. Clause 3 at $\delta=1$ cites S2681(4), sealed only for constant $\ell_{12}$ on $A_{123}$; the lock is pointwise, so S4141(2)(a) repairs it. Clause 1's edge cases rechecked. |
- 2026-10-31 Per attacks/round36-referee/referee-N89.md, clause 2(a) of S4141 is invoked for clause 3.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
