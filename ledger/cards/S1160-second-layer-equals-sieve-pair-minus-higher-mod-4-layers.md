---
id: S1160
aliases: [S1160]
kind: lemma
title: 1_{Lambda_2} = sieve pair on the even-weight hyperplane minus sum_{j>=1} 1_{Lambda_{4j+2}}, so chi(D^n_2) and the rank of the correction differ by at most 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0041]
assumes: []
concludes: []
related: [S0371, S0726, S0110, S0125, S0030, S0328, S0182, S0403, S1120]
proofs: [attacks/round29-depth/26-second-layer-exact.md]
referees: [attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [Dicke, second-layer, sieve, exact, upper-bound]
lean:
statement_sha: d3c682b779034f5c
---

## Statement

Let $n\ge2$, $E=\{x\in\mathbb F_2^n:|x|\text{ even}\}$, $\sigma_2(x)=\sum_{i<j}x_ix_j$ and $R_n=\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+2}}$. Then
$$\mathbf 1_{\Lambda_2}\ =\ \tfrac12\big(\mathbf 1_E-(-1)^{\sigma_2}\mathbf 1_E\big)-R_n,$$
where the first term is $\mathbf 1_{\{|x|\equiv2\bmod4\}}$ and is a combination of two stabilizer states on the hyperplane $E$. Hence $|\chi(D^n_2)-\chi(R_n)|\le2$ (with $\chi(0)=0$). In particular $\chi(D^n_2)\le2$ for $n\le5$, $\chi(D^6_2)\le3$ and $\chi(D^7_2)\le2+\chi(W_7)=6$.

## Description

Proof: $\sigma_2(x)=\binom{|x|}2\bmod2$, and $\binom{2m}2\equiv m\pmod 2$. So on $E$, $\frac12(1-(-1)^{\sigma_2})$ is the indicator of $|x|\equiv2\bmod4$, i.e. of $\bigsqcup_{j\ge0}\Lambda_{4j+2}$. Since $\sigma_2$ is a quadratic form, $(-1)^{\sigma_2}\mathbf 1_E$ is a stabilizer state. With $Q=\{|x|\equiv2\bmod4\}$, the rank comparison follows from $R_n=\mathbf 1_Q-\mathbf 1_{\Lambda_2}$ and $\chi(\mathbf 1_Q)\le2$, in both directions ($\chi$ is scale-invariant). Small cases: $R_n=0$ for $n\le5$, $R_6=\delta_{1^6}$, and $R_7=\mathbf 1_{\Lambda_6}=X^{\otimes7}\mathbf 1_{\Lambda_1}$ has rank $\chi(W_7)=4$ ([[S0030]]).

Why it matters. This is the mechanism behind the small optimal decompositions. By the uniqueness in [[S0371]], the two-term decomposition at $(5,2)$ and the three-term one at $(6,2)$ are the unique optima, and $\chi(D^7_2)\le6$ ($\ge5$ by [[S0328]]). Every exponent $2$ in the witness spans of [[S0726]] is such a sieve pair (the pair of [[S0110]], [[S0125]]). For the 2-adic closure [[S1120]] the pair has depth $2$ on dimension $n-1$ and is credited only $2D_2(a_N+4)=O(\log^2n)$. So for large $n$ the whole difficulty of the second layer sits in the higher mod-$4$ layers $R_n$. The analogous sieve for $\mathbf 1_{|x|\equiv1\bmod4}$ is [[S0182]], [[S0403]].

## Evidence

- Route 26, `attacks/round29-depth/26-second-layer-exact.md` Proposition 3.2.
- Checked by route 28, `attacks/round29-depth/28-referee-26.md` §6. Exact check for $n\le12$: `uv run --with numpy python scripts/r29_28_sieve.py 12` gives no violations, with correction support sizes $0,0,0,0,1,7,28,84,211,473,990$.

## History

- 2026-10-10 created in round 29 by route 28 (referee of route 26) from route 26's uncarded Proposition 3.2. The proof is route 26's and was checked in the route 28 referee file. Coordinator: route 28 drafted this card, so decide whether it counts as refereed.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Minor. Identity, rank comparison and small cases all check by hand. The value $\chi(W_7)=4$ rests on S0030, which is only in `related`, not in `uses`. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
