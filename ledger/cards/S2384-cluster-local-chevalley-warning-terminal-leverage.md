---
id: S2384
aliases: [S2384]
kind: theorem
title: Cluster-local Chevalley-Warning and terminal-cluster leverage bound for quadratic phases
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2381, S2300, S4271]
assumes: []
concludes: []
related: [S1482, S2160]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md]
referees: [attacks/round36-referee/referee-N79.md]
superseded_by:
tags: [qup2, chevalley-warning, code-clustering, leverage, quadratic-phases, round31]
statement_sha: 3cde4c8611494150
---

## Statement

Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a nonzero linear combination of $s$ quadratic phases on $\mathbb{F}_2^n$. Suppose $\{1, \dots, s\}$ is partitioned into clusters $I_1, \dots, I_h$ ($q_m = |I_m|$) contained in stabilizer codes $\mathcal{C}_1, \dots, \mathcal{C}_h$ whose projectors satisfy $\|P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}}\|_{\mathrm{op}} \le \eta$ for all $m \ne m'$, where $(h-1)\eta < 1$. For each cluster $I_m$, let $(d_m, \ell'_m, \Sigma_m)$ be the relation-group parameters of $\{\phi_i : i \in I_m\}$ (`writeup/qup2.tex` Eq. (2)), and define
$$M(I_m) := \min\!\left( 2^{2d_m + \ell'_m},\ \frac{4^{q_m} - 1}{3},\ \dim \mathcal{C}_m,\ \begin{cases} \frac{q_m}{1 - \Sigma_m} & \text{if } \Sigma_m < 1 \\ \infty & \text{otherwise} \end{cases} \right).$$
Then for every $x_0 \in \mathbb{F}_2^n$,
$$|g(x_0)|^2 \le \frac{1}{1 - (h-1)\eta} \left( \sum_{m=1}^h M(I_m) \right) \mathbb{E}_x |g(x)|^2, \qquad \Pr_{x \in \mathbb{F}_2^n}[g(x) \ne 0] \ge \frac{1 - (h-1)\eta}{\sum_{m=1}^h M(I_m)}.$$
In particular, if Sinha-Lovitz clustering at threshold $\eta = (2s)^{-1}$ terminates with all clusters of size $q_m \le r-1$, then
$$\|g\|_\infty^2 \le 2s \cdot 2^{3(r-2)} \|g\|_2^2 \quad (\text{and } \|g\|_\infty^2 \le 2s \cdot 2^{2(r-2)} \|g\|_2^2 \text{ if all phases are real}),$$
replacing the $(2s)^{2(r-2)}$ code-dimension factor on terminal clusters by $2^{3(r-2)}$ (resp. $2^{2(r-2)}$).

## Description

Synthesizes Sinha-Lovitz code clustering (Lemma 3.3) with the Chevalley-Warning fibre bound of `writeup/qup2.tex` (Theorem 2.1(ii) and Lemma 2.2). The containing codes $\mathcal{C}_m$ are used solely to certify $L^2$ near-orthogonality $|\langle g_m, g_{m'} \rangle| \le \eta \|g_m\|_2 \|g_{m'}\|_2$ between distinct cluster sums $g_m = \sum_{i \in I_m} c_i \phi_i$. Once $\sum_{m=1}^h \|g_m\|_2^2 \le (1 - (h-1)\eta)^{-1} \|g\|_2^2$ is established, each cluster sum $g_m$ is bounded at $x_0$ directly via the Chevalley-Warning fibre bound $2^{2d_m + \ell'_m} \le 2^{3(q_m - 1)}$ (or single-state elimination $(4^{q_m}-1)/3$) without expanding $g_m$ into the $\dim \mathcal{C}_m$-dimensional code basis. This completely eliminates the $\log_2(2s)$ factor in the exponent in the terminal-cluster case.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 3.1 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Minor. Near-orthogonality, Cauchy-Schwarz and terminal case verified. Two citation slips: sealed $q_m/(1-\Sigma_m)$ is proved in route 3.2, not 3.1; the $\dim\mathcal C_m$ bound needs any code, not S2381's merged code. |
- 2026-10-31 Per attacks/round36-referee/referee-N79.md, the In particular clause invokes S2300; the suggested pointer to writeup/qup2.tex is not part of this edit.
- 2026-10-31 Uses the bound $(4^q-1)/3$, clause 2 of S4271. attacks/round36-referee/Y11-report.md.
