---
id: S4115
aliases: [S4115]
kind: theorem
title: Pair-eliminated general-mu0 2-adic layer slicing with the Mobius web on H_deep, starting at multiplicity 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0041, S0047, S0420, S2260, S2342, S2343, S4060, S4104, S4240]
assumes: []
concludes: []
related: [S2624, S2405, S2424, S2580, S2346, S0023, S0622]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md#sec-5, attacks/round36-referee/referee-N05.md, attacks/round36-referee/Z4-note.md#sec-1]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [Dicke, pair-elimination, general-mu0, 2-adic-slicing, spanning-tree, shell-free, successor]
lean:
statement_sha: 2328178414ff1e4d
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $n\ge k\ge2$ qubits ($c_l\in\mathbb Q(i)$), fix integers $\mu_0\ge2$ and $e_{\mathrm{sh}}\ge0$, let $s_{\mu_4}$, $s_{\mathbb R}$ be the ceilings of [[S4104]], and put $e_{\mathrm{cell}}^*(\mu_0):=e_{\mathrm{sh}}+2+\bar e_{\mathrm{cell}}(\mu_0)$, $e_{\mathrm{acell}}^*(\mu_0):=e_{\mathrm{sh}}+2+\bar e_{\mathrm{acell}}(\mu_0)$, where $\bar e_{\mathrm{cell}}(2)=\bar e_{\mathrm{acell}}(2)=0$ and, for $\mu_0\ge3$, $\bar e_{\mathrm{cell}}(\mu_0)=s_{\mu_4}(\mu_0)$, $\bar e_{\mathrm{acell}}(\mu_0)=s_{\mathbb R}(\mu_0)$. For $e_*\in\{e_{\mathrm{cell}}^*(\mu_0),e_{\mathrm{acell}}^*(\mu_0)\}$ set
$$a_N:=\Big\lceil\log_2\binom nk\Big\rceil,\qquad T_*(\mu_0):=a_N-1+\Big\lceil\frac k2(e_*+3)\Big\rceil,$$
$$L:=\{l:\dim A_l\le T_*(\mu_0)\},\quad U_{\le T_*(\mu_0)}:=\bigcup_{l\in L}A_l,\quad H:=[M]\setminus L,\quad H_{\mathrm{deep}}:=\{l\in H:v_\varpi(c_l)\le-e_{\mathrm{sh}}-1\},$$
$H_{\ge s}:=\{l\in H:-v_\varpi(c_l)\ge s\}$, and let $\mathrm{Ov}_m(H')$ be the set of points in at least $m$ flats of $H'$. For $H'\subseteq H$ let $\mathcal F_{\mathrm{lo}}^{\max}(H',[3,\mu_0],T)$ be the inclusion-maximal flats in $\{A_S:S\subseteq H',\ 3\le|S|\le\mu_0,\ 0\le\dim A_S\le T\}$. Put $\Omega_{\mu_0}:=\mathbb F_2^n\setminus(U_{\le T_*(\mu_0)}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$. Then:

1. **(Spanning-tree elimination of 1-cells and 2-cells.)** By [[S2343]](1), with $\varpi^3$-normalized pieces ([[S2342]]), there are $(\tilde c_l)_{l\in H_{\mathrm{deep}}}\in(\varpi^{-(e_{\mathrm{sh}}+2)}R)^{H_{\mathrm{deep}}}$ on the original high flats such that $r_{\mathrm{deep}}(x):=\sum_{l\in H_{\mathrm{deep}}}(c_l-\tilde c_l)\tau_l(x)\mathbf 1_{A_l}(x)$ vanishes on all 1-cells and 2-cells of $H_{\mathrm{deep}}$ outside $U_{\le T_*(\mu_0)}$, satisfies $r_{\mathrm{deep}}(x)\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ on $\mathbb F_2^n\setminus U_{\le T_*(\mu_0)}$, and is supported on $H_{\ge e_{\mathrm{sh}}+3}$, with $\hat c_l:=c_l-\tilde c_l$ constant on each Case-A connected component of $\Gamma_2^{\mathrm{deep}}$.

2. **(Truncated Moebius recombination from $|S|=3$ on $H_{\mathrm{deep}}$.)** For $e_*=e_{\mathrm{cell}}^*(\mu_0)$ there are combinations $\tilde f_T$ of $\{\tau_l|_{A_T}\}_{l\in T}$ of depth $\le e_*$, for $T\subseteq H_{\mathrm{deep}}$, $3\le|T|\le\mu_0$, $A_T\ne\emptyset$, with $\tilde f_T=r_{\mathrm{deep}}$ on $C_T^{\mathrm{deep}}\cap\Omega_{\mu_0}$; any choice with this property works, and $\tilde f_T\equiv0$ is allowed when that set is empty. With $\tilde g_S:=\sum_{T\subseteq S,\ |T|\ge3}(-1)^{|S\setminus T|}\tilde f_T|_{A_S}$,
   $$r_{\mathrm{deep}}(x)=\sum_{S\subseteq H_{\mathrm{deep}},\ 3\le|S|\le\mu_0,\ A_S\ne\emptyset}\tilde g_S(x)\mathbf 1_{A_S}(x)\qquad\forall x\in\Omega_{\mu_0}.$$
   Consequently, for every $E_{\mathrm{ov}}\supseteq\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*(\mu_0)}$,
   $$\binom nk\le\Big(|L|+\big|\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},[3,\mu_0],T_*(\mu_0))\big|\Big)D_k(T_*(\mu_0))+h_{E_{\mathrm{ov}}}(k)\le\Big(|L|+\sum_{j=3}^{\mu_0}\binom{|H_{\mathrm{deep}}|}j\Big)D_k(T_*(\mu_0))+h_{E_{\mathrm{ov}}}(k).$$
   For $e_*=e_{\mathrm{acell}}^*(\mu_0)$ the same holds on the relative-parity sub-flats of [[S4104]], and
   $$\binom nk\le\Big(|L|+\sum_{j=3}^{\mu_0}2^{j-1}\binom{|H_{\mathrm{deep}}|}j\Big)D_k(T_*(\mu_0))+h_{E_{\mathrm{ov}}}(k).$$
   At $\mu_0=2$ the family is empty and $\binom nk\le|L|D_k(T_*(2))+h_{E_{\mathrm{ov}}}(k)$.

