---
id: S33342
aliases: [S33342]
kind: theorem
title: generic magic qubit times W_b - chi((|0>+t|1>) (x) W_b) = sigma(b) = subspace rank of C^2 (x) W_b for t outside Q(zeta_8); sigma subadditive, sigma(b) >= ceil(b/2)+1, at most 6e product terms
status: refereed
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S0335]
related: [S0380, S32892, S32893, S33341, S33344]
proofs: [attacks/round52-first-rungs/17-fresh-attack-R1.md]
referees: [attacks/round52-first-rungs/27-referee-17.md]
superseded_by:
tags: [W-state, magic-qubit, genericity, lower-bound]
lean:
statement_sha: bef232dae17e1d69
---

## Statement

Let $\sigma(b)$ be the least $r$ such that some $r$ stabilizer states on $1+b$ qubits span a space containing $|0\rangle\otimes W_b$ and $|1\rangle\otimes W_b$, and let $\theta_t=|0\rangle+t|1\rangle$. Then:
(a) $\chi(\theta_t\otimes W_b)\le\sigma(b)$ for all $t\in\mathbb C$, with equality for every $b$ whenever $t\notin\mathbb Q(\zeta_8)$. If a decomposition of $\theta_t\otimes W_b$ with fewer than $\sigma(b)$ terms exists, then $t\in\mathbb Q(\zeta_8)$ and the span of that decomposition meets $\mathbb C^2\otimes W_b$ only in $\mathbb C\,\theta_t\otimes W_b$.
(b) $\sigma$ is nondecreasing and subadditive, $\lambda_{\rm gen}=\lim_b\sigma(b)/b$ exists, and $\frac12\le\lambda_{\rm gen}\le1$.
(c) $\sigma(b)\ge\lceil b/2\rceil+1$.
(d) If $r=\lceil b/2\rceil+e$ stabilizer states span a space containing $\mathbb C^2\otimes W_b$, then for each stabilizer qubit state $y$ at most $e$ of them have the form $y\otimes w$, so at least $r-6e$ have Schmidt rank $2$ across the cut between the first qubit and the rest.

## Description

(a) is [[S0335]] for the two-dimensional space $\mathbb C^2\otimes W_b$, plus rationality: the parameters $\tau$ with $\theta_\tau\otimes W_b$ in a fixed stabilizer span form either a single point, which lies in $\mathbb Q(\zeta_8)$, or all of $\mathbb C$. (b) Restriction and the splitting $W_{b_1+b_2}=W_{b_1}\otimes|0\rangle+|0\rangle\otimes W_{b_2}$. (c) If $r=\chi(W_b)$ ([[S0030]]), [[S0316]] makes every term a $Z_L$-eigenvector (from $|0\rangle\otimes W_b$) and an $X_L$-eigenvector (from $|+\rangle\otimes W_b$), which is impossible. (d) Projecting onto $y$ kills exactly the $y^\perp$-aligned terms. One-qubit dichotomy: $\chi(\theta_t\otimes W_b)=\min(\sigma(b),\rho_t(b))$, with $\rho_t$ the least size of a rigid decomposition. The method never projects an unknown term, so it does not depend on the dimension of the terms. Relation to R1: [[S32892]] bounds $\gamma(3,b)$ by $\chi(\theta_2\otimes W_b)\le\sigma(b)$, so slope $>\frac12$ for $\theta_2$ needs $\lambda_{\rm gen}>\frac12$ ([[S33344]], reduction [[S33345]]). Possible overlap with route 13 of round 52, which line 17 did not read.

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Theorem 17.3 and Section 2.

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/27-referee-17.md (fixes listed there).
