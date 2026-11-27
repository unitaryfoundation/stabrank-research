---
id: S41205
aliases: [S41205]
kind: theorem
title: multi-block MVPR(alpha) transfer lifts general entangled W-towers past m^2 up to m^(2alpha - delta) and growing Dicke to n^(alpha - delta) for all alpha > 4/3 (NORM-BASED in b)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S3796, S38018, S40447, S40923, S40927]
assumes: []
concludes: []
related: [S0023, S0622, S38297, S40926, S41080, S41082, S41204]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
superseded_by:
tags: [W-tower, Dicke, multi-block, entangled-terms, reduction, NORM-BASED, round62]
lean:
statement_sha: f8e6b00d823d89a2
---

## Statement

Suppose Conjecture `MVPR(\alpha)` ([[S40926]]) holds for some $\alpha>\frac43$ with constants $c>0$ and $C\ge 0$, and put $\beta_{\alpha,J}:=\frac{\alpha(J+1)}{\alpha(J+1)+J}\in(\frac{\alpha}{\alpha+1},\frac{2\alpha}{2\alpha+1}]$.
- (a) (Multi-block general-entangled step bound, non-NORM-BASED.) There exist $c_1=c_1(\alpha,c,C)\in(0,\frac12]$ and $m_1=m_1(\alpha,c,C)\ge 32$ such that for all integers $J\ge 1$, $m\ge\max(16J,m_1)$, and every nonzero vector $\Phi$ on a disjoint finite qubit set $R$ with $g:=\chi(\Phi)\ge\max(4,J^\alpha m^{-\frac{J}{J+1}})$,
  $$\chi\big(W_m^{\otimes J}\otimes\Phi\big)\ \ge\ c_1\,\left(\frac{(Jm)^\alpha}{(\log_2(2Jm))^C}\right)^{1-\beta_{\alpha,J}}\,g^{\beta_{\alpha,J}}.$$
- (b) (Single-step lift of [[S40447]] for $W_m^{\otimes 2J}$, NORM-BASED.) For every $\alpha\in(\frac43,3]$, there exists $C'=C'(\alpha,c,C)>0$ such that for all $m\ge 16$ and all integers $J$ with $4\log_2 m+70\le J\le m/16$,
  $$\chi\big(W_m^{\otimes 2J}\big)\ \ge\ (Jm)^{\frac{7\alpha}{3(\alpha+1)}}\,2^{-C'\sqrt{\log_2(2Jm)}},$$
  strictly beating [[S40447]]'s $(Jm)^{4/3}$ for every $\alpha>\frac43$ and reaching $(Jm)^{14/9-o(1)}$ ($m^{28/9-o(1)}$ at $J=\lfloor m/16\rfloor$) at $\alpha=2$.
- (c) (Iterated general-entangled $W$-towers shatter $m^2$ for ALL $\alpha>\frac43$, and growing-layer Dicke reaches $n^{\alpha-\delta}$, non-NORM-BASED.) For all $J\ge 1$, $m\ge\max(16J,m_1)$, and $t\ge 1$, whenever $\chi(W_m^{\otimes J})\ge\max(4,J^\alpha m^{-\frac{J}{J+1}})$,
  $$\chi\big(W_m^{\otimes(tJ)}\big)\ \ge\ c_1^{2\alpha+1}\,\left(\frac{(Jm)^\alpha}{(\log_2(2Jm))^C}\right)^{1-\beta_{\alpha,J}^{t-1}}\,\chi\big(W_m^{\otimes J}\big)^{\beta_{\alpha,J}^{t-1}}.$$
  Consequently, for every $\alpha>\frac43$, every $\theta\in(0,1]$, and every $\delta>0$, setting $t:=\max\!\left(1,\left\lceil 1+\frac{\ln(2\alpha\theta/\delta)}{\ln((7\alpha+6)/(7\alpha))}\right\rceil\right)$ and taking $J=\lfloor m^\theta\rfloor$ (when $\theta\in(0,1)$) or $J=\lfloor m/16\rfloor$ (when $\theta=1$), there exist $c_*(\alpha,c,C,\theta,\delta)>0$ and $m_0(\alpha,c,C,\theta,\delta)$ such that for all $m\ge m_0$,
  $$\chi\big(W_m^{\otimes(tJ)}\big)\ \ge\ c_*\,\frac{m^{\alpha(1+\theta)-\delta}}{(\log_2(2m))^C}$$
  (shattering $m^2$ for every $\alpha>\frac43$ at $\theta>\frac{2-\alpha}{\alpha}$, reaching $m^{2\alpha-\delta}/(\log m)^C=N^{\alpha-\delta}/(\log N)^C$ at $H=O_{\alpha,\delta}(m)$), and for growing-layer Dicke states $D^n_k$ with $k=t\lfloor\frac{1}{16}\lfloor\sqrt{16n/t}\rfloor\rfloor=\Theta_{\alpha,\delta}(\sqrt n)$, $\chi(D^n_k)\ge\Omega_{\alpha,c,C,\delta}(n^{\alpha-\delta})$. (Crossing total-qubit $N^2$ and settling [[S0023]] via [[S38018]] still requires $\alpha>2$.)

## Description

Multi-block counterpart of [[S40927]], combining the multi-block shell geometry of [[S40923]] with `MVPR(\alpha)` ([[S40926]]). Whereas single-block [[S40927]] lifts the fixed-layer exponent to $m^\alpha$, multi-block transfer lifts the general arbitrarily entangled $W$-tower fixed point from $m^\alpha$ to $(Jm)^\alpha=N^\alpha$ (total qubit count $N=Jm$), shattering $m^2$ for EVERY $\alpha>\frac43$ (without needing $\alpha>2$) and lifting growing-layer Dicke states $D^n_k$ at $k=\Theta(\sqrt n)$ from $n^{4/3-o(1)}$ ([[S40447]]) all the way to $n^{\alpha-\delta}$ (beating [[S2442]]'s $\Omega(n\log n)$ at $k=\sqrt n$ by $n^{\alpha-1-\delta}$). Note that $(Jm)^\alpha=N^\alpha$, so total-qubit $N^2$ and [[S0023]] via [[S38018]] still have exact threshold $\alpha>2$.

Because [[S40926]] is parameterized by $\alpha>\frac43$, `assumes`/`concludes` are left empty and [[S40926]] is linked in `related` (matching [[S40927]] and [[S40682]]). Clauses (a) and (c) are non-NORM-BASED reductions; clause (b) is NORM-BASED via [[S40447]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.5 (Theorem 1.6).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
