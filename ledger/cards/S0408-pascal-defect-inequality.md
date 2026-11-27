---
id: S0408
aliases: [S0408]
kind: proposition
title: Pascal defect inequality for Dicke ranks - two consecutive tight steps force chi(D^(n-1)_(k-1)) = chi(D^(n-2)_(k-2))
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0004, S0314]
related: [S0211, S0210, S0406]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round37-referee/referee-R09.md]
superseded_by:
tags: [exact, Dicke, upper-bound]
statement_sha: 980822d8408efaf7
---

## Statement

For $2\le k\le n-2$ put $\delta(n,k)=\chi(D^{n-1}_k)+\chi(D^{n-1}_{k-1})-\chi(D^n_k)$. Then $\delta(n,k)\ge0$ and
$$\delta(n,k)+\delta(n-1,k)\ \ge\ \chi(D^{n-1}_{k-1})-\chi(D^{n-2}_{k-2})\ \ge\ 0 .$$
In particular $\delta(n,k)=\delta(n-1,k)=0$ implies $\chi(D^{n-1}_{k-1})=\chi(D^{n-2}_{k-2})$.

## Description

Route 03 of round 26, Lemma 5.1 and Prop 5.2, a partial result on [[S0211]]. It comes from the two-qubit split $\mathbf 1_{\Lambda_k}=\mathbf 1_{\Lambda_k}\otimes\delta_{00}+\mathbf 1_{\Lambda_{k-1}}\otimes(\delta_{01}+\delta_{10})+\mathbf 1_{\Lambda_{k-2}}\otimes\delta_{11}$, in which the middle factor is a single stabilizer state, together with slice monotonicity [[S0314]]. So S0211 in the weak form "no two consecutive $n$ with $\chi(D^n_5)=\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$" would follow from $\chi(D^m_4)>\chi(D^{m-1}_3)$ for large $m$ (true if the layer constant $c^*_4$ is positive, which is far beyond the goal). By [[S0210]], $\delta(n,5)=0$ iff some rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ has $Z_i$-invariant span.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §5.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R09.md`): Minor. Lemma 5.1, the telescoped identity and S0314 are right. $\delta\ge0$ is asserted without proof (one-qubit split), and $\delta(n-1,k)$ at $k=n-2$ falls outside the declared range; read by formula it holds. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
