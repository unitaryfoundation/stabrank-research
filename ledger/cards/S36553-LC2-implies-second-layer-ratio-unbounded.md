---
id: S36553
aliases: [S36553]
kind: theorem
title: LC2 (S36552) implies gamma(a,b) >= kappa (min(a,b) - E_kappa) for every kappa, hence gamma(m,m)/m -> infinity and chi(D^n_2)/n -> infinity (S35867)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S0030, S0320, S35821]
assumes: [S36552]
concludes: [S35867]
related: [S36550, S36551, S36374, S36171, S1125, S0338]
proofs: [attacks/round55-beyond-linear/03-superlinear-adversary.md]
referees: [attacks/round55-beyond-linear/07-referee-03.md]
superseded_by:
tags: [reduction, second-layer, W-state, rate, induction, round55]
lean:
statement_sha: 907cd7a66ce16dff
---

## Statement

Assume [[S36552]] (LC$_2$). For every $\kappa\ge1$, let $k=\lceil2\kappa\rceil+1$, let $p_1$ be such that $f_k(p)\ge4\kappa^2(p+1)$ for all $p\ge p_1$, and put $E_\kappa=4\kappa(p_1+1)$. Then $\gamma(a,b)=\chi(W_a\otimes W_b)\ge\kappa(\min(a,b)-E_\kappa)$ for all $a,b\ge1$. Hence $\gamma(m,m)/m\to\infty$ and $\chi(D^n_2)/n\to\infty$.

## Description

Proof (induction on $a+b$). If $\min(a,b)\le E_\kappa$ the bound is trivial. Otherwise take an optimal, hence linearly independent, decomposition $T$ with $K=\gamma(a,b)$; let $t$ be a term of maximal dimension and $B$ the block with $p=d^B_t$ largest.
- If a Hermitian Pauli with two $X$-ones in $B$ has $k$ terms in one eigenspace ($-Q$ for eigenvalue $-1$), the R5 move [[S35821]] gives $K\ge k+\gamma(a',b')$ with two coordinates of $B$ removed. As $\min$ drops by at most $2$ and $k\ge2\kappa$, induction closes.
- Otherwise LC$_2$ applies, since $W_a\otimes W_b$ vanishes where $|x_B|\ge2$, so $K\ge f_k(p)$. If $K<\kappa\min(a,b)$, block reach ($\sum_u(d^{B_2}_u+1)\ge b\lceil a/2\rceil$ and its mirror, via [[S0030]]; $p\ge d_t/2$) gives $p\ge\frac{ab}{4K}-\frac12>\frac{\max(a,b)}{4\kappa}-\frac12$. Then $p\ge p_1$, so $K\ge4\kappa^2(p+1)>\kappa\max(a,b)$, a contradiction.

Rate above one is needed in the block chosen by the maximal term, whichever it is; the potential $\kappa\min(a,b)$ absorbs moves in either block. The base case uses no exact values. Then $\chi(D^{2m}_2)\ge\gamma(m,m)$ ([[S0320]]), and monotonicity in $n$ covers odd $n$. Polynomial form (SKETCH, not part of the Statement): if $f_k(p)\ge c\,p^{1+\epsilon}k^{-A}$, the same induction with $\kappa=m^\eta$, for $\eta$ small in terms of $\epsilon$ and $A$, gives $\gamma(m,m)\ge m^{1+\eta}/2$, hence [[S1125]].

## Evidence

`attacks/round55-beyond-linear/03-superlinear-adversary.md`, Section 2, Proposition 2.1.

## History

- 2026-11-22 created in round 55 by line 03.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
