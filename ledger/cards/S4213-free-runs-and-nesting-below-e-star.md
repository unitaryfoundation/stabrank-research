---
id: S4213
aliases: [S4213]
kind: proposition
title: two mechanisms of depth below the minimal depth e*: free runs are bounded by the lattice gap of the class, nesting adds extra dependences
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0160, S0161, S0164, S4212, S4214]
assumes: []
concludes: []
related: [S0173, S0162, S0103, S0107]
proofs: [attacks/round25-exchange/04-F2-dependence.md, attacks/round36-referee/referee-N62.md]
referees: [attacks/round36-referee/referee-N112.md]
superseded_by:
tags: [exact, 2-adic, smith, barrier, successor, round36]
lean:
statement_sha: 55f94ffd933a2fce
---

## Statement

Let $g\in R^H$ be a minimal-depth solution of the off-$U$ system, $Eg=\varpi^{e^\ast}\mathbf 1_{\Lambda\setminus U}$ with $e^\ast\ge1$, with classes $J_j$, $W_j$ and carries $c_j$ ([[S0164]]) restricted to $X$. Let $K$ be the multiplicity off $U$, $\mu_{W_j}(y)$ the number of pieces of $W_j$ through $y$, and $a_{\max}(E_{W_j})$ the largest Smith exponent over $R$ of the column sub-matrix $E_{W_j}$.

(1) If $j\ge0$, $r\ge0$, $j+r\le e^\ast-1$ and the levels $j+1,\dots,j+r$ are free ($J_{j+1}=\dots=J_{j+r}=\emptyset$), then $j+1+r\le a_{\max}(E_{W_j})\le\min_Y\sum_{y\in Y}\log_2\mu_{W_j}(y)\le|W_j|\log_2K$ over row bases $Y$ of $E_{W_j}$. In particular $e^\ast\le|W_{e^\ast-1}|\log_2K$, and if $J_1=\dots=J_{e^\ast-1}=\emptyset$ then $h(J_0)\ge e^\ast$.

(2) For $1\le j\le e^\ast$: $c_{j-1}\notin\Gamma_0$. For $1\le j\le e^\ast-1$: $\bar c_{j-1}=\sum_{h\in J_j}\mathbf 1_{A_h\setminus U}$ over $\mathbb F_2$, and if $J_j\ne\emptyset$ then $\{c_{j-1}\}\cup J_j$ is an extra $\mathbb F_2$-dependence of the matrix $[c_{j-1}\,|\,E]$ ([[S0160]]). The number of nonempty classes among the levels $0,\dots,e^\ast-1$ is at least $e^\ast$ divided by one plus the longest free run among those levels.

## Description

Successor of [[S0173]], refuted in round 36 (`attacks/round36-referee/referee-N62.md`). Free runs and classes are now restricted to levels below $e^\ast$.

What was wrong. S0173 put no upper range on levels or classes.

- (1) failed for free levels at or above $e^\ast$. At $n=2$, $k=1$, $T=1$, $s_1=\mathbf 1$, $s_2=(-1)^{x_1+x_2}$, $U=\emptyset$: $e^\ast=2$, $g=(i,-i)$, $a_{\max}=2$, $J_1=J_2=\emptyset$, and $j=0$, $r=2$ claims $3\le2$.
- (2) failed at $j=e^\ast$. At $n=3$, $k=1$, $T=0$, $A=\{x_3=0\}$, $s_1=\mathbf 1_A$, $s_2=(-1)^{x_1+x_2}\mathbf 1_A$, $s_3=\mathbf 1_{\{001,101\}}$, $s_4=\delta_{101}$: $e^\ast=2$, $J_2=\{3\}$, $c_1=\mathbf 1_{\{100,010\}}$, and truly $\bar c_1=\bar t_X+\sum_{J_2}\mathbf 1_{A_h\setminus U}$.

What changed. The ranges above; $a_{\max}(E_{W_j})$ and the augmented matrix are defined in the Statement; $e^\ast\ge1$ is explicit; [[S4214]] is listed, since extraness of $J_0$ places the unit entry below.

Proof. (1) Since $j+r+1\le e^\ast$ and $W_{j+r}=W_j$, splitting $Eg=\varpi^{e^\ast}t_X$ gives $E_{W_j}g|_{W_j}\in\varpi^{j+1+r}R^X$. Write $E_{W_j}=P\,\mathrm{diag}(\varpi^{a_i},0)\,Q$ and $w=Qg|_{W_j}$. As $J_0\ne\emptyset$, $w$ has a unit coordinate. If all unit coordinates sat at kernel positions, $\mathbf 1_{J_0}$ would reduce from $\ker E_{W_j}\subseteq\ker E$, against [[S4214]]. So some unit coordinate has $a_i\ge j+1+r$. The minor bounds are as in [[S0161]]: $\sum a_i\le v(\det)\le\sum_{y\in Y}\log_2\mu_{W_j}(y)$ by Hadamard on a nonsingular basis minor. For the first "in particular", take $j$ the last nonempty level below $e^\ast$. For the second, $u_{J_0}|_X=\varpi^{e^\ast}c_{e^\ast-1}$ with $c_{e^\ast-1}\in L_X$.

(2) If $c_{j-1}=Eg'$, then $\varpi^{e^\ast-j}t_X\in\Gamma_0$, against minimality. The shadow is [[S4212]](1) on $X$, valid because $c_j\in R^X$ for $j\le e^\ast-1$. A kernel vector of $[c_{j-1}\,|\,E]$ with unit first entry would put $c_{j-1}$ in $\Gamma_0$. The count is pigeonhole: the levels below $e^\ast$ split into nonempty levels, each followed by its free run, and $J_0\ne\emptyset$.

Every bound of the form $\sum a_i\le v(\det)\le\sum\log_2\mu$ is linear in the number of pieces, so Smith patterns cannot distinguish cheap from expensive decompositions; the only superlinear input is the closure cost of $U$ ([[S0054]]).

## Evidence

- `attacks/round25-exchange/04-F2-dependence.md`, Prop 4.1.
- `attacks/round36-referee/referee-N62.md`, note on S0173: counterexamples, unit-entry repair, the range.

## History

- 2026-10-31 created in round 36 by agent Y5 as the successor of S0173.
- 2026-10-31 Successor of S0173: levels and classes restricted below $e^\ast$; $a_{\max}(E_W)$ defined in the Statement; attacks/round36-referee/Y5-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N112.md`): Correct. $j+r\le e^*-1$ gives divisibility by $\varpi^{j+1+r}$; extraness (S4214) puts a unit at a non-kernel Smith position; Hadamard on a nonsingular minor; (2) checked in range; the old counterexamples leave the range. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
