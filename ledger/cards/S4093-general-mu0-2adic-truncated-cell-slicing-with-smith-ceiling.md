---
id: S4093
aliases: [S4093]
kind: theorem
title: General-mu0 2-adic truncated cell slicing with Smith ceiling 5 at mu0 = 4
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0047, S0623, S2100, S2240, S4170]
assumes: []
concludes: []
related: [S2424, S0023, S0420, S0425, S0622, S2102, S2104, S2106, S2146, S2148, S2149, S2150, S2243, S2260, S2263, S4063]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-51, attacks/round36-referee/referee-N02.md, attacks/round36-referee/Z2-note.md#sec-3]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [Dicke, 2-adic-truncation, cell-closure, general-mu0, pair-web, super-quadratic, successor]
lean:
statement_sha: 86944d83726863b4
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $n\ge k\ge2$ qubits ($c_l\in\mathbb Q(i)$, $\tau_l$ $\mu_4$-valued Clifford phases, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$), let $\mu_0\ge1$ and $e_{\mathrm{sh}}\ge0$ be integers, and put $e(\mu_0):=e_{\mathrm{sh}}+\bar e(\mu_0)$ where $\bar e(1)=0$, $\bar e(2)=2$, $\bar e(3)=3$, $\bar e(4)=5$, and $\bar e(\mu_0)=s(\mu_0)\le\lfloor\mu_0\log_2\mu_0\rfloor-\mu_0+2$ for $\mu_0\ge5$, with $s$ the Smith ceiling of [[S2100]](ii). Set
$$a_N:=\Big\lceil\log_2\binom nk\Big\rceil,\qquad T_*:=a_N+\Big\lceil\frac k2\big(e(\mu_0)+3\big)\Big\rceil,$$
$$L:=\{l:\dim A_l\le T_*\},\quad U_{\le T_*}:=\bigcup_{l\in L}A_l,\quad H_{\mathrm{deep}}:=\{l:\dim A_l>T_*,\ v_\varpi(c_l)\le-e_{\mathrm{sh}}-1\},\quad H_{\mathrm{sh}}:=\{l:\dim A_l>T_*,\ v_\varpi(c_l)\ge-e_{\mathrm{sh}}\},$$
$T_{\mathrm{deep}}(x):=\{l\in H_{\mathrm{deep}}:x\in A_l\}$ and $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}):=\{x:|T_{\mathrm{deep}}(x)|\ge\mu_0+1\}$. Let $\mathcal T$ be the set of $T\subseteq H_{\mathrm{deep}}$ with $2\le|T|\le\mu_0$, $A_T\ne\emptyset$. Then:

1. **(Truncated cell web.)** There are $d_{l,T}\in\varpi^{-e(\mu_0)}R$ ($T\in\mathcal T$, $l\in T$) such that
   $$\widetilde G_{H,\mu_0}:=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{T\in\mathcal T}\sum_{l\in T}d_{l,T}\tau_l\mathbf 1_{A_T}$$
   satisfies $\widetilde G_{H,\mu_0}(x)=\mathbf 1_{\Lambda_k}(x)$ for all $x\in\mathbb F_2^n\setminus\big(U_{\le T_*}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\big)$.
2. **(Layer slicing bound.)** Let $\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},\mu_0,T_*)$ be the family of inclusion-maximal flats in $\{A_T:T\in\mathcal T,\ \dim A_T\le T_*\}$. For every $E_{\mathrm{ov}}\subseteq\mathbb F_2^n$ covering $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
   $$\binom nk\le\Big(|L|+\big|\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},\mu_0,T_*)\big|\Big)D_k(T_*)+h_{E_{\mathrm{ov}}}(k)\le\Bigg(|L|+\sum_{j=2}^{\mu_0}\binom{|H_{\mathrm{deep}}|}j\Bigg)D_k(T_*)+h_{E_{\mathrm{ov}}}(k).$$
3. **(Reduction.)** Fix integers $\mu_0\ge1$, $k>2\mu_0$ and $\delta\in(0,1]$ real. If for all large $n$, after modifying an optimal decomposition of $\mathbf 1_{\Lambda_k}$ by at most $O(n^2)$ states, $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$ is covered by a set $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(k)\le(1-\delta)\binom nk$, then for every $0<\epsilon<\frac k{2\mu_0}-1$,
   $$\chi(D^n_k)\ge\Omega_{k,\mu_0,\delta,e_{\mathrm{sh}}}\Big(\big(\frac n{\log n}\big)^{k/\mu_0}\Big)-O(n^2)=\omega(n^{2+\epsilon}),$$
   so the statement of [[S0622]] holds at this $k$, and [[S0023]] follows by [[S0623]].

## Description

Corrected form of S2424, Gap in `attacks/round36-referee/referee-N02.md`. The one change of substance is $\bar e(4)=5$. The sealed $\bar e(4)=4$ is an $L_S$ bound on one flat ([[S0425]]), while the replacement here must stay on $A_T$, where the ceiling is $s(4)=5$. N02 proves the root for $\mu_0\ne4$. At $\mu_0=4$ the value $5$ changes $T_*$, hence a new card.

Also changed. The route's Theorem 5.1(1) is about acells and $s_{\mathbb R}$, the sealed clause 1 about flats and $\bar e$; this card follows the sealed form, with the proof from N02 that goes through Smith on $\Omega_T^\circ$. $H_{\mathrm{sh}}$, $T_{\mathrm{deep}}$ are defined, and $\mu_R$ is replaced by the coefficient bound. Clause 2 drops the root's $+D_{k-1}(n)$, which the exact decomposition with point states makes unnecessary, so the root's display follows. Clause 3 has "for all large $n$", needed to reach S0622, and constants depend on $e_{\mathrm{sh}}$. Per `attacks/round35-repair/W3-D-report.md`, this does not repair S2150 as sealed.

S0622 is in `related`, not `uses`: it is the conclusion of a conditional clause, and an open card in `uses` would make the whole card conditional. N02 lists it as missing because the sealed text names it. S2102, whose $\bar e(4)=4$ N02 flags, is not used: the Moebius step is direct. S2243, S2260, S2420, S0425 were not needed.

The rate: at $\mu_0=4$, $T_*$ grows by at most $\lceil k/2\rceil$, so the bound in clause 3 keeps its form.

Proof. `attacks/round36-referee/Z2-note.md` section 3: Smith on the point set $\Omega_T^\circ$ with [[S2240]](1), (2) and truncated Moebius inversion for clause 1; [[S0052]] with point states and [[S0047]] for clause 2; arithmetic for clause 3. Truncation runs over all of $H_{\mathrm{deep}}$, so the failure of S2624 at sub-webs does not arise. Monotonicity of $s$: Z2-note section 1.

## Evidence

- `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`, Theorem 5.1.
- `attacks/round36-referee/referee-N02.md`, sections 2, 3 and the note on S2424.
- `attacks/round36-referee/Z2-note.md`, sections 1, 3.

## History

- 2026-10-30 created in round 36 by agent Z2 as corrected form of S2424.
- 2026-10-30 attacks/round36-referee/Z2-report.md: corrected form of S2424.
- 2026-10-30 $k\ge2$: clause 2 is S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Correct. Smith on $\Omega_T^\circ$ with monotone $s$, Moebius over subsets of size $\ge2$, closure by S4170(3), and the clause 3 arithmetic all re-derived for every $\mu_0$, including $\bar e(4)=5$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
