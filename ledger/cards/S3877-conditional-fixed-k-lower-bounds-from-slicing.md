---
id: S3877
aliases: [S3877]
kind: theorem
title: conditional fixed-k lower bounds from ambient-refined layer slicing
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0041, S0047, S3000, S3870, S3876]
related: [S3005, S0351, S0045, S0622, S0623]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md#thm-71, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N92.md]
superseded_by:
tags: [project-b, fixed-k, conditional]
statement_sha: 3e7e32edb3eba140
---

## Statement

Let $k\ge3$ be fixed, $\delta\in(0,1]$, $e_{\mathrm{sh}}=0$, $T_*=a_N-1+\lceil5k/2\rceil$, as in [[S3876]].

1. If some decomposition of $\mathbf 1_{\Lambda_k}$ with coefficients in $\mathbb Q(i)$ and at most $\chi(D^n_k)+B$ pieces satisfies $h_{\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}},T_*)\setminus U_{\le T_*}}(k)+h_{\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$, then $\chi(D^n_k)\ge\delta\binom nk/D_k(T_*)-B$. For $B=O(n^2)$ this is $\Omega_{k,\delta}((n/\log n)^k)$.
2. If a decomposition with $M=\chi(D^n_k)$ pieces and coefficients in $\mathbb Q(i)$ satisfies $|\mathcal J|\le CM^2$ and $h_{\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$ for a threshold $d_2^*=O(\log n)$ in [[S3876]], then $M=\Omega_{k,\delta,C}((n/\log n)^{k/2})$.

## Description

Successor of S3005(2). Both parts are conditional: their hypotheses are open, and no card proves them.

What was wrong. S3005(2) says part 1 "settles" S0351 at $k=3$. S0351 is $\chi(D^n_3)=\Omega(n^3)$, and part 1 gives $\Omega((n/\log n)^3)$, smaller by $(\log n)^3$. So the hypothesis of part 1 does not settle S0351. Under it the conclusions of S0045 at $k=5$ and of S0622 for that $k$ do follow, since $(n/\log n)^k\ge n^{2+\epsilon}$ for $k\ge3$; S0023 then needs [[S0623]]. These implications are read off in this paragraph and are not `concludes` edges, because the hypothesis is not a card. S3005's "Moreover" clause needs $d_2^*=O(\log n)$, which "fix $d_2^*\ge T_*+3$" does not give; part 2 assumes it. The choice $d_2^*=T_*+\lceil\log_2M\rceil+6$ qualifies, since $M\le\binom nk$.

Part 2 gives $\omega(n^2)$ at $k=5$ and $k=7$; at $k=3$ only $(n/\log n)^{3/2}$.

Proof. Part 1: apply [[S3000]](3) with the two loci as covers, so $\delta\binom nk\le|L|D_k(T_*)$, and $|L|\le\chi(D^n_k)+B$. For the rate: $T_*\le k\log_2n+O_k(1)$ and $D_k(d)\le(d+1)^k$. Part 2: in [[S3876]], $|L|\le M$ and $|\mathcal P|\le\binom M2$, so $\delta\binom nk\le O_C(M^2)\,D_k(\max(T_*,d_2^*))=O_{k,C}(M^2(\log n)^k)$.

## Evidence

W2-E-note section 8. Route 36 Theorem 7.1(2). R12, note on S3005.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3005(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N92.md`): Correct. Both parts follow from S3000(3) and S3876; the rates and $|\mathcal P|\le\binom M2$ check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
