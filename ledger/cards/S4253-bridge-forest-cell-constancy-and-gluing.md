---
id: S4253
aliases: [S4253]
kind: theorem
title: forced cell-constancy dichotomy and forest gluing in coordinate-free bridge forests
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S0921, S2100, S2200, S4252]
assumes: []
concludes: []
related: [S2126, S0920, S0925, S1060, S1221, S2127, S2129, S0663, S2201, S2202, S2203, S4190]
proofs: [attacks/round30-structure/23-cell-01-rank.md, attacks/round36-referee/referee-N64.md]
referees: [attacks/round36-referee/referee-N116.md]
superseded_by:
tags: [bridge-forest, forced-cell-constancy, edge-gluing, rank-deficit, zero-one-target, round36]
lean:
statement_sha: 6dc77b323024ddb7
---

## Statement

Let $\mathfrak F=(\mathcal F,\{B_p\},\{F_b\},B)$ be a coordinate-free bridge forest in $\mathbb F_2^n$ ([[S2200]]), with $\mathcal R$, $\mathrm{ch}(p)$, $N_p$, $S_b$, $s^{\mathrm{br}}_p$, $s_p$, $\alpha_b$, $\gamma_p$, $\tau_p$ as there, and write $t\in V\cap R^{2^n}$ as $t=\sum_{p\in V(\mathcal F)}(x_ps^{\mathrm{br}}_p+y_ps_p)$. Fix a block $p$ and a child $b\in\mathrm{ch}(p)$.

1. **(Non-constant phase on $N_p$):** If $N_p\ne\emptyset$ and $\tau_p$ is non-constant on $N_p$, then $N_p$ is the realised $2$-way cell of $\{s^{\mathrm{br}}_p,s_p\}$, of rank $\rho_{N_p}=2$, and $-v_\varpi(x_p)\le2$, $-v_\varpi(y_p)\le2$.
2. **(Non-constant phase on $F_b$):** If $\tau_p$ is non-constant on $F_b$, then $F_b$ is the realised $3$-way cell of $\{s^{\mathrm{br}}_p,s_p,s^{\mathrm{br}}_b\}$, of rank $\rho_{F_b}=2$, and $-v_\varpi(y_p)\le2$, $-v_\varpi(\gamma_px_p+\alpha_bx_b)\le2$. If in addition $N_p\ne\emptyset$, then $-v_\varpi(x_p)\le2$ and $-v_\varpi(x_b)\le2$.
3. **(Equal constant phases):** If $N_p\ne\emptyset$ and $\tau_p$ takes the same constant value on $N_p$ and on $F_b$, then $t$ is constant on each of them and $\alpha_bx_b=t|_{F_b}-t|_{N_p}\in R$, so $v_\varpi(x_b)\ge0$; and $\alpha_bx_b\in\{0,\pm1\}$ if $t$ is $0/1$.
4. **(Forest gluing):** Let $t$ be $0/1$, and let $V_{\mathrm{cc}}\subseteq V(\mathcal F)$ be a set of blocks $p$ with $t|_{N_p}\equiv n_p\in\{0,1\}$ ($n_p$ arbitrary in $\{0,1\}$ if $N_p=\emptyset$) and $t|_{F_c}\equiv g_c\in\{0,1\}$ for every $c\in\mathrm{ch}(p)$. Take $g_c\in\{0,1\}$ arbitrary for children $c$ of blocks outside $V_{\mathrm{cc}}$, and take any $\beta_q\in\{0,1\}$ ($q\in V(\mathcal F)$) with $\beta_q=n_q$ on $V_{\mathrm{cc}}$. Then
   $$t=\sum_{r\in\mathcal R}\beta_r\mathbf 1_{B_r}+\sum_{c\notin\mathcal R}E_c+\sum_{q\notin V_{\mathrm{cc}}}\Big((t-\beta_q)\mathbf 1_{N_q}+\sum_{c\in\mathrm{ch}(q)}(t-g_c)\mathbf 1_{F_c}\Big),\qquad E_c:=(g_c-\beta_{p(c)})\mathbf 1_{F_c}+\beta_c\mathbf 1_{B_c},$$
   and $\chi(E_c)\le1$. So each block of $V_{\mathrm{cc}}$ costs at most one state against the two it owns.

## Description

Successor of [[S2126]], which round 36 refuted (referee N64). This is route 23 Theorem 2.3 in its own setting, which is [[S2200]], and not the sealed setting of S2126.

