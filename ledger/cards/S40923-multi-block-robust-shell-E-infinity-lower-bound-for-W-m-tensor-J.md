---
id: S40923
aliases: [S40923]
kind: theorem
title: multi-block robust shell-E_infinity lower bound for chi^(g)(W_m^(x)J) and average-Schmidt-rank W_m^(x)J tensor Phi (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S33862, S39561, S40484, S40921]
assumes: []
concludes: []
related: [S40680, S40681, S40683, S40684, S40922, S40924]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
superseded_by:
tags: [W-state, W-tower, robust-rank, multi-block, average-schmidt-rank, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 50761efc84c1aeda
---

## Statement

Let $J\ge 1$ and $m\ge 16J$ be integers, $C_1,\dots,C_J$ pairwise disjoint blocks of $m$ qubits ($C=\bigsqcup_{r=1}^J C_r$), $R$ a disjoint finite qubit set, and $\Phi\ne 0$ a vector on $R$ with $g:=\chi(\Phi)\ge\max\big(4,\,J^2 m^{-\frac{J}{J+1}}\big)$.
- (a) Every decomposition $T$ of $W_m^{\otimes J}\otimes\Phi$ into stabilizer states on $C\cup R$ with average Schmidt rank $\bar S:=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{C|R}(t)\ge 1$ across $C\mid R$ (where $\mathrm{SR}_{C|R}(t):=\mathrm{rank}(\mathrm{Tr}_R(|t\rangle\langle t|))$; arbitrary entanglement across $C_1,\dots,C_J$ is allowed) satisfies
  $$|T|\ \ge\ 2^{-10}\,\bar S^{-\frac{3J}{3J+2}}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}.$$
- (b) For all integers $J\ge 1$, $m\ge 16J$, and $g\ge\max\big(4,\,J^2 m^{-\frac{J}{J+1}}\big)$ (in particular for all $1\le J\le m/16$ and all $g\ge m/2$), the $g$-robust stabilizer rank of $W_m^{\otimes J}$ ([[S33862]]) satisfies
  $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ 2^{-10}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}.$$

## Description

Multi-block generalization of the Robust Shell-$E_\infty$ Theorem ([[S40680]], recovered at $J=1$) whose fixed point $K=g$ rises from $m^2/\log_2(2m)$ to **$(Jm)^2/\log_2(2Jm)$**, enabling product and single-bipartite-cut $W$-towers to break through the $m^2$ wall ([[S40924]]).

Proof idea: after projecting onto $O_C^{(J)}=O_{C_1}\times\cdots\times O_{C_J}$ ($\dim J(m-1)$), the block filtration of [[S40683]] plus AM–GM gives $|P_t\cap\Lambda_1^{(J)}|\le\prod_{r=1}^J(d_{t,r}+1)\le(\frac{\dim P_t}{J}+1)^J$. Taking $D_{\max}:=\lfloor J(m(g/(4K))^{1/J}-1)\rfloor\le Jm-\frac34 m-J$ ensures $|P_t\cap\Lambda_1^{(J)}|\le\frac{m^J g}{4K}$ for thin terms while preserving room $w:=J(m-2)-D_0-\lceil\log_2(2K)\rceil\ge\frac58 m$ inside $\Gamma_{x_*}=\Gamma_{u_1}^{(1)}\times\cdots\times\Gamma_{u_J}^{(J)}$ ($\dim J(m-2)$). With $L=\lceil 4\bar S K/g\rceil$, the hypothesis $g\ge\max(4,J^2 m^{-\frac{J}{J+1}})$ guarantees $\Delta\ge\frac{Jm\,g^{1+1/J}}{23\bar S K^{1+1/J}}\gg J+4\log_2(2Jm)$, absorbing the codimension-$J$ Grassmann loss inside $O_C^{(J)}$ (while $D_0$ cancels identically!). Applying [[S40921]](c) (in (a)) or $g$-robust deletion (in (b)) with [[S39561]] and [[S40484]](b) gives $\bar S K\ge d^2/(32\log_2(2d))$, yielding $K^{3+2/J}\ge(Jm)^2 g^{2+2/J}/(16928\,\bar S^3\log_2(2Jm))$, contradicting $K<2^{-10}\cdots$ since $2^{30}>16928$. NORM-BASED via [[S40484]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
