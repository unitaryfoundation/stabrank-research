---
id: S4210
aliases: [S4210]
kind: proposition
title: generalised deep chains and Z-criterion sub-webs are absent from rank-attaining decompositions (tails of size at least 2, chains with their coefficients)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0055, S0140, S0142]
assumes: []
concludes: []
related: [S0143, S0057, S0056, S0141, S0208, S0203, S0204, S0383]
proofs: [attacks/round25-exchange/03-compression.md, attacks/round36-referee/referee-N61.md]
referees: [attacks/round36-referee/referee-N112.md]
superseded_by:
tags: [exact, 2-adic, exchange, barrier, successor, round36]
lean:
statement_sha: deccb66b2f071438
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be rank-attaining and $W$ a sub-web. If $\ell$ is an affine functional with $\{\ell=0\}\supseteq\mathrm{supp}\,w_W$, then none of the following occurs: (1) some $l\in W$ has $A_l\subseteq\{\ell=1\}$; (2) the restrictions $\{s_l|_{\{\ell=0\}}\}_{l\in W}$ are dependent; (3) $Z^\ell V_W=V_W$ with $\dim\Pi_{-Z^\ell}V_W>0$. Moreover, with no hypothesis on $\ell$: (4) no tail $W'$ of $W$ (under any ordering) with $|W'|\ge2$ has sum proportional to a stabilizer state. Consequently, for every $L\ge1$, no rank-attaining decomposition contains the $2L+1$ pieces of the deep chain of [[S0055]] as a sub-web with coefficients proportional to those of the chain, and the same holds for the chain replacing a piece $\tau\mathbf 1_{H_0}$ in a decoration, with coefficients proportional to those of the chain.

## Description

Successor of [[S0143]], refuted in round 36 (`attacks/round36-referee/referee-N61.md`). Clauses (1), (2), (3) are unchanged.

What was wrong. Sealed clause (4) read "$|W|\ge2$ and some tail of $W$ has sum proportional to a stabilizer state". Singletons are tails and are always stabilizer states up to scale. So the sealed text forbids every sub-web of size at least 2 whose sum lies in a hyperplane. Counterexample: on $\mathbb F_2^3$, $s_1=\mathbf 1_{\{000,100\}}$, $s_2=\delta_{010}$, $b=(1,1)$, $W=\{1,2\}$, $\ell=x_3$; the support of $t$ has 3 points, so $\chi(t)=2$, and the tail $\{2\}$ sums to $\delta_{010}$.

What changed. The tail has size at least 2, as in route 03 Cor 2.4. The hypothesis on $\ell$ is not needed for (4). "Consequently" now names the coefficients: the exclusion is of an exact coefficient vector, not of the piece family, and it needs $L\ge1$. The same pieces with other coefficients do occur in rank-attaining decompositions of perturbed targets ([[S0383]]).

Proof. (1), (2): [[S0142]](c), since $w_W=\sum_Wb_ls_l|_{\{\ell=0\}}$ forces $|W|\le\mathrm{rank}\{s_l|_{\{\ell=0\}}\}$. (3): $\Pi_{+Z^\ell}$ is restriction to $\{\ell=0\}$, and $\dim\Pi_+V_W=|W|-\dim\Pi_-V_W<|W|$ gives (2). (4): $W'$ is itself a sub-web, so [[S0142]](b) gives $|W'|\le1$. Consequence: the $2L+1\ge3$ pieces sum to a multiple of $\mathbf 1_{H_0}$ (route 10 Prop 10.7), respectively of $\tau\mathbf 1_{H_0}$, so (4) applies to the whole chain as its own tail.

## Evidence

- `attacks/round25-exchange/03-compression.md`, Prop 2.1, Cor 2.4.
- `attacks/round36-referee/referee-N61.md`, note on S0143: counterexample, attack, clauses that stand.
- `attacks/round24-k5/10-exact.md`, Prop 10.7 and its consequence 3: the chain and the decoration.

## History

- 2026-10-31 created in round 36 by agent Y5 as the successor of S0143.
- 2026-10-31 Successor of S0143: tails of size at least 2 in (4), chains with their coefficients at $L\ge1$; attacks/round36-referee/Y5-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N112.md`): Correct. (1)-(3) are S0142(c) on $\{\ell=0\}$; (4) is S0142(b) on $W'$; chain and decoration sum to a multiple of a stabilizer state with $2L+1\ge3$ pieces. $\ell\equiv1$ forces $W=\emptyset$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
