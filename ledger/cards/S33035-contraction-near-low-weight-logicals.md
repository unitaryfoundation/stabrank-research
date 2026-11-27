---
id: S33035
aliases: [S33035]
kind: theorem
title: contraction trade-off - contracting m coordinates of R costs ceil(m/2) and charges 5/56 per term whose Schmidt rank drops; terms with >= 19 weight-one Z-logicals give slope above 1/2
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S0373, S32800, S32803, S33033]
related: [S32940, S32805, S33034]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: e2d15e4d65c43988
---

## Statement

Let $T$ be a decomposition of $\psi_{3,b}=W_3\otimes W_b$ into stabilizer states $s$ with $Z_Ls=-s$, $\Sigma\subsetneq R$ with $|\Sigma|=m$, $r$ a stabilizer state on $\Sigma$ with $\langle r|0^\Sigma\rangle\ne0$, and $\Lambda=\frac12(\mathbb 1-Z_{R\setminus\Sigma})\circ(\mathbb 1\otimes\langle r|_\Sigma)$. If $z$ terms have $\Lambda s=0$ and $n$ terms have $\Lambda s\ne0$ with reduced state of rank at most $2$ on $L$, then $|T|\ge\lceil\frac{b-m}2\rceil+z+\frac5{56}n$. Moreover, if every $s\in T$ has reduced state of rank $4$ on $L$ and at least $\ell\ge19$ coordinates $p\in R$ such that $Z_p$ commutes with the stabilizer group of the reduced range $V_s$ of $s$ on $R$ without acting on $V_s$ as a scalar, then $|T|\ge(\frac12+c_\ell)b-\frac12$ with $c_\ell=\frac{5(1-e^{-1})}{112}-\frac1{2(\ell-1)}>0$.

## Description

Theorem D, Lemma D1 and Corollary D2 of the route file (Section 2.3). $\Lambda$ maps the target to $\langle r|0^\Sigma\rangle\,W_3\otimes W_{b-m}$ and terms to $Z_L$-odd stabilizer states or zero without raising the Schmidt rank; [[S32800]] on the images gives the inequality. Lemma D1: if a nontrivial logical $Q$ of $V_s$ (in the sense of [[S33033]]) is supported in $\Sigma$ and $r$ is an eigenvector of $Q|_\Sigma$, then $\Lambda s$ is zero or has Schmidt rank at most $2$, because the logical acts on the contracted term as a nonscalar Pauli on $\mathcal O$. The slope statement takes $\Sigma$ random of density $\frac1{\ell-1}$ and $r=|0^\Sigma\rangle$. With single-qubit logicals of any type the same holds for $\ell\ge55$ ($r$ a random product of $|0\rangle,|+\rangle,|{+i}\rangle$). Contracting $m$ coordinates wins only if more than $5.6m$ terms drop: the "heavy overlap" condition of [[S32805]]'s route file made precise. $c_{19}\approx4\cdot10^{-4}$, $c_\infty\approx0.0282$.

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 2.3.

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
