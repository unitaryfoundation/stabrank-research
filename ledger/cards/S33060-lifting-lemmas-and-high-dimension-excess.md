---
id: S33060
aliases: [S33060]
kind: lemma
title: lifting lemmas - a stabilizer state of dimension d is 2 states of dimension d+1 or d+2; definition of ex_w(m) and the low-term count bound
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S32865, S32869, S33037, S33061]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, structure, stability, construction]
lean:
statement_sha: 7ecda2ea1e0bf47e
---

## Statement

Let $s$ be a stabilizer state on $m$ qubits with support of dimension $d$. (i) If $d<m$, $s$ is a combination of two stabilizer states with support of dimension $d+1$. (ii) If $d\le m-2$, $s$ is a combination of two stabilizer states with support of dimension $d+2$. Let $\mathrm{ex}_w(m)=\min\{|S|-\lceil m/2\rceil\}$ over sets $S$ of stabilizer states with $W_m\in\operatorname{span}S$ and every support of dimension $>w$. Then, for $m\ge w+2$, every set $S$ with $W_m\in\operatorname{span}S$ has at least $(\mathrm{ex}_w(m)-|S|+\lceil m/2\rceil)/(2^{\lceil(w+1)/2\rceil}-1)$ elements of support dimension $\le w$.

## Description

(i) $s=\Pi_{+X^a}s+\Pi_{-X^a}s$ for $a$ outside the direction space; both pieces live on $A\sqcup(A+a)$. (ii) After an affine change of coordinates $s=\delta_{00}\otimes s'$, and $\delta_{00}=\frac12(\mathbf 1+(-1)^{y_1y_2+y_1+y_2})$. Lifting every low term gives a decomposition without low terms, whence the count. (i) keeps $\sum2^{-\dim}$, (ii) keeps $\sum2^{-\dim/2}$. Both work in any stabilizer basis. The count bound turns "high-dimensional decompositions are expensive" ($\mathrm{ex}_w$ large) into "near-optimal decompositions have many low terms", the form W-stability needs.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Sections 1.1 and 1.4.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
