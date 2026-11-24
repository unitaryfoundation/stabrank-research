---
id: S39692
aliases: [S39692]
kind: theorem
title: one elimination step of any identity whose pieces land in stabilizer codes costs at least (1 - |Pf|^2/|f|^2) min |U'|/sigma_U'(f) at the target f - for delta_0 and pieces in proper graph-type codes this is 2(1 - |P delta_0|^2), attained by Sinha-Lovitz, list-adapted identities included
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S39483]
assumes: []
concludes: []
related: [S2301, S2303, S4465, S39481, S39482, S39690]
proofs: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [barrier, block-elimination, quadratic-uncertainty-principle, sparsity, NORM-BASED, round60]
lean:
statement_sha: 7725579c1bc239cf
---

## Statement

Let $P$ be an orthogonal projector on functions $\mathbb F_2^n\to\mathbb C$, $f\ne0$ with $u=(I-P)f\ne0$, and suppose $u=\sum_\alpha\lambda_\alpha M_\alpha f$ (finite sum) with $\lambda_\alpha\in\mathbb C$ and linear maps $M_\alpha$ whose ranges lie in stabilizer codes $\mathcal C'_\alpha$ (common $+1$ eigenspaces of abelian groups $G'_\alpha$ of Hermitian signed Paulis without $-I$). With $U'_\alpha=\{u_g:g=\theta X^{u_g}Z^{w_g}\in G'_\alpha\}$ and $\sigma_{U}(f)=\max_x|\mathrm{supp}f\cap(x+U)|$ as in S39483,
$$\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha f\|\Big)^2\ \ge\ \Big(1-\frac{\|Pf\|^2}{\|f\|^2}\Big)\Big(\min_\alpha\frac{|U'_\alpha|}{\sigma_{U'_\alpha}(f)}\Big)\|u\|^2 .$$
In particular, if every $\mathcal C'_\alpha$ contains a full-support phase state and has dimension at most $2^{n-1}$, then for $f=\delta_x$ the left side is at least $2(1-\|P\delta_x\|^2)\|u\|^2$.

## Description

Node-level extension of the sparse-target barrier S39483 from the Sinha-Lovitz identity to every identity that writes the residual as a combination of pieces with code-valued ranges: Pauli postselections of any groups, telescoping chains (S4465, ranges $Q_w$ with $U'=\{0,w\}$), syndrome projectors, Clifford corrections, bras followed by re-preparation of graph-type states. The identity only has to hold at $f$, so identities chosen after the list of survivors is known are covered. For the AND target $\delta_0$ the factor 2 is forced at the root for all of them; the S-L identity with a graph-type cluster group of size $2^h$ attains it ($\|P\delta_0\|^2=2^{-h}$, cost $2(1-2^{-h})$, S39481(b)).

Proof. $\|u\|^2=\langle f,(I-P)f\rangle=\sum_\alpha\lambda_\alpha\langle\Pi'_\alpha f,M_\alpha f\rangle$ with $\Pi'_\alpha$ the projector of $\mathcal C'_\alpha$, since $M_\alpha f\in\mathcal C'_\alpha$. Each term is at most $|\lambda_\alpha|\,\|\Pi'_\alpha f\|\,\|M_\alpha f\|$, and $\|\Pi'_\alpha f\|^2\le(\sigma_{U'_\alpha}(f)/|U'_\alpha|)\|f\|^2$ by S39483(a) applied to $G'_\alpha$ (the code is the eigenspace of the trivial character). So $\|u\|^2\le\max_\alpha(\sigma_{U'_\alpha}(f)/|U'_\alpha|)^{1/2}\|f\|\sum_\alpha|\lambda_\alpha|\|M_\alpha f\|$; square and use $\|u\|^2=\|f\|^2-\|Pf\|^2$. For the special case: a code containing a full-support phase has no nontrivial $Z$-type stabilizer, so $|U'_\alpha|=|G'_\alpha|=2^n/\dim\mathcal C'_\alpha\ge2$, and $\sigma_U(\delta_x)=1$ for every $U$.

Limits. One node only: for general pieces the supports of the children $M_\alpha f$ spread by $U'_\alpha$, so separation need not persist down a tree (S39483(d) iterates only for $Q_g$, whose spread is a factor 2). Pieces whose codes have $Z$-type stabilizers lose the factor $|G'_{\alpha,Z}|$; in the full-support or Clifford accounting (S4394(A), S2302) their outputs pay $2^{\rm codim}$, which plausibly restores it (SKETCH). Arguments that are not extent certificates (orthogonality, leverage) are not covered.

## Evidence

`attacks/round60-skeleton-uncertainty/09-referee-03.md` §3 F3 (referee 09 of line 03).

## History

- 2026-11-23 created in round 60 by referee 09 (refereeing line 03).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
