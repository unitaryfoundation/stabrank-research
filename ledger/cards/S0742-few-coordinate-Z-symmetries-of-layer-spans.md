---
id: S0742
aliases: [S0742]
kind: proposition
title: a rank-attaining span of 1_{Lambda_k} is Z_i-invariant for at most k chi^(1/k) coordinates i
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0041, S0100, S0101, S4221]
related: [S0210, S0211, S0405, S0406, S0400]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [Dicke, exchange, Pauli, split-tree, slices]
statement_sha: 0d26bc78b6c5cd90
---

## Statement

Let $V$ be a rank-attaining stabilizer span of $\mathbf 1_{\Lambda_k}\subseteq\mathbb F_2^n$ ($\dim V=\chi(D^n_k)$), and let $I\subseteq[n]$, $|I|=j$, with $Z_iV=V$ for all $i\in I$. Then
$$\chi(D^n_k)=\sum_{i=0}^{k}\binom ji\,\chi(D^{n-j}_{k-i})\ \ge\ \binom jk,\qquad\text{hence}\qquad j\le k\,\chi(D^n_k)^{1/k},$$
with the convention $\chi(D^{m}_{l})=0$ when $l>m$ or $l<0$, and $\chi(D^m_0)=1$. Moreover $e^{\min}(V,\mathbf 1_{\Lambda_k})\le\max_ce^{\min}(\Pi_cV,\mathbf 1_{\Lambda_k}|_{\{x_I=c\}})$, where $\Pi_c$ is restriction to the subcube $\{x_I=c\}$, $c\in\mathbb F_2^I$.

## Description

Route 07 of round 29, Prop 2.1: [[S0203]] (whole web, $P=Z_i$) iterated over commuting coordinate $Z$'s. The cells $\Pi_cV$ are rank-attaining spans of the restricted layers $\mathbf 1_{\Lambda_{k-|c|}}$ on $n-j$ qubits, and their dimensions add. The $\binom jk$ cells with $|c|=k$ carry $\delta_0$, of rank $1$. The depth clause holds because $\Pi_c$ maps stabilizer states of $V$ into $V$, so $L_S(\Pi_cV)\subseteq L_S(V)$. This quantifies [[S0406]] (no $Z$-only split tree). If $\chi(D^n_k)\le n^{2+\epsilon}$, at most $kn^{(2+\epsilon)/k}=o(n)$ coordinate splits are additive, so the free part of a split-tree recursion ([[S0405]]) is small. It extends the dichotomy [[S0210]] (one coordinate) to sets of coordinates.

## Evidence

`attacks/round29-depth/07-target-lever.md` §2, Proposition 2.1.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): added S0041, S0101 (depth clause) to `uses`.
- 2026-10-31 Edge S0203 re-pointed to S4221: the induction uses the rank equalities on spans, not the induced decompositions; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
