---
id: S2261
aliases: [S2261]
kind: theorem
title: "strict log ceiling r(V, V^acell) <= 4 at mu = 6 and sharpened tensor-product enlargement up to mu_0 = 7"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0420, S0425, S0544, S0710, S1901, S1903, S1920, S2100, S2101, S2103, S2162, S2163, S4241]
assumes: []
concludes: []
related: [S0131, S0828, S1726, S1904, S1908, S2107, S2108, S2260, S2262, S2263]
proofs: [attacks/round30-structure/30-referee22-acell-pipeline.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [lattice, cells, affine-phase-cell, tensor, multiplicity, log-law, round30]
lean:
statement_sha: 1e4bc8595cb656db
---

## Statement

(i) Let $B=\{\tau_l\mathbf 1_{A_l}\}_{l=1}^M$ be a finite family of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$ with overlap multiplicity $\mu=\mu_B$. Then:
- On the affine-phase-cell closure $V^{\mathrm{acell}}$ ($\dim V^{\mathrm{acell}}\le\sum_{j=1}^\mu j2^j\binom Mj\le M^{3\mu}$ for $M\ge\mu\ge3$), for arbitrary $\mu_4$ phases:
  $$r(V,V^{\mathrm{acell}})\ \le\ 2\lfloor\log_2\mu\rfloor\ \le\ 2\log_2\mu\qquad\text{for all }\mu\le 6\quad(\text{specifically }\le 0,2,2,4,4,4\text{ for }\mu=1,2,3,4,5,6),$$
  and $r(V,V^{\mathrm{acell}})\le 6=2\lceil\log_2 7\rceil$ for $\mu=7$.
- On the ordinary cell closure $V^{\mathrm{cell}}$ ($\dim V^{\mathrm{cell}}\le\mu\sum_{j=1}^\mu\binom Mj\le M^{2\mu}$ for $M\ge\mu\ge3$), for arbitrary $\mu_4$ phases: $r(V,V^{\mathrm{cell}})\le 0,2,3,4,5$ for $\mu=1,2,3,4,5$ (so $r(V,V^{\mathrm{cell}})\le 2\log_2\mu$ for all $\mu\le 4$, including $\mu=3$ since $3<2\log_2 3\approx 3.170$, and $e(V,B^{\mathrm{cell}})\le 6$ at $\mu=5$); if all phase ratios in $B$ are real, $r(V,V^{\mathrm{cell}})\le 2\lfloor\log_2\mu\rfloor\le 4$ for all $\mu\le 6$ and $r(V,V^{\mathrm{cell}})\le 6$ for $\mu=7$.

(ii) Let $V=V_1\otimes\cdots\otimes V_k$ on disjoint qubit blocks where each $V_i$ ($\dim V_i=M_i$) has a stabilizer basis $B_i$ of multiplicity $\mu_i\le\mu_0$ ($\mu_0\ge 2$), and put $M=\dim V=\prod_{i=1}^k M_i$ and $\mu_B=\prod_{i=1}^k\mu_i$.
- **(Pure cell closure, $\dim V'\le M^{2\mu_0}$):** Taking $V'_i=V_i$ ($\mu_i\le 2$) and $V'_i=V_i^{\mathrm{cell}}$ ($\mu_i\ge 3$) gives $V'=\bigotimes_{i=1}^k V'_i$ with $\dim V'\le M^{2\mu_0}$ (independent of $n$ and $k$) and $r(V,V')\le 2\log_2\mu_B$ for all $\mu_0\le 4$ (or $\mu_0\le 6$ for real phases), $r(V,V')\le\frac{5}{\log_2 5}\log_2\mu_B\approx 2.1534\log_2\mu_B$ for $\mu_0=5$ (arbitrary $\mu_4$ phases), and $r(V,V')\le\frac{6}{\log_2 7}\log_2\mu_B\approx 2.1372\log_2\mu_B$ for $\mu_0=7$ (real phases).
- **(Affine-phase-cell closure, $\dim V'\le M^{3\mu_0}$):** Taking $V'_i=V_i$ ($\mu_i\le 2$), $V'_i=V_i^{\mathrm{cell}}$ ($\mu_i\in\{3,4\}$), and $V'_i=V_i^{\mathrm{acell}}$ ($\mu_i\ge 5$) gives $V'=\bigotimes_{i=1}^k V'_i$ with $\dim V'\le M^{3\mu_0}$ and achieves the **optimal tower constant $C_0=2$** ($r(V,V')\le 2\log_2\mu_B$) for **all $\mu_0\le 6$** with arbitrary $\mu_4$ phases, $r(V,V')\le\frac{6}{\log_2 7}\log_2\mu_B\approx 2.1372\log_2\mu_B$ at $\mu_0=7$, and $r(V,V')\le c_{\mathrm{acell}}(\mu_0)\log_2\mu_B$ for $\mu_0\ge 8$ where $c_{\mathrm{acell}}(\mu_0)=\max_{7\le\mu\le\mu_0}\frac{s_{\mathbb R}(\mu)}{\log_2\mu}\le\mu_0-\frac{2(\mu_0-2)}{\log_2\mu_0}<\frac12 c(\mu_0)$.

## Description

Closes the $\mu=6$ gap in [[S2103]] and [[S2163]] and sharpens the tensor-product log law [[S1903]] across all $\mu_0$. At $\mu=6$, the basis-level real Smith ceiling is $s_{\mathbb R}(6)=6>2\log_2 6\approx 5.170$. However, by the flat/non-flat splitting [[S2163]](2) ([[S2101]](ii)), every non-flat phase-cell has size $|T|\le\mu-1=5$ where $\epsilon_{T,a}^{\mathbb R}\le s_{\mathbb R}(5)=4$ ([[S0425]]), while every flat phase-cell is a real single-flat span $V_{T,a}^{\mathbb R}$ of dimension $\le 6$, which satisfies $a_{\max}(V_{T,a}^{\mathbb R})\le 4$ by [[S2162]](3)! Thus $r(V,V^{\mathrm{acell}})\le\max(4,4)=4=2\lfloor\log_2 6\rfloor<2\log_2 6$ at $\mu=6$. Similarly, at $\mu=5$ on $V^{\mathrm{cell}}$, non-flat cells have $|T|\le 4$ ($\epsilon_T\le s(4)=5$) and flat cells have $\dim V_T\le 5$ ($a_{\max}(V_T)\le 4$ by [[S2161]]), giving $r(V,V^{\mathrm{cell}})\le 5$. Composing factor-by-factor via [[S1901]] extends the optimal constant $C_0=2$ on tensor products to all $\mu_0\le 6$ on $V^{\mathrm{acell}}$ (at $\dim\le M^{3\mu_0}$) and all $\mu_0\le 4$ on $V^{\mathrm{cell}}$ (at $\dim\le M^{2\mu_0}$), and cuts [[S1903]]'s constant $c(\mu_0)=2\mu_0/\log_2\mu_0$ in half for every $\mu_0\ge 5$.

## Evidence

Proved in `attacks/round30-structure/30-referee22-acell-pipeline.md` Section 3 (Theorem 3.1).

## History

- 2026-10-14 created in round 30 by agent 4 (route 30).
- 2026-10-31 Uses the first display on flat cells at $\mu=5$ and $e(V,B^{\rm cell})\le6$, both kept in S4241; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
