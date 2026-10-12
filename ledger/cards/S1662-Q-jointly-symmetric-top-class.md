---
id: S1662
aliases: [S1662]
kind: question
title: is there k >= 3 and theta < 1 - 2/k such that some rank-attaining decomposition of 1_{Lambda_k} has its negative pieces jointly Sym(Omega)-invariant with |[n] - Omega| <= theta log2 n
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S0164, S1663]
related: [S1668, S1670, S1671, S0622, S1160, S1661, S1647]
proofs: []
referees: []
superseded_by:
tags: [Dicke, symmetry, question, general-k]
statement_sha: 222ed9f4eeb62d80
---

## Statement

Are there an integer $k\ge3$ and $\theta<1-\frac2k$ such that for all large $n$ some rank-attaining decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le\chi(D^n_k)}b_ls_l$ has a set $\Omega\subseteq[n]$ with $|[n]\setminus\Omega|\le\theta\log_2n$ such that every $s_l$ with $v(b_l)<0$ is $\mathrm{Sym}(\Omega)$-invariant?

## Description

The correct form of round 30 route 03's target lemma: the form "the top class contains one piece of polynomial orbit" is useless ([[S1670]]), while joint symmetry of the top class caps the top span ([[S1668]]). A positive answer implies [[S0622]] and hence the goal ([[S1671]]), so this question is at least as hard as the goal and is a reformulation, not a lever: priority parked. Evidence for the shape: every optimal or record decomposition with $n\le8$ has a top class that is a jointly symmetric sieve pair on a block of size $\ge n-2$ (the shape of [[S1160]]); at $n=9,10$ the record top classes are jointly symmetric only on blocks of size $4$ and $5$ ([[S1661]]), but those are not known to be rank-attaining and the sizes are too small to tell. Against it: nothing forces termwise symmetry; symmetrising over $\mathrm{Sym}(\Omega)$ costs $v_\varpi(|\Omega|!)=2(|\Omega|-s_2(|\Omega|))$ in depth, and odd-order subgroups contain no transpositions (route file Section 5).

## Evidence

`attacks/round30-structure/03-symmetry-classes.md` Section 5.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 reviewed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md`): well-posed; the reduction to [[S0622]] ([[S1671]]) checked; route 02's piecewise question [[S1647]] added to related. Status stays stated, priority parked.
