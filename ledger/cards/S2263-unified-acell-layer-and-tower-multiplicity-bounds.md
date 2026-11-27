---
id: S2263
aliases: [S2263]
kind: theorem
title: "unified affine-phase-cell Dicke layer multiplicity bound and sharpened tower multiplicity lower bound under S1906"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0004, S0041, S0100, S0620, S0710, S0820, S0821, S1620, S2110, S2162, S2163, S2260, S2261, S2262, S4196, S4240, S4241]
assumes: []
concludes: []
related: [S0023, S0622, S1724, S1726, S1906, S1907, S1908, S1922, S2105, S2106, S2144, S2145]
proofs: [attacks/round30-structure/30-referee22-acell-pipeline.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [Dicke, layer, multiplicity, affine-phase-cell, tower, integral-rank, round30]
lean:
statement_sha: d58bb589f6f8f425
---

## Statement

(1) Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^M b_ls_l$ on $n\ge k\ge 2$ qubits ($b_l\in\mathbb Q(i)$, $s_l=\tau_l\mathbf 1_{A_l}$ unit-entry stabilizer states, not necessarily independent), with deep web $W=\{l\in[M]:v_\varpi(b_l)<0\}$, integer cutoff $\mu\ge 0$, $H_\mu(W)=\{x\in\mathbb F_2^n:\#\{l\in W:x\in A_l\}>\mu\}$, $N=\binom nk$, and $a_N=\lceil\log_2 N\rceil$. Then:
- With $e=\bar e_{\mathrm{acell}}(\mu)\le s_{\mathbb R}(\mu)$ as in [[S2260]] ($\bar e_{\mathrm{acell}}(\mu)=0,2,2,4,4,6$ for $\mu=1,2,3,4,5,6$, or $\bar e_{\mathrm{acell}}(6)=4$ and $\bar e_{\mathrm{acell}}(7)=6$ when $|T|=\mu$ phase-cells satisfy $A_{T,a}\cap H_\mu(W)=\emptyset$, and $\bar e_{\mathrm{acell}}(7)\le 8$ unconditionally):
  $$\Big(\frac{n-k+1}{k\,(\log_2 n+\frac{e+5}2)}\Big)^k\ \le\ \frac{\binom nk}{D_k\big(a_N-1+\lceil\frac k2(e+3)\rceil\big)}\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{j=1}^\mu j2^j\binom{|W|}j.$$
- On the ordinary truncated cell closure $V_5^{\mathrm{cell}}(W)$ at $\mu=5$, whenever $|T|=5$ cells satisfy $A_T\cap H_5(W)=\emptyset$, the bound of [[S2104]] holds with $\bar e(5)=5<6=2\lceil\log_2 5\rceil$.

(2) Assume [[S1906]] with constant $c>0$, and let $t_{m,r}=\bigotimes_{j=1}^m\mathbf 1_{\{q_j=1\}}$ on $n=2rm$ qubits ($r\ge 2$). For any family $B$ of $|B|\le K$ stabilizer states with deep multiplicity $\le\mu$ off $K_0=|H_\mu(W)|$ points in a decomposition of $t_{m,r}$:
- For $e_1=\min(\bar e_{\mathrm{acell}}(\mu),\bar e(\mu))\le 2m$ (where $e_1\le 2\lfloor\log_2\mu\rfloor\le 4$ for $\mu\le 6$ and $e_1\le 6$ for $\mu=7$ when $K_0=0$, and $e_1\le s_{\mathbb R}(\mu)$ for all $\mu$):
  $$(cr)^{m-\lfloor e_1/2\rfloor}\ \le\ \chi_R(\varpi^{e_1}t_{m,r})\ \le\ K+K_0+\sum_{j=1}^\mu j2^j\binom Kj\ \le\ K_0+(\mu+1)(2K+1)^\mu.$$
- For $e_2=2\mu\le 2m$: $(cr)^{m-\mu}\le\chi_R(\varpi^{2\mu}t_{m,r})\le K+K_0+\sum_{j=1}^\mu 4^j\binom Kj\le K_0+(4K+1)^\mu$.
Both right-hand sides are independent of $r$ and $n$. Consequently, for fixed $m,K,K_0$ and all sufficiently large $r$, we have $\mu\ge m$ for all $m\ge 1$, and when $K_0=0$:
$$\mu_*(t_{2,r},K)\ \ge\ 4\quad(m=2),\qquad \mu_*(t_{3,r},K)\ \ge\ 7\quad(m=3),\qquad \mu_*(t_{4,r},K)\ \ge\ 8\quad(m=4).$$

## Description

Upgrades the layer multiplicity inequality [[S2104]] and the tower multiplicity lower bound [[S2110]](c) by feeding in [[S2260]], [[S2261]], and [[S2262]]. In (1), passing from $V_\mu^{\mathrm{cell}}(W)$ to $V_\mu^{\mathrm{acell}}(W)$ cuts the depth parameter $e$ inside $D_k(a_N-1+\lceil\frac k2(e+3)\rceil)$ from $s(\mu)$ to $s_{\mathbb R}(\mu)$ for all $\mu$ (saving $1$ level at $\mu=3$, $4$ levels at $\mu=5$, $5$ to $7$ levels at $\mu=6$, $6$ to $8$ levels at $\mu=7$, and a factor of $2$ asymptotically) while keeping the right-hand side completely $n$-free and preserving the $k>2\mu_0$ threshold of [[S2105]]/[[S2106]]. In (2), because [[S2261]](i) lowers $r(V,V^{\mathrm{acell}})$ at $\mu=6$ from $6$ to $4$ and [[S2162]]/[[S2163]] lowers $r(V,V^{\mathrm{acell}})$ at $\mu=7$ to $6$, any family of multiplicity $\mu\le 6$ has $e_1\le 4<6=2m$ at $m=3$ and any family of multiplicity $\mu\le 7$ has $e_1\le 6<8=2m$ at $m=4$; this sharpens [[S2110]](c)'s asymptotic tower multiplicity lower bounds under [[S1906]] from $\mu\ge 6$ to $\mu\ge 7$ at $m=3$ and from $\mu\ge 7$ to $\mu\ge 8$ at $m=4$, while [[S2262]](3) provides the exact $(4K+1)^\mu$ upper bound at $e_2=2\mu$ for all $\mu\ge 1$.

## Evidence

Proved in `attacks/round30-structure/30-referee22-acell-pipeline.md` Section 5 (Theorem 5.1).

## History

- 2026-10-14 created in round 30 by agent 4 (route 30).
- 2026-10-30 Cites only the form of the bound at $\mu=5$, unchanged in S4196. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Uses $V_5^{\rm cell}(W)$ and $\bar e$ away from $\mu=4$, where $\bar e_{\rm acell}(4)=4$ gives the minimum anyway; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
