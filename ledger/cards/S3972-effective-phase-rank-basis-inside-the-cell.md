---
id: S3972
aliases: [S3972]
kind: lemma
title: Effective phase-rank basis inside the cell with non-zero coefficients
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970]
assumes: []
concludes: []
related: [S3160, S3163]
proofs: [attacks/round35-repair/W2-J-note.md#sec-1]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [round35, Dicke, effective-rank, basis]
lean:
statement_sha: 4d57f715b2eadfc8
---

## Statement

In the setting of [[S3970]], there are a subset $I_F(T)\subseteq T$ with $|I_F(T)|=\rho_{\mathrm{eff}}(T,F)$ and non-zero coefficients $(\hat c_{T,l})_{l\in I_F(T)}\in(\mathbb C\setminus\{0\})^{I_F(T)}$ such that $\{\tau_l|_F\}_{l\in I_F(T)}$ is $\mathbb C$-linearly independent and
$$g_T^H(x)=\sum_{l\in I_F(T)}\hat c_{T,l}\,\tau_l(x)\qquad\forall x\in F.$$
If all $c_l\in\mathbb Q(i)$, then all $\hat c_{T,l}\in\mathbb Q(i)$.

## Description

Corrects the first bullet of [[S3160]](2), which put $I_F(T)$ inside $T_{\mathrm{red}}$. That inclusion is false: the minimiser in the definition of $\rho_{\mathrm{eff}}$ ranges over subsets of $T$. Referee R17's example: $k=2$, $n=3$, four pieces on the line $A=F=\{110,101\}$, $P_1=\{1,2\}$ global, $T_{\mathrm{red}}=\{3,4\}$, $g_T\equiv1+i$, so $\rho_{\mathrm{eff}}=1$ via $S=\{1\}$, while $g_T$ is a multiple of neither $\tau_3$ nor $\tau_4$.

The coefficients are in general not the $c_l$: they change when phases of $T$ are proportional on $F$. No dependent needs $I_F(T)\subseteq T_{\mathrm{red}}$. S3163 and S3980 need $I\subseteq T$ and $|I|=\rho_{\mathrm{eff}}$. A proof that needs the original coefficients uses $I=T_{\mathrm{red}}$ and [[S3971]](3) instead, at the cost of $|T_{\mathrm{red}}|$ in place of $\rho_{\mathrm{eff}}$.

Proof: a minimiser $S$, a basis of its span inside $S$; a zero coefficient would give a smaller minimiser.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 1. Counterexample to the root: `attacks/round35-repair/referee-R17.md`, S3160.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the existence claim of S3160(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Correct. Minimiser, basis inside it, zero-coefficient contradiction and Cramer over $\mathbb Q(i)$ all check; $\rho_{\mathrm{eff}}=0$ gives $I_F(T)=\emptyset$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
