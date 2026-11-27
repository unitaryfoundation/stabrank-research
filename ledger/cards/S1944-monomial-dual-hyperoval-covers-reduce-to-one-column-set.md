---
id: S1944
aliases: [S1944]
kind: proposition
title: dual-hyperoval exact 2-covers of a monomial o-polynomial t^k - all columns are linear images of V_k = Im(s^k + s), so rho_2(V_k) <= rho_2(1_U) <= 1 + (q-1) rho_2(V_k)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S1940]
related: [S1725, S1721, S1942, S1943]
proofs: [attacks/round30-structure/17-exact-2-covers.md]
referees: [attacks/round36-referee/referee-N101.md]
superseded_by:
tags: [2-cover, dual-hyperoval, o-polynomial, shadow, integral-rank, round30]
statement_sha: 0d5c957a756b91f3
---

## Statement

Let $q=2^e$ and $f(t)=t^k$ an o-polynomial of $\mathbb F_q$ (i.e. $H=\{(1,t,t^k)\}\cup\{(0,1,0),(0,0,1)\}$ is a hyperoval of $\mathrm{PG}(2,q)$) with $\gcd(k-1,q-1)=1$. In the affine plane $\{(u_0,u_1,1)\}\cong\mathbb F_q^2=\mathbb F_2^{2e}$ the $q+1$ lines $\{u_0+tu_1+t^k=0\}$ ($t\in\mathbb F_q$) and $\{u_1=0\}$ form an exact 2-cover of a set $U$ with $K=q+1$ and complete cover graph, and with $V_k=\{s^k+s:s\in\mathbb F_q\}$,
$$U=\{u_1=0\}\ \sqcup\bigsqcup_{y\in\mathbb F_q^*}\big(y^{k/(k-1)}V_k\big)\times\{y\},\qquad \rho_2(\mathbf 1_{V_k})\le\rho_2(\mathbf 1_U)\le1+(q-1)\rho_2(\mathbf 1_{V_k}),$$
and $\chi_R(\mathbf 1_U)\le1+(q-1)\chi_R(\mathbf 1_{V_k})$, where $V_k$ is read as a subset of $\mathbb F_2^e$ through any $\mathbb F_2$-basis of $\mathbb F_q$.

## Description

The lines are the duals $P^\perp$ of the points $P\ne(0,0,1)$ of $H$ in the affine chart of $(0,0,1)^\perp$; each point lies on $0$ or $2$ of them since every line of $\mathrm{PG}(2,q)$ meets a hyperoval in $0$ or $2$ points, and no two are parallel since they meet $(0,0,1)^\perp$ in distinct points. The column $u_1=0$ lies in $U$ ($t^k=u_0$ has one root, plus the line $u_1=0$). For $u_1=y\ne0$, $t=y^{1/(k-1)}s$ turns $t^k+ty$ into $y^{k/(k-1)}(s^k+s)$; multiplication by a nonzero field element is $\mathbb F_2$-linear. Upper bound: sum over columns. Lower bound: restriction to the flat $u_1=1$. For $k=2$ and $k=2^i$ (regular, translation) $V_k$ is a hyperplane and $\pi(U)\le K-1$, the known linear case of [[S1725]]. For Segre ($k=6$, $e$ odd) $V_6$ is not a flat: $\rho_2(\mathbf 1_{V_6})=2,4$ at $e=3,5$ and $\ge5$ at $e=7$ (route file E1). So for monomial covers [[S1725]] follows from $\rho_2(\mathbf 1_{V_k})\le\mathrm{poly}(e)$; whether $\rho_2(\mathbf 1_{V_6})$ is polynomial in $e$ is open, and even a negative answer would only defeat the column bound, not refute [[S1725]].

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` D2, Proposition D4, E1; `scripts/r30_17_vset.py`, `scripts/r30_17_hyper.py` (o-polynomial and exactness checks).

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N101.md`): Correct. D2 and D4 prove exactness, completeness, the column formula via $t=y^{1/(k-1)}s$, and both $\rho_2$ bounds; the $\chi_R$ bound is the same column sum. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
