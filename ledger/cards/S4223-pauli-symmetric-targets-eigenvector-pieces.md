---
id: S4223
aliases: [S4223]
kind: proposition
title: Pauli-symmetric targets - every piece of every rank-attaining decomposition is a P-eigenvector with the sign of the target, so every sub-web is trivially invariant
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0100, S0141, S0316]
assumes: []
concludes: []
related: [S0400, S4221, S0209, S0133, S0204]
proofs: [attacks/round26-towers/03-invariant-subwebs.md, attacks/round36-referee/referee-N90.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, projection, exchange, symmetry]
lean:
statement_sha: bf5fc6eae1ea1871
---

## Statement

Let $t\ne0$ and let $P\ne\pm I$ be a Hermitian Pauli with $Pt=\epsilon t$. Then every piece $s_l$ of every rank-attaining decomposition $t=\sum_{l\le M}b_ls_l$, $M=\chi(t)$, satisfies $Ps_l=\epsilon s_l$. Consequently every sub-web $W$ has $PV_W=V_W$, $\Pi_{\epsilon P}w_W=w_W$ and $\Pi_{-\epsilon P}w_W=0$. So, with $e_{[M]\setminus W}$ the depth of $b|_{[M]\setminus W}$ and the conventions $e_\emptyset=0$, $e^{\min}(0)=0$, the projection bound $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(\Pi_{+P}w_W),e^{\min}(\Pi_{-P}w_W))$ for $(W,P)$ reads $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(w_W))$, and at $W=[M]$ it reads $e^{\min}(t)\le e^{\min}(t)$.

## Description

Corrected form of [[S0400]], route 03 of round 26, Prop 1.1 and Cor 1.2. The eigenvector clause is unchanged, and it is the only clause any user needs.

What was wrong. S0400 said the bound reads $e^{\min}(t)\le e^{\min}(t)$ for every sub-web $W$. That holds only at $W=[M]$. In `attacks/round36-referee/referee-N90.md`: $n=3$, $t=\mathbf 1_{\{x_1x_2=0\}}\otimes\delta_0$, $P=Z_3$, $W=\{1\}$ in the depth-$2$ pair $t=\frac12s_1+\frac12s_2$; there $e^{\min}(t)=0$ and the bound reads $0\le2$. What changed: the last clause is given in both forms, and the bound for proper $W$ has no projection content, since it is the sub-web exchange of [[S0141]]. So this card does not depend on the projection theorem [[S4221]].

Proof. [[S0316]] gives $Ps_l=\pm s_l$: a piece not fixed by $P$ is an eigenvector of some $Q$ in its stabilizer group anticommuting with $P$, then $\Pi_{\epsilon P}\Pi_{-Q}t=\frac12t$ gives $\chi(t)\le\chi(\Pi_{-Q}t)$, while $\Pi_{-Q}$ kills that piece, so $\chi(\Pi_{-Q}t)\le M-1$. A piece with $Ps_l=-\epsilon s_l$ is killed by $\Pi_{\epsilon P}$, which fixes $t$. The rest is substitution; the depth of an empty or zero sum is $0$.

So the literal question [[S0209]] has answer "yes" for every rank-attaining decomposition of every target with a Pauli symmetry: $\mathbf 1_{\Lambda_k}$ ($0<k<n$, $P=Z^{\otimes n}$), the sieve target, $W_n$, everything supported in a proper flat. But the invariance is trivial and carries no projection information. Any useful form of S0209 must exclude it.

## Evidence

- `attacks/round26-towers/03-invariant-subwebs.md` section 1, Prop 1.1, Cor 1.2. Its Cor 1.2 repeats the failed last clause.
- `attacks/round36-referee/referee-N90.md`: section 2 and the S0400 note.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0400 (`attacks/round36-referee/Y6-report.md`). `uses` gains S0100 (N90) and S0141, loses S0203.
- 2026-10-31 Created as the corrected form of S0400: the eigenvector clauses are unchanged, the last clause is stated for proper $W$ and for $W=[M]$; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Eigenvector clause re-proved; the rest is substitution with the stated conventions, and at $W=[M]$ the bound is trivial. Proved without S0316's private files. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
