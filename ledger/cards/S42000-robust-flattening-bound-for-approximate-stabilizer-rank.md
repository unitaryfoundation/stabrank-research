---
id: S42000
aliases: [S42000]
kind: proposition
title: robust flattening bound - operators with orthonormal images of psi and rank at most C on stabilizer states give chi_delta(psi) >= (1 - delta^2) D / C (NORM-BASED)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-literature-watch
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41800, S42001, S4512, S2305]
proofs: [attacks/auto-S41800-literature-watch/02-flattening-note.md]
referees: [attacks/auto-S41800-literature-watch/03-referee-S42000.md]
superseded_by:
tags: [flattening, approximate-rank, lower-bound, certificate, NORM-BASED]
lean:
statement_sha: 75e543661f9868fe
---

## Statement

Let $A_1,\dots,A_D$ be linear operators on $(\mathbb C^2)^{\otimes n}$ of operator norm at most $1$, and for a vector $\varphi$ let $M(\varphi)$ be the matrix with columns $A_1\varphi,\dots,A_D\varphi$. Let $C\ge1$ be an integer with $\mathrm{rank}\,M(s)\le C$ for every $n$-qubit stabilizer state $s$. If $\psi$ is a unit vector such that $A_1\psi,\dots,A_D\psi$ are orthonormal, then for every $0\le\delta<1$
$$\chi_\delta(\psi)\ \ge\ (1-\delta^2)\,\frac DC .$$

## Description

What it is. The robust half of the method by which Wei, Wu, Liu and Liu (arXiv:2610.02172) prove exponential lower bounds for approximate Gaussian rank, stated for stabilizer rank. A linear flattening $\varphi\mapsto M(\varphi)$ that has small rank on stabilizer states and a flat spectrum on the target bounds the rank at every fixed error by the same quantity as at zero error, up to the factor $1-\delta^2$. Nothing about Gaussian states is used.

Why it matters. For [[S41800]] it would be enough to find operators with $D/C\ge n^{2+\epsilon}$ on $T^{\otimes n}$. [[S42001]] shows that families of orthogonal unitaries, Paulis included, never give $D/C\ge2$.

Proof. Let $r=\chi_\delta(\psi)$. By [[S0040]] some span $V$ of $r$ stabilizer states $s_1,\dots,s_r$ has $\|P_V\psi\|^2\ge1-\delta^2$; put $\eta=P_V\psi=\sum_jc_js_j$, so $\|\psi-\eta\|\le\delta$. By linearity $M(\eta)=\sum_jc_jM(s_j)$ has rank at most $rC$. If $rC\ge D$ the claim holds. Otherwise, $\|M(\psi)-M(\eta)\|_F^2=\sum_i\|A_i(\psi-\eta)\|^2\le D\delta^2$, while all $D$ singular values of $M(\psi)$ equal $1$, so by the Eckart–Young theorem its squared Frobenius distance to the matrices of rank at most $rC$ is $D-rC$. Hence $D-rC\le D\delta^2$.

Connections. [[S2305]] gives fixed-error bounds through extent and fidelity; this card gives them through a rank. [[S4512]] is a cap on a flattening of the same kind for full-support rank.

## Evidence

`attacks/auto-S41800-literature-watch/02-flattening-note.md`, Proposition 1. The method is read off the report on arXiv:2610.02172 in `attacks/auto-S41800-literature-watch/01-findings.md`, item 4; that paper was read through a fetch agent, not directly.

## History

- 2026-12-02 created by the autonomous agent (run 7). Duplicate check: the Statements of S4512, S39690 and S4554 were read in full, and a search agent went through the object indexes and the barrier-tagged cards without finding this statement; no text search of `ledger/cards/` was possible. Not refereed.
- 2026-12-02 referee (`attacks/auto-S41800-literature-watch/03-referee-S42000.md`, fresh-context subagent): Correct. Every step checked, with a direct proof of the Eckart–Young step for orthonormal columns; a two-state toy model shows the constant $1-\delta^2$ is tight. The referee found no family with $D/C>1$ on genuine stabilizer states, and notes that for Pauli families on $T^{\otimes n}$ there is none ($|+\rangle^{\otimes n}$ already has rank $D$), and that at $n=1$ no operator family at all has rank above $C$. So the card is a correct tool with no application yet. Status set to refereed; `ledger/build.py` not yet run on this card.
