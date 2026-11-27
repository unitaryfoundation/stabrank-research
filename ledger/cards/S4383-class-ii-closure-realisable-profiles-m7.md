---
id: S4383
aliases: [S4383]
kind: theorem
title: Corank-1 closure at M=7 for the three realisable Class II profiles
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2462, S3401, S3403]
assumes: []
concludes: []
related: [S3404, S3405, S4381, S3792, S2107]
proofs: [attacks/round38-prove/P07-note.md#sec-7]
referees: [attacks/round38-prove/referee-Q14.md]
superseded_by:
tags: [round38, single-flat, corank-1, M7, class-ii]
lean:
statement_sha: ac15d1fc0963bce7
---

## Statement

Let $V$ be the span of $7$ independent Clifford phases $\tau_1,\dots,\tau_7$ on a flat $A$, normalised as in S2462, with mod-2 fibre $K\ni0$ of rank $6$ and primitive nullvector $w_0$ of $N_K^{\mathbb R}$. If $(|(w_0)_l|)$, sorted, is $(1,1,1,1,1,2,3)$, $(1,1,1,1,2,2,2)$ or $(1,1,1,2,2,2,3)$, then $a_{\max}(V)\le6$.

## Description

What S3404 leaves open is the alternative $S(A)\subseteq\{0,\pm8,\pm8i\}$. This card closes it for the three listed profiles, which by S4381 are the only realisable ones among the nine of S3404, so the Class II corank-1 regime at $M=7$ is finished.

Proof: S3401 gives $\varpi^2c'\in R^7$. Reducing $\varpi^2t=\kappa\psi+\sum d_l\tau_l$ modulo $\varpi$ and $\varpi^2$, as in Lemma 9.1 of `attacks/round35-repair/W2-A-note.md` and reproved in the note, either $\varpi^6\alpha\in R$ or $\{S\ne0\}$ is an affine hyperplane $H$ with $S\in8\mu_4$ on $H$. In the second case the deficit count $\sum a_l(1-\mathrm{Re}\,h_l)=L^1-8$, with the imaginary parts cancelling, forces a heaviest term to carry the phase of $S$ at every point of $H$. So $S=\pm8\tau_{l}\mathbf 1_H$, a stabilizer state in $V$, and $\varpi^2t\in L_S(V)$.

## Evidence

- `attacks/round38-prove/P07-note.md`, section 7.

## History

- 2026-10-31 created in round 38 by agent P07.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q14.md`): Correct. S3401, S3403 give $\varpi^2c'\in R^7$ and $\varpi^{1+m}\alpha\in R$; mod $\varpi^2$ reduction makes $\{S\ne0\}$ a hyperplane; deficit count aligns a heaviest column, so $\psi$ is a stabilizer state in $V$. All steps chec
- 2026-10-31 attacks/round38-prove/P07-report.md: closes the alternative left open by S3404(3) on the three realisable Class II profiles.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
