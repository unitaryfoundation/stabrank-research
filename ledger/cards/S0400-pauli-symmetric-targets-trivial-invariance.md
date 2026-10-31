---
id: S0400
aliases: [S0400]
kind: proposition
title: Pauli-symmetric targets - every sub-web is trivially invariant and S0203 gives nothing
status: refuted
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0203, S0316]
related: [S0209, S0133, S0204]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: []
superseded_by: S4223
tags: [exact, projection, exchange, symmetry]
statement_sha: cca91bf07a3b8d7e
---

## Statement

Let $t\ne0$ and let $P\ne\pm I$ be a Hermitian Pauli with $Pt=\epsilon t$. Then every piece $s_l$ of every rank-attaining decomposition $t=\sum_{l\le\chi(t)}b_ls_l$ satisfies $Ps_l=\epsilon s_l$. Consequently every sub-web $W$ has $PV_W=V_W$, $\Pi_{\epsilon P}w_W=w_W$ and $\Pi_{-\epsilon P}w_W=0$, and the bound of [[S0203]] for $(W,P)$ reads $e^{\min}(t)\le e^{\min}(t)$.

## Description

Route 03 of round 26, Prop 1.1 and Cor 1.2. [[S0316]] gives $Ps_l=\pm s_l$ (a piece not fixed by $P$ is an eigenvector of some $Q\in S_l$ anticommuting with $P$, and $\Pi_{-Q}$ would kill it while preserving the rank of $t$); a piece with $Ps_l=-\epsilon s_l$ is killed by $\Pi_{\epsilon P}$, which fixes $t$. So the literal question [[S0209]] has answer "yes" for every rank-attaining decomposition of every target with a Pauli symmetry: $\mathbf 1_{\Lambda_k}$ ($0<k<n$, $P=Z^{\otimes n}$), the sieve target, $W_n$, everything supported in a proper flat. But the invariance is trivial (a common signed stabilizer of all pieces) and carries no projection information. Any useful form of S0209 must exclude it.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §1, Prop 1.1, Cor 1.2.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N90.md`, under this card.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N90.md`): Wrong. Only the last clause fails. For $t=\mathbf 1_{\{x_1x_2=0\}}\otimes\delta_0$, $P=Z_3$, $W=\{1\}$ in the depth-2 pair, the S0203 bound reads $0\le2$, not $e^{\min}(t)\le e^{\min}(t)$. All eigenvector clauses stand. |
- 2026-10-31 Last clause false for proper $W$, bound reads $0\le2$: attacks/round36-referee/referee-N90.md. The eigenvector clauses stand in S4223; see attacks/round36-referee/Y6-report.md.
