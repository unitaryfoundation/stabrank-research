---
id: S0440
aliases: [S0440]
kind: proposition
title: profile of a totally deep exchange-stable web, corrected (relative test vector, flip may be absorbed by the target)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0101, S0240, S0141, S0142, S0144, S0150, S0151, S4180, S0442, S4210, S4221, S4224]
related: [S0153, S0181, S0381, S0057]
proofs: [attacks/round26-towers/05-referee-r25-03.md]
referees: [attacks/round36-referee/referee-N96.md]
superseded_by:
tags: [exact, 2-adic, exchange, barrier]
statement_sha: 4c803b4d506302bd
---

## Statement

Let $t^\ast=\sum_{l\in W}b_ls_l$ be a totally deep exchange-stable rank-attaining decomposition ([[S0150]]) of $t^\ast\in R^{2^n}$, $R=\mathbb Z[i]_{(1+i)}$, $\varpi=1+i$, of depth $e\ge1$, $m=|W|$, $m(x)=\min\{v(b_l):x\in A_l\}$. Then:
(1) $\mu_W\ge2$ on $\bigcup_WA_l$, and at every point of $\bigcup_WA_l$ the number of pieces attaining $m(x)$ is even;
(2) the deepest level $\{l:v(b_l)=-e\}$ is an even cover ($\sum\mathbf 1_{A_l}=0$ over $\mathbb F_2$), so $\rho_2(W)<m$;
(3) every nonsingular $m\times m$ minor $E[X,W]$ has $v(\det E[X,W])\ge e$, hence $e\le\sum_{x\in X}\log_2\mu_W(x)$ and $m\ge e/\log_2\max\mu_W$; and $\max\mu_W\ge3$ if $e>2$;
(4) $e=e^{\min}(V_W,t^\ast)$, and there is $\psi\in R^{2^n}$ with $\psi(t^\ast)\ne0$ and $\min_{s\in\Sigma(V_W)}v(\psi(s))\ge e+v(\psi(t^\ast))$; a unit-normalised $\psi$ ($\psi(\Sigma(V_W))\subseteq\varpi^eR$, $\psi(t^\ast)$ a unit) exists if and only if $t^\ast\notin\varpi L_{V_W}+\{x\in V_W:\varpi^{e-1}x\in L_S(V_W)\}$, and it need not exist (example: $t^\ast=\varpi\mathbf 1_{S}$, $S=\{x\in\mathbb F_2^5:x_1x_2+x_3x_4+x_5=1\}$, decomposed as $\frac\varpi2\mathbf 1-\frac\varpi2(-1)^{x_1x_2+x_3x_4+x_5}$, which is totally deep and exchange-stable of depth $1$);
(5) no sub-web $W'$ with $|W'|\ge2$ has $w_{W'}$ proportional to a stabilizer state, no sub-web satisfies [[S0143]](1)–(3), and every sub-web $W'$ invariant under a $Z$-type Pauli $P$ has $e(b|_{W'})=\max_\pm e^{\min}(\Pi_{\pm P}w_{W'})$;
(6) if $l,l'$ are the only pieces attaining $m(x_0)$ at $x_0$ and $m(x)$ at $x$, with $\rho=\overline{\tau_l}\tau_{l'}$ satisfying $\rho(x)\ne\rho(x_0)$ and excess $\delta(x_0)\ge3$ ([[S0441]]), then $\delta(x)\in\{1,2\}$ and either $v(t^\ast(x))=m(x)+\delta(x)$ (possible only if $m(x)\ge-2$) or some third piece through $x$ has valuation in $\{m(x)+1,\dots,m(x)+\delta(x)\}$; in particular a third piece through $x$ exists whenever $m(x)\le-3$.

## Description

Corrected successor of [[S0153]] (round 25 route 03, Cor 3.4), from the round-26 referee report on route 03. Items (1), (2), (3), (5) are those of S0153 unchanged. Item (4) of S0153 asserted the unit-normalised test vector, which referee 08 had already refuted in general (S0102/S0107(5)). It fails inside this class: the example in (4) is the multiple by $\varpi$ of a rank-2 "sieve pair" whose target $\mathbf 1_S$ has $e^{\min}=2$, because $S$ is not a symmetric difference of two flats (referee Lemma 3.1, Lemma 3.2). The relative certificate of [[S0240]] is what holds. Item (6) of S0153 omitted that a ratio flip can be absorbed by the integral target when $m(x)\ge-2$: in the same sieve pair, the flip at $\{q=1\}$ has no third piece. Route 02's [[S0381]] shows that these necessary conditions do not restrict worst-case depth beyond the lattice exponent $a_{\max}$ of the span.

## Evidence

`attacks/round26-towers/05-referee-r25-03.md` §3 (proofs, Lemmas 3.1–3.2, counterexamples), §13 (role of minimality); `scripts/r26_05_counterexamples.py` Part A (exhaustive check that $S$ is not a flat and not $A\triangle A'$ for distinct flats $A,A'$ of $\mathbb F_2^5$).

## History

- 2026-10-05 created in round 26 by route 05 (referee of round 25 route 03), superseding S0153.
- 2026-10-30 Edge S0103 re-pointed to S4180: item (3) already restricts to nonsingular minors; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N96.md`): Correct. Items (1)-(6) all re-derived by hand, including the $S_5$ example and the S0240 iff; (6) needs only the clauses of S0441 that stand. |
- 2026-10-31 Per attacks/round36-referee/referee-N96.md, item (5) of S0442 is invoked; S0152 and S0241 serve only section 13, and sealed S0053 concerns $\mathbf 1_{\Lambda_5}$ only.
- 2026-10-31 Edge S0143 re-pointed to S4210: item (5) uses clauses (1)-(3), unchanged; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Edges re-pointed: (5) uses the rank equalities and the $Z$-type bound, S4221; (6) uses only standing clauses, S4224; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