What was wrong. Sealed (F1)-(F3) is not route Definition 2.3a. There the bridge lives on $N_p\sqcup F_b$ with $F_b\subseteq Z_p$. A flat needs $|N_p|+|F_b|$ a power of $2$, so $F_b=Z_p$, a parent has at most one child, and (F3) limits trees to depth $1$. Legal forest, $n=2$: root $r$, $F_r=\mathbb F_2^2$, $N_r=\{x_1=0\}$; child $c$, $F_c=Z_r$, $N_c=\{10\}$, $Z_c=\{11\}$; $\tau_r\equiv1$; pieces $u^0_r=(1,0,0,-1)$, $u'_r=(1,-1,0,0)$, $B_{F_c}=(1,1,1,1)$, $u'_c=(0,0,1,-1)$. Then $t=(1,0,0,0)=\frac12u^0_r+\frac14u'_r+\frac14B_{F_c}-\frac14u'_c$ has $\rho_{N_r}=2$ and $-v_\varpi(y_r)=4$, against Case A: $N_r$ is two cells, so pinning does not apply. And $t=B_{F_c}$ breaks the edge identity of clause 2 and "$t|_{F_c}=x_{F_c}\tau_r|_{F_c}+S_c$": the bridge is counted twice.

What changed. The setting. Blocks are disjoint, and $N_p$ and $F_b$ are genuine cells. The route's parenthetical $v_\varpi(x_p)=v_\varpi(y_p)\in\{0,-1,-2\}$ in item 1 is dropped: it repeats the false tie of [[S2122]], and [[S4190]] gives $(0,1)$. In item 4, $g_c$ is made total and $\beta$ is fixed on $V_{\mathrm{cc}}$, so that the residual is displayed only where it survives. `uses`: [[S2200]] and [[S2100]] (for $s(\cdot)$) are added; [[S0001]], [[S1060]], [[S4190]] are not needed.

Inside the sealed text only three things stood, and no user needs them here: rank $1$ with non-constant phase forces $t\equiv0$, and Case B's constancy on $N_p$, both of which are [[S4190]](1a), (1b); and the identity for $\mathbf 1_{N_p\sqcup F_b}$.

Proof. Blocks are disjoint and $B_b$ misses $B_p$, so only the listed pieces meet $N_p$, $F_b$, with $s^{\mathrm{br}}_p|_{B_p}=\gamma_p\mathbf 1_{B_p}$ and $s^{\mathrm{br}}_b|_{F_b}=\alpha_b\mathbf 1_{F_b}$. Item 1: $K_{N_p}=\emptyset$, so [[S4252]](1), second bullet, applies. Item 2: on $F_b$, $t=u+y_p\tau_p$ with $u=\gamma_px_p+\alpha_bx_b$; two points with distinct $\tau_p$ give $-v_\varpi(y_p),-v_\varpi(u)\le2$ by $s(2)=2$. If $N_p\ne\emptyset$: either item 1 applies, or $\gamma_px_p+\tau_{p,0}y_p=t|_{N_p}\in R$; both give $-v_\varpi(x_p)\le2$, then $-v_\varpi(x_b)\le2$. Item 3: subtract the two constant values. Item 4: $t$ is supported on $\bigsqcup_pB_p$; split $t\mathbf 1_{B_p}=\beta_p\mathbf 1_{B_p}+\sum_c(g_c-\beta_p)\mathbf 1_{F_c}+\text{residual}$ and regroup along edges. The residual vanishes on $V_{\mathrm{cc}}$. $E_c$ has values in $\{0,\pm1\}$ and $\{0,1\}$ on the two hyperplane cosets of the flat $S_c$, so it is $0$ or a unit multiple of one stabilizer state ([[S0921]], route 16 Lemma 2.1).

## Evidence

- `attacks/round30-structure/23-cell-01-rank.md` Definition 2.3a and Theorem 2.3.
- `attacks/round36-referee/referee-N64.md`: the counterexamples, and route Theorem 2.3 correct except the parenthetical.

## History

- 2026-10-31 created in round 36 by agent Y9 as the successor of S2126.
- 2026-10-31 Created by Y9 as the successor of S2126. attacks/round36-referee/Y9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N116.md`): Correct. In the S2200 setting $N_p$, $F_b$ are genuine cells; items 1-3 are two-point Cramer; identity of item 4 verified cell by cell; $E_c$ is at most one state in each of four cases. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
