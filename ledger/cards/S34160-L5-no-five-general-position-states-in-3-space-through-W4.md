---
id: S34160
aliases: [S34160]
kind: theorem
title: L5 - no 3-dim subspace of the 4-qubit odd sector containing W_4 holds five stabilizer states any three of which are linearly independent
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33865, S33867]
related: [S33868, S33866, S34161, S33869]
proofs: [attacks/round52-first-rungs/49-referee-41.md, attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/53-referee-S34160.md]
superseded_by:
tags: [W-state, product-class, structure, exact-values]
lean:
statement_sha: 6d7a8d5f9a771130
---

## Statement

Let $\mathcal O_4$ be the span of the odd-weight basis states of $4$ qubits and $W_4=\sum_{i=1}^4|e_i\rangle$. There is no $3$-dimensional subspace $V\subseteq\mathcal O_4$ with $W_4\in V$ that contains five stabilizer states $\lambda_1,\dots,\lambda_5$ any three of which are linearly independent.

## Description

Settles [[S33868]] negatively. Line 41 ([[S33867]]) reduced L5 to the open case: $V\cap\operatorname{span}\{|e_i\rangle\}=\mathbb CW_4$, at least three full-support states, w-pairs only of type (D2) of [[S33865]]. The proof treats that case in four steps.

1. Full stabilizer states with a given junk part $r\in\mu_4^{\bar E}$ have frames $\varepsilon\odot\omega_r$, where $\omega_r(l)=1/(r_l\prod r)$ and $\varepsilon$ is an even sign vector.
2. The junk image $J_V$ (dimension $2$) has the form $g\odot\operatorname{span}\{\mathbf 1_S,\mathbf 1_{S^c}\}$, and its phase vectors are the four $g\odot(\mathbf 1_S+\beta\mathbf 1_{S^c})$, $\beta\in\mu_4$. The reason: a similarity mapping three vertices of a square into a square fixes the centre. The case of two (D2) pairs is excluded directly.
3. In coordinates $(\beta,t)$, dependence of three states is collinearity. Each frame index $l$ gives a sheared picture in which the full states sit at $(\beta,\pm u_l\beta^{-m_l})$, with $m_l=|S^c|+[l\in S^c]$. The two possible non-full states sit at $\beta=0$ and at $\beta=\infty$.
4. In a picture with $m_l=2$ (horizontal lines) at most four full states fit, so a non-full state is needed. Its support (a flat through prescribed junk points) puts it at the origin or at the horizontal direction of some picture. Each case then forces a collinear triple, in the last sub-case via a Fourier obstruction to the affineness of the shear.

Consequence: $P_0(4,5)=P_0(4,6)=6$ ([[S34161]]).

## Evidence

`attacks/round52-first-rungs/49-referee-41.md`, Section 4.3 (Steps 0–4); the reduction to the open case is `attacks/round52-first-rungs/41-product-milestone.md`, Section 1.5 (Lemma 7), checked in 49, Section 4.1. Consistency check: line 41's calibration space (six states on a complete quadrilateral) has exactly the dependent triples the proof predicts.

## History

- 2026-11-22 created in round 52 (wave 4) by referee line 49 while refereeing line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/53-referee-S34160.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
