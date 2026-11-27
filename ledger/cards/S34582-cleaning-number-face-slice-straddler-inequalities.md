---
id: S34582
aliases: [S34582]
kind: lemma
title: face-slice inequalities for the cleaning number - rho(mu) >= rho(mu-1) + mu - 2 - s(a) and rho(mu+1) <= |C| + s(a) + 1, s(a) the number of cleaners straddling coordinate a
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33564, S34342, S34343, S34580]
assumes: []
concludes: []
related: [S34345, S34583]
proofs: [attacks/round52-first-rungs/63-window-charge-rho.md]
referees: [attacks/round52-first-rungs/70-referee-63.md]
superseded_by:
tags: [restricted-class, junk, cleaning, recursion]
lean:
statement_sha: 342270f2c4c53691
---

## Statement

Let $\mathcal C$ be a family of stabilizer states, supported in the odd vectors of $\mathbb F_2^\mu$ and avoiding the units, whose span contains $\mathbf 1_{J_\mu}$ ($J_\mu$ = odd vectors of weight $\ge3$). For $a\in[\mu]$ let $s(a)$ be the number of $\tau\in\mathcal C$ whose support contains points with $y_a=0$ and with $y_a=1$. Then for every $a$: (a) $|\mathcal C|\ge\rho(\mu-1)+\mu-2-s(a)$, with $\rho$ as in [[S34342]]; (b) $\rho(\mu+1)\le|\mathcal C|+s(a)+1$.

## Description

(a) The face $y_a=0$ is a copy of the $(\mu-1)$-instance, needing $\rho(\mu-1)$ cleaners ([[S34343]](a)); on the slice $y_a=1$ the target is a full stabilizer state minus a point, and Lemma J ([[S33564]]) needs $\mu-2$ cleaners; only straddlers are counted twice. (b) Pull back along $y\mapsto y|_{[\mu]}+y_ue_a$ (merging a new coordinate $u$ into $a$), use $\mathbf 1_{J_{\mu+1}}=\mathbf 1_N\cdot(\mathbf 1_{J_\mu}\circ\pi)+\mathbf 1_F$ with $F=\{y_a=y_u=1\}$; non-straddlers stay one cleaner, straddlers split into two. Consequence: with $\Delta(\mu)=\rho(\mu)-\rho(\mu-1)$, an optimal family has $s(a)\ge\mu-2-\Delta(\mu)$ everywhere, so merges cannot sustain increments $\le2$; and $\Delta(\mu)\ge3$ whenever some optimal family has a coordinate with $\le\mu-5$ straddlers.

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/70-referee-63.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
