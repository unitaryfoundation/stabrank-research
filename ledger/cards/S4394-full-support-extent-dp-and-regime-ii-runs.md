---
id: S4394
aliases: [S4394]
kind: theorem
title: Full-support extent obeys the dynamic program B_DP, constant 4 unconditionally, and constant 2 sqrt(2) on Regime I/II elimination runs
status: refereed
priority: high
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S2300, S3421, S4270, S4271, S4391]
assumes: []
concludes: []
related: [S3443, S3442, S3420, S2383, S2523]
proofs: [attacks/round38-prove/P08-note.md]
referees: [attacks/round38-prove/referee-Q16.md]
superseded_by:
tags: [quadratic-uncertainty-principle, full-support-stabilizer-rank, extent, exponent-constant, round38, successor]
lean:
statement_sha: 15cc6aed998c3981
---

## Statement

Let $\Lambda_{\mathrm{fs}}$ and the support codimension $t(\cdot)$ be as in S4271, $\mathcal B_{\mathrm{DP}}$ as in S3421, $L_t=\log_2(2t)$.

**(A)** Let $|v\rangle=\sum_{j=1}^sc_j|\phi_j\rangle$ with $s\ge1$ and $\phi_j$ normalized stabilizer states, $t(\phi_j)\le t_0$. Then
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2\le2^{t_0}\mathcal B_{\mathrm{DP}}(s)\||v\rangle\|^2\le2^{t_0}\,2^{4\sqrt{sL_s}}\||v\rangle\|^2.$$
In particular, for $|v_g\rangle=\sum_xg(x)|x\rangle$ a combination of $s$ full-support stabilizer states, $\|g\|_\infty^2\le\Lambda_{\mathrm{fs}}(|v_g\rangle)^2\le2^{4\sqrt{sL_s}}\sum_x|g(x)|^2$.

**(B)** Clustering run: for stabilizer states $\phi_1,\dots,\phi_t$ and $2\le r\le t$, start from singletons with their one-dimensional codes; while no cluster has size $\ge r$ and two cluster codes have $\|P_aP_b\|_{\mathrm{op}}\ge(2t)^{-1}$, merge them by S2300(2). A run is *terminal* if it ends with all clusters of size $<r$, and otherwise *stops* at a cluster $I$ in a code $\mathcal C$. Put $r_t=\lceil\sqrt{t/(2L_t)}\rceil$. Define classes $\mathcal E_t$ of $t$-term lists of full-support states with coefficients: for $t\le8$ all lists; for $t\ge9$ a list is in $\mathcal E_t$ if some run with $r=r_t$ is terminal, or stops at $I$, $|I|=q$, in $\mathcal C$, such that for each $g\in H_{\mathcal C}$ every $\phi_\ell$, $\ell\notin I$, is in Regime I or II of S4270 for $g$, and the list of $Q_g|v\rangle$ given by S4270(2), padded to length $t-q$, is in $\mathcal E_{t-q}$. Every list in $\mathcal E_t$, $t\ge1$, has
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2\le2^{2\sqrt2\sqrt{tL_t}}\||v\rangle\|^2.$$

## Description

Successor of S3443. What was wrong with the root: clause (3) rests on a hypothesis no card defines ("terminal connected cluster of radius $r$ in the anti-commutation graph"), and S2523 gives a support-union bound on $\xi$, not a code dimension, so it cannot feed block elimination. Clause (1) is S3420 verbatim, with the Sinha-Lovitz constant misquoted as $6$ for $12$, and is sharpened by S4391.

What holds: all three constants of (3), without the tree hypothesis. They are exactly $2\sqrt{2\log_2\gamma}$ for $\gamma=4,3+2\sqrt2,2$, which is what adaptive $r$ yields. Constant $4$ is (A). Constant $4\sqrt{\log_2(1+\sqrt2)}=4.51$ follows from (A). Constant $2\sqrt2$ is (B). (A) also covers root clause (2), for every decomposition, and sharpens S3442's $4\sqrt2$ to $4$.

Reading in (B): "trajectory encounters only support-preserving transitions" is tree-wide at the stop sizes $r_t$, as referee N79 reads S2383. Other stop sizes, or a first-step-only hypothesis, are not covered.

Proof idea. (A): the induction of S4271 run at each node with $D+4b$ and clusters of size $q$, which is the recursion of $\mathcal B_{\mathrm{DP}}$ with terminal bound $(2t)^{2r-3}$; then S4391. (B): no codimension is lost, so $D+2b$, and the arithmetic of S4391 at $\gamma=2$.

## Evidence

`attacks/round38-prove/P08-note.md`, section S3443.

## History

- 2026-10-31 created in round 38 by agent P08 as the successor of S3443.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q16.md`): Correct. (F1)-(F4), block step (3), terminal step (4), Theorem A induction on every option of $\mathcal B_{\mathrm{DP}}$, and Theorem B all rederived. Ranges $s=1,2$, $q=t$, $g=I$, duplicates, $t\le8$ checked. Rests on new S4391,
- 2026-10-31 Created in round 38 as the successor of S3443: $\Lambda_{\mathrm{fs}}$ obeys $\mathcal B_{\mathrm{DP}}$, constant 4 always, $2\sqrt2$ on Regime I/II runs; see attacks/round38-prove/P08-report.md.
