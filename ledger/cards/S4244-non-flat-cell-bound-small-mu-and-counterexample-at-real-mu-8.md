---
id: S4244
aliases: [S4244]
kind: theorem
title: Non-flat cell bound L2 at mu <= 5 with mu_4 phases and mu <= 7 with real ratios, false at real mu = 8
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S2100, S2101]
assumes: []
concludes: []
related: [S2108, S1905, S1908, S2107, S2109, S2162, S4243]
proofs: [attacks/round30-structure/22-cell-closure.md, attacks/round36-referee/referee-N48.md]
referees: [attacks/round36-referee/referee-N115.md]
superseded_by:
tags: [cells, multiplicity, smith, exact-region, counterexample, successor]
lean:
statement_sha: a83e56e754da430c
---

## Statement

With the notation of [[S2100]], let $B$ be a stabilizer basis of $V\subseteq\mathbb Q(i)^{2^n}$ of multiplicity $\mu\ge1$ and $T$ a realised non-flat cell ($\emptyset\ne\Omega_T\subsetneq A_T$, so $|T|\le\mu-1$).

1. If $\mu\le5$, or if $\mu\le7$ and all ratios $\tau_l/\tau_{l'}$ on $\Omega_T$ are real, then $\epsilon_T(V)\le\epsilon_T\le2\lceil\log_2\mu\rceil$.
2. This fails at real $\mu=8$. On $\mathbb F_2^6$ let $\Omega=\{0,a,b,c,d,e,f\}$ with $a=000101$, $b=000011$, $c=111001$, $d=110110$, $e=101110$, $f=011110$, and let $B$ consist of $s_0=1$, $s_l=(-1)^{x_l}$ for $1\le l\le6$, and $\mathbf 1_{\{x\}}$ for the $57$ points $x\notin\Omega$. Then $B$ is a basis of multiplicity $8$ with real ratios, $T=\{0,\dots,6\}$ is a realised non-flat cell with $\Omega_T=\Omega$, and $\epsilon_T(V)\ge8>6=2\lceil\log_28\rceil$.

## Description

Successor of [[S2108]], refuted by referee N48. The conjecture (L2) said $\epsilon_T(V)\le2\lceil\log_2\mu\rceil$ for every $\mu$. Clause 1 is what stands, the known cases of the root's Description. Clause 2 is the counterexample. The relative exponent is untouched: in the example $r(V,V^{\rm cell})=0$, so [[S1908]] is not refuted. N48 also observes that the same construction with $u_l=\ell_l+2q_l$ makes (L2) at $\mu=6$ with $\mu_4$ phases equivalent to $s(5)\le6$, which route 25's rank-5 sets at $e=7$ would refute; that case is not stated here.

Consequence for [[S2109]]: its forward implication assumes [[S2108]], so it is vacuous. Its converse clause is unaffected.

Proof. (1) $\epsilon_T(V)\le\epsilon_T\le s(\rho_T)$ by [[S2100]](ii), and $\rho_T\le\mu-1$ by [[S2101]]. Then $s(1)=0$, $s(2)=2$, $s(3)\le3$, $s(4)=5$ against $2\lceil\log_2\mu\rceil=2,4,4,6$ for $\mu=2,3,4,5$. There is no non-flat cell at $\mu=1$. In the real case $s_{\mathbb R}(5)=4$, $s_{\mathbb R}(6)=6$ against $6$ at $\mu=6,7$.

(2) With $z=(1,1,1,3,3,5)$ each nonzero point of $\Omega$ has $z\cdot x=8$. Since $\sum_lz_l=14$, the combination $g=\frac1{16}(2s_0+\sum_lz_ls_l)$ equals $1$ at $0$ and $0$ at the other six points. Also $d+e+f-2c-3a-3b=-8e_6$ puts $e_6$ in the rational span of $a,\dots,f$. Then $a-e_6=e_4$, $b-e_6=e_5$, and $c,d,e,f$ give $e_1,e_2,e_3$. So the $6\times6$ matrix of $a,\dots,f$ is invertible and the $7\times7$ matrix $N_T$ is invertible. Hence the $64$ states form a basis. Each $x\notin\Omega$ lies in $8$ pieces and each $x\in\Omega$ in $7$, so $\mu=8$ and $\Omega_T=\Omega\subsetneq A_T=\mathbb F_2^6$. Finally $t=\mathbf 1_{\{0\}}\in L_V$ restricts on $\Omega$ to $g|_\Omega$, and invertibility forces the coefficient $\frac1{16}$ of $s_1$, so $\varpi^et|_\Omega\in\Lambda_T$ needs $e\ge8$.

## Evidence

- `attacks/round36-referee/referee-N48.md`, notes on S2108.
- `attacks/round30-structure/22-cell-closure.md`, Lemma 1.4, Corollary 1.7.

## History

- 2026-10-31 created in round 36 by agent Y8 as successor of S2108.
- 2026-10-31 Created as successor of S2108: small-$\mu$ cases plus the explicit real $\mu=8$ counterexample; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N115.md`): Correct. Clause 1 is value arithmetic on S2100(ii). Clause 2: every identity of the $n=6$ example recomputed; hypotheses met; $\epsilon_T(V)\ge8$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
