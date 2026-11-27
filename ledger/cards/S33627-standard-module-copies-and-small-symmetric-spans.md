---
id: S33627
aliases: [S33627]
kind: lemma
title: every copy of the standard Sym(m)-module in functions on F_2^L x F_2^m is {gamma(x_L,|x|) sum_i c_i x_i : sum c_i = 0}; for m >= 9 a symmetric span of dimension <= 2m - 3 is its invariant part plus at most one such copy; S33343 is sharp at a = 1
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33620]
related: [S33343, S33628, S1664]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [symmetry, representation-theory, structure]
lean:
statement_sha: 6fb8846faf1c24f0
---

## Statement

Let $m\ge3$ and let $\mathrm{Sym}(m)$ permute the last $m$ coordinates of functions on $\mathbb F_2^L\times\mathbb F_2^m$. Every irreducible submodule isomorphic to $S^{(m-1,1)}$ equals $U_\gamma=\{x\mapsto\gamma(x_L,|x|)\sum_ic_ix_i:\ c\in\mathbb C^m,\ \sum_ic_i=0\}$ for some nonzero $\gamma:\mathbb F_2^L\times\{1,\dots,m-1\}\to\mathbb C$. If $m\ge9$, every invariant subspace $V$ with $\dim V\le2m-3$ is $V^{\mathrm{Sym}(m)}$ or $V^{\mathrm{Sym}(m)}\oplus U_\gamma$ for one $\gamma$. For $a=1$ the span of $\{|1\rangle\otimes|e_i\rangle\}_{i\le m}$ is of the second kind, contains $W_1\otimes W_m$ and has dimension $m$.

## Description

Each weight layer $1\le w\le m-1$ contains the standard module once (Young's rule), realised by $x\mapsto\langle c,x\rangle[|x|=w]$. Schur's lemma on the isotypic component $\mathbb C^{\mathbb F_2^L\times\{1..m-1\}}\otimes S^{(m-1,1)}$ gives the form $U_\gamma$. The other two-row shapes $(m-j,j)$, $j\ge2$, have dimension $\ge2m$ once $m\ge9$, and two standard copies already have dimension $2m-2$.

So a symmetric span of stabilizer states below $2m-2$ dimensions has terms $s=g_s(x_L,|x|)+\gamma(x_L,|x|)\langle c_s,x\rangle$ with one common $\gamma$. Each term is invariant exactly under the Young group of the level sets of $c_s$. The $a=1$ example shows the bound $\dim V\ge m$ of [[S33620]] (and S33343 with the $+1$) is sharp at $a=1$. At $a=3$ the natural spans have two copies; whether one copy can occur is [[S33628]].

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Lemma 33.8 and the paragraph after it.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
