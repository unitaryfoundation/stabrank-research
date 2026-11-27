---
id: S4017
aliases: [S4017]
kind: theorem
title: Deep 3-cell Phi_123 vanishing at zeros of the cell sum and dichotomy on hull subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4080]
assumes: []
concludes: []
related: [S3202, S2801, S3382, S4141]
proofs: [attacks/round35-repair/W2-L-note.md#s4017, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-31]
referees: [attacks/round36-referee/referee-N22.md]
superseded_by:
tags: [round35, deep-3-cell, phase-locking, degree-collapse, layer-cell-hull]
lean:
statement_sha: ae9157c4993a8e3d
---

## Statement

In the setting of [[S4010]], let $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$, $e_{l_1}\ge e_{l_2}\ge e_{l_3}$, and $x_0\in\Omega_T^\circ$. Then $e_1:=e_{l_1}=e_{l_2}>e_3:=e_{l_3}\ge1$. Put $\delta:=e_1-e_3$ and, on $A_T$,
$$\Phi_{123}:=\tilde q_{12}\oplus\mathbf 1_{\delta=1}\tilde\lambda_{13}\oplus\mathbf 1_{\delta\ge3}.$$
On $F_*(T)$ we have $\tilde\lambda_{12}\equiv\mathbf 1_{\delta=1}$, and $\Phi_{123}(y)=0$ at every $y\in F_*(T)$ with $g_T^H(y)=0$. Consequently, for every affine flat $F$ with $x_0\in F\subseteq F_*(T)$, exactly one of the following holds.

- **(A)** $\Phi_{123}|_F\not\equiv0$, and $\mathrm{supp}_F(\Phi_{123})\subseteq\mathrm{supp}_F(g_T^H)$ has at least $2^{\dim F-2}$ points.
- **(B)** $\Phi_{123}|_F\equiv0$. If $\delta=1$, then $\overline{\tau_{l_1}}\tau_{l_2}|_F=i(-1)^{\tilde\lambda_{13}}$, so $\overline{\tau_{l_1}}g_T^H|_F$ is a function of $(\tilde\lambda_{13},\tilde q_{13})|_F$, and every function of it has $\mathbb F_2$-degree at most $3$ on $F$. If $\delta\ge2$, then $\overline{\tau_{l_1}}\tau_{l_2}|_F$ is the constant $(-1)^{\mathbf 1_{\delta\ge3}}$.

## Description

Route 46 Theorem 3.1(1). The relation $\Phi_{123}=0$ at zeros is the reduction of the cell sum modulo $\varpi^3$; it needs only $g_T^H(y)=0$, so it holds on the punctures as well. Branch B at $\delta=1$ is the input of S3382(3).

What was wrong with S3202. Clause 1's first sentence claims $\Phi_{123}=0$ on $(F_*(T)\setminus U_{\le T_*})\setminus\Lambda_k$; a high puncture may hold a point with $\Phi_{123}=1$. Branch B at $\delta\ge2$ claims $P_T^{\ne0}\equiv1$: false (E1 of R19 with pieces $\frac14,\frac14,-\frac12(-1)^Q$, $e=(4,4,2)$, $g_T^H(e_1+e_3+e_4)=0$), and the claimed valuation $e_3+1$ of the pair sum is wrong at $\delta=2$. The exact formula for $P_T^{\ne0}|_F$ at $\delta=1$ is false (explicit example in R19). Set-up: $\overline{\tau_{l_1}}\tau_{l_2}=-i(-1)^{\tilde q_{12}}$ has no solution at $\delta\ge2$. The thresholds $k+3$, $k+2$ contradict the route and E1.

The hull is the in-layer hull with $C_T^H$ cells: all high pieces count as punctures, so no hypothesis on shallow pieces is needed.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4017.
- `attacks/round35-repair/referee-R19.md`, S3202.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3202 clauses 1 and 2.
- 2026-10-30 attacks/round36-referee/Z1-report.md: hierarchy, S4080(1); the vanishing of $\Phi_{123}$ is reduced directly mod $\varpi^3$ in the note.
- 2026-10-30 attacks/round36-referee/Z7-report.md: the W2-L note derives the parity from (0.1) and (F2) itself; its citation of S2784(2) is an aside.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N22.md`): Correct. Hierarchy, parity and the three mod $\varpi^3$ cases recomputed from (F1), (F2); $\Phi_{123}$ matches in each; (A) is RM distance, (B) follows from $\Phi_{123}|_F\equiv0$ and the lock. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
