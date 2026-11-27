---
id: S4212
aliases: [S4212]
kind: proposition
title: carry recursion for every t, carry shadows for integral t with the top carry apart; minimality is that every carry is rank-attaining in its class
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0060, S0141, S0164]
assumes: []
concludes: []
related: [S0165, S0057, S0107, S0203, S0200]
proofs: [attacks/round25-exchange/04-F2-dependence.md, attacks/round36-referee/referee-N62.md]
referees: [attacks/round36-referee/referee-N112.md]
superseded_by:
tags: [exact, 2-adic, minimality, exchange, successor, round36]
lean:
statement_sha: 1ddecc497539e708
---

## Statement

With the notation of [[S0164]] and $c_{-1}=0$:

(1) For every $t$ and $0\le j<e$: $\varpi c_j=c_{j-1}+\sum_{h\in J_j}g'_hs_h$ with units $g'_h=g_h/\varpi^j$. If moreover $t\in R^{2^n}$ (integral), then every $c_j$ lies in $R^{2^n}$, and over $\mathbb F_2$, for $0\le j<e$: $\bar c_{j-1}=\sum_{h\in J_j}\mathbf 1_{A_h}$; in particular $J_0$ is an $\mathbb F_2$-dependence on the whole cube and $\rho_2(\bar c_{j-1})\le|J_j|$ ([[S0060]]). This covers $c_{-1},\dots,c_{e-2}$. The top carry instead satisfies $c_{e-1}=t-\sum_{v(b_l)\ge0}b_ls_l$, hence $\bar c_{e-1}=\bar t+\sum_{h\in J_e}\mathbf 1_{A_h}$, where $J_e=\{l:v(b_l)=0\}$.

(2) For every $t$: if the decomposition is rank-attaining ($M=\chi(t)$) then $\chi(c_j)=|W_j|$ for every $0\le j<e$, equivalently $\chi(c_j)=\chi(c_{j-1})+|J_j|$ at every such level: each carry has the rank-attaining decomposition $W_j$ with coefficients $\varpi^{-(j+1)}g|_{W_j}$ of depth exactly $j+1$.

## Description

Successor of [[S0165]], refuted in round 36 (`attacks/round36-referee/referee-N62.md`). The labels (1) and (2) are kept, so citations of S0165(1) and S0165(2) carry over. Part (2) is unchanged. The recursion identity is unchanged.

What was wrong. Two defects in the "hence" of part (1).

- Integrality of $t$ was dropped. For $n=1$, $s_1=\delta_0$, $s_2=\delta_1$, $t=\frac12(s_1+s_2)$: $e=2$, $g=(i,i)$, $J_0=\{1,2\}$, and $\mathbf 1_{A_1}+\mathbf 1_{A_2}=\mathbf 1\ne0$.
- "Each carry" fails at the top carry, integral $t$ included. For $n=2$, $s_1=\mathbf 1$, $s_2=(-1)^{x_1+x_2}$, $t=\mathbf 1_{\{01,10\}}=\frac12s_1-\frac12s_2$: $e=2$, $J_1=J_2=\emptyset$, $c_1=t$, and the class after $c_1$ is empty while $\bar c_1\ne0$.

What changed. The shadow clauses carry $t\in R^{2^n}$ and the range $0\le j<e$. The top carry has its own identity, which [[S0175]] needs and which the old card did not state. Part (2) rests on [[S0141]], which states the sub-sum form; [[S0203]] was listed but its Statement is not what is invoked.

Proof. (1) Split $W_j=W_{j-1}\sqcup J_j$ in the definition of $c_j$. For integral $t$, $\sum_{W_j}g_ls_l=\varpi^et-\sum_{v(g_l)>j}g_ls_l\in\varpi^{j+1}R^{2^n}$ for $j<e$, so $c_j$ is integral. Reduce the recursion mod $\varpi$: every unit of $R$ is $1$ mod $\varpi$, so $s_h$ reduces to $\mathbf 1_{A_h}$. Top carry: $c_{e-1}=\sum_{v(b_l)<0}b_ls_l$; reduce, the pieces with $v(b_l)>0$ vanish. (2) $w_{W_j}=\varpi^{j+1-e}c_j$ is a nonzero multiple of $c_j$, and by [[S0141]] the sub-web $W_j$ with its coefficients is rank-attaining for its sum. The equivalence telescopes from $\chi(0)=0$. The depth is exactly $j+1$ since $J_0\ne\emptyset$.

Minimality in sub-sum form, applied to the valuation filtration. It converts the exchange question [[S0057]] into a statement about carries: a deep sub-web is replaceable iff some carry has rank below its class size.

## Evidence

- `attacks/round25-exchange/04-F2-dependence.md`, Prop 3.1, Prop 5.1.
- `attacks/round36-referee/referee-N62.md`, note on S0165: both counterexamples, attacks, repair.

## History

- 2026-10-31 created in round 36 by agent Y5 as the successor of S0165.
- 2026-10-31 Successor of S0165: shadows for integral $t$ below the top carry, top-carry identity added, part (2) kept; attacks/round36-referee/Y5-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N112.md`): Correct. Recursion by splitting $W_j$; integrality from $\varpi^et-\sum_{v(g_l)>j}g_ls_l\in\varpi^{j+1}R^{2^n}$; top-carry identity direct; (2) is S0141 plus scaling, telescoping from $\chi(0)=0$, $J_0\ne\emptyset$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