## Description

Successor of S2624. Clause 1 is the root's. Clause 2 keeps the threshold and replaces $H_{\ge e_{\mathrm{sh}}+3}$ by $H_{\mathrm{deep}}$ in the Moebius web and in both counts. No quadratic term and no $D_{k-1}(n)$ shell term.

What was wrong. S2624(2) said that only $S\subseteq H_{\ge e_{\mathrm{sh}}+3}$ enter. The failing step is route 17: "any cell $T$ with $|T\cap H_{\ge e_{\mathrm{sh}}+3}|\le2$ also has $r_{\mathrm{deep}}=0$". But $r_{\mathrm{deep}}$ vanishes off $\mathrm{Ov}_3(H_{\mathrm{deep}})$, not off $\mathrm{Ov}_3(H_{\ge e_{\mathrm{sh}}+3})$. Example E3 of `attacks/round36-referee/referee-N05.md` ($e_{\mathrm{sh}}=0$, $\mu_0=3$, $k=2$, $n=32$): two pieces of depth $3$ plus one of depth $1$ give $r_{\mathrm{deep}}(x)=2\hat c\ne0$ at a point of $\Omega_3$, while no $S\subseteq H_{\ge3}$ has $|S|\ge3$. The sealed inequality is not refuted there: it is unproved for $\mu_0\ge3$.

What changed. The web lives on $H_{\mathrm{deep}}$. The second repair of N05, with $S\subseteq H_{\ge e_{\mathrm{sh}}+3}$ at a threshold with $e_*$ raised by $2$, is this card at $e_{\mathrm{sh}}+2$, since $H_{\mathrm{deep}}$ at $e_{\mathrm{sh}}+2$ is $H_{\ge e_{\mathrm{sh}}+3}$. There the cover need only contain $\mathrm{Ov}_{\mu_0+1}(H_{\ge e_{\mathrm{sh}}+3})$. At $\mu_0=2$ the root stands unchanged.

The ceilings are those of [[S4104]]: S2580's sealed table is false at $\mu_0=4,5$, and the root named S2424, S2580 only for the Moebius step, which is [[S2102]]. The closure step is [[S4060]], not sealed S0052 (W3-D). S0425, S2161, S2162, S2221, S2261 gave ceiling values only, and S2240 was never invoked. Proof: `attacks/round36-referee/Z4-note.md`, section 1.

## Evidence

- `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md`, Theorem 5.1.
- `attacks/round36-referee/referee-N05.md`, sections 2 and 4, S2624.
- `attacks/round36-referee/Z4-note.md`, section 1.
- `writeup/flat_web_slicing_and_log_law.tex`, Theorem S2624: the write-up already has the $H_{\mathrm{deep}}$ family at $e_{\mathrm{sh}}=0$, $e_*=2+\bar e_{\mathrm{acell}}$, though with the old ceiling table.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2624.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2624.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Minor. Clause 2 re-derived on $H_{\mathrm{deep}}$ with S4060; both counts hold. Clause 1 uses "Case-A", $\Gamma_2^{\mathrm{deep}}$, $C_T^{\mathrm{deep}}$, undefined in the card: read as S2343's components of depth $\ge e_{\math
- 2026-10-31 Uses the truncated Moebius step only, kept in S4240; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
