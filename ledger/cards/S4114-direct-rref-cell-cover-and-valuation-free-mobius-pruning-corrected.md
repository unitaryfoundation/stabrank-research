---
id: S4114
aliases: [S4114]
kind: theorem
title: Direct RREF low-dimension cell cover and valuation-free full-web Boolean Mobius pruning at T0 = 3(mu0-1) + k + aN, cell form
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0041, S0047, S2620, S2621, S4090]
assumes: []
concludes: []
related: [S2623, S2423, S4031, S0023, S0622]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md#sec-4, attacks/round36-referee/referee-N05.md]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [Dicke, mobius-pruning, valuation-free, rref-pivot, successor]
lean:
statement_sha: f921b53142724409
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $n\ge k\ge1$ qubits with arbitrary $c_l\in\mathbb C\setminus\{0\}$, and fix an integer $\mu_0\ge1$. For a threshold $T\ge0$ take $L$, $H$, $U_{\le T}$, $C_{T'}^H$, $g_{T'}^H$, $P_{T'}^{\ne0}$ as in [[S2621]], let $\mathrm{Ov}_m(H)$ be the set of points in at least $m$ flats of $H$, and put
$$\mathcal A_{\mathrm{act}}(H,\mu_0):=\{T'\subseteq H:1\le|T'|\le\mu_0,\ (C_{T'}^H\setminus U_{\le T})\cap\Lambda_k\ne\emptyset\}.$$

1. **(Direct cell cover.)** At threshold $T=T_*\ge0$, every point of $\Lambda_k\setminus(U_{\le T_*}\cup\mathrm{Ov}_{\mu_0+1}(H))$ lies in the cell $(C_{T'}^H\setminus U_{\le T_*})\cap\Lambda_k$ of exactly one $T'\in\mathcal A_{\mathrm{act}}(H,\mu_0)$, so
   $$\binom nk\le|L|D_k(T_*)+\sum_{T'\in\mathcal A_{\mathrm{act}}(H,\mu_0)}D_k(\dim A_{T'})+\big|(\mathrm{Ov}_{\mu_0+1}(H)\setminus U_{\le T_*})\cap\Lambda_k\big|.$$
   In particular, if $d:\{1,\dots,\mu_0\}\to\mathbb Z_{\ge0}$ has $\dim A_{T'}\le d(|T'|)$ for every $T'\in\mathcal A_{\mathrm{act}}(H,\mu_0)$, then
   $$\binom nk\le|L|D_k(T_*)+\sum_{m=1}^{\mu_0}\big|\{T'\in\mathcal A_{\mathrm{act}}(H,\mu_0):|T'|=m\}\big|\,D_k(d(m))+\big|(\mathrm{Ov}_{\mu_0+1}(H)\setminus U_{\le T_*})\cap\Lambda_k\big|.$$

2. **(Valuation-free pruning.)** Put $a_N:=\lceil\log_2\binom nk\rceil$ and $T_0:=3(\mu_0-1)+k+a_N$ (or $2(\mu_0-1)+k+a_N$ if all high phases are real up to constant scalars), and work at threshold $T=T_0$, with $H_{>T_0}$ for $H$ and $L_{T_0}$ for $L$. For $T'\subseteq H_{>T_0}$, $1\le|T'|\le\mu_0$, set $\widetilde B_{T'}:=P_{T'}^{\ne0}$ if $T'\in\mathcal A_{\mathrm{act}}(H_{>T_0},\mu_0)$ and $\widetilde B_{T'}:=0$ otherwise, and for $A_{T'}\ne\emptyset$ set $\widetilde\Psi_{T'}:=\sum_{\emptyset\ne T''\subseteq T'}\widetilde B_{T''}\pmod2$ on $A_{T'}$, of $\mathbb F_2$-degree $\le3(|T'|-1)$. Let $\mathcal F_{\mathrm{lo}}^{\max,*}$ be the inclusion-maximal flats in $\{A_{T'}:T'\subseteq H_{>T_0},\ 2\le|T'|\le\mu_0,\ 0\le\dim A_{T'}\le T_0,\ \widetilde\Psi_{T'}\not\equiv0\}$. For every $E_{\mathrm{ov}}\supseteq\mathrm{Ov}_{\mu_0+1}(H_{>T_0})\setminus U_{\le T_0}$, with $U:=U_{\le T_0}\cup\bigcup_{F\in\mathcal F_{\mathrm{lo}}^{\max,*}}F\cup E_{\mathrm{ov}}$, we have $\Lambda_k\subseteq\mathrm{cl}_k(U)$ and
   $$\binom nk\le\big(|L_{T_0}|+|\mathcal F_{\mathrm{lo}}^{\max,*}|\big)D_k(T_0)+h_{E_{\mathrm{ov}}}(k).$$

3. **(Coherent pairs.)** Let $\{l_1,l_2\}\subseteq H_{>T_0}$ with $A_{l_1}\cap A_{l_2}\ne\emptyset$, $(C_{\{l_1,l_2\}}^{H_{>T_0}}\setminus U_{\le T_0})\cap\Lambda_k=\emptyset$ (in particular if $c_{l_1}\tau_{l_1}+c_{l_2}\tau_{l_2}\equiv0$ on $A_{l_1}\cap A_{l_2}$), and $\{l_1\}\in\mathcal A_{\mathrm{act}}(H_{>T_0},\mu_0)\iff\{l_2\}\in\mathcal A_{\mathrm{act}}(H_{>T_0},\mu_0)$ (e.g. if $c_{l_1},c_{l_2}\notin\mu_4$). Then $\widetilde\Psi_{\{l_1,l_2\}}\equiv0$ on $A_{l_1}\cap A_{l_2}$, so $T'=\{l_1,l_2\}$ does not put its flat into the family defining $\mathcal F_{\mathrm{lo}}^{\max,*}$. The same flat may still enter through another $T'$.

## Description

Successor of S2623. Every displayed inequality of the root stands. Two sentences did not.

What was wrong. (a) S2623(1) said each point lies in $A_T\cap\Lambda_k$ for a unique $T$. Uniqueness holds for cells, not for flats (the route's own text has cells). Example E1 of `attacks/round36-referee/referee-N05.md`: $n=2$, $k=1$, $T_*=0$, $\mu_0=3$, pieces $(-1)^{x_1}\mathbf 1_{\{01,10\}}$, $\mathbf 1_{\{10,11\}}$, $(-1)^{x_2}\mathbf 1_{\{10,11\}}$: the point $10$ lies in the flats of two active sets. (b) S2623(3) said $A_{l_1}\cap A_{l_2}$ "drops out of $\mathcal F_{\mathrm{lo}}^{\max,*}$ completely". Only the pair is removed: in example E2 ($k=1$, $n=16$, $\mu_0=2$) the same flat re-enters through $\{l_1,l_3\}$.

What changed. The cell form in clause 1, and the last two sentences of clause 3. In clause 1 the numbers $d(m)$ are arbitrary: the bound is a union bound, so neither S2622(2), refuted, nor S4031 is needed. S0065, S2140, S2142, S2422, S2423 were never invoked. S2420(1) is now S4090(1).

Proof, route 17 Theorem 4.1, checked in N05. Clause 1: at such a point $t=1\ne0$ and no low piece is active, so the active high set $T'$ has $1\le|T'|\le\mu_0$; then [[S4090]](1) and a union bound. Clause 2: by [[S2621]](1), $\widetilde B_{T''}=\mathbf 1_{\Lambda_k}$ on the punctured cell; so off $U_{\le T_0}\cup\mathrm{Ov}_{\mu_0+1}(H_{>T_0})$, the sum of the $\widetilde\Psi_{T'}\mathbf 1_{A_{T'}}$ is $\mathbf 1_{\Lambda_k}$ mod $2$. Terms with $\dim A_{T'}>T_0$ are orthogonal to $\mathrm{RM}(k+a_N,n)$, by the degree bound of [[S2620]](1) (singletons are in this group). The remaining terms lie in $\bigcup\mathcal F_{\mathrm{lo}}^{\max,*}$. Then [[S0047]]. Clause 3: $\widetilde\Psi_{\{l_1,l_2\}}=\widetilde B_{\{l_1\}}+\widetilde B_{\{l_2\}}+\widetilde B_{\{l_1,l_2\}}$, the last is $0$, and the first two are equal constants since $P_{\{l\}}^{\ne0}\equiv1$.

## Evidence

- `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md`, Theorem 4.1.
- `attacks/round36-referee/referee-N05.md`, sections 2 and 4, S2623.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2623.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2623.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Correct. Cells are disjoint; the mod $2$ Mobius sum reduces to $\widetilde B_S$; the high part is orthogonal to $\mathrm{RM}(k+a_N,n)$; S0047 applies. Clause 3 needs $\mu_0\ge2$ to be meaningful. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
