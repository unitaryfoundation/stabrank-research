---
id: S37664
aliases: [S37664]
kind: proposition
title: limits of the cluster product descent - Lemma-P clusters have at most pi_u terms so the route stops at a sqrt(chi(Phi)), below n^2 at layer 3 for any UC threshold; MW(theta) at Phi = W_b is a second layer of exponent 1 + theta
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37381, S37384, S37661, S0030, S0004]
assumes: []
concludes: []
related: [S37662, S37663, S33303, S33306, S0339, S0622]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: [attacks/round57-layer-three/08-referee-01.md]
superseded_by:
tags: [barrier, product, third-layer, cluster, W-state]
lean:
statement_sha: f95faf39c935c6e3
---

## Statement

(a) If $u$ is a stabilizer state, $N$ a finite set of stabilizer states, $Y\supseteq N\cup\{u\}$, $B$ a coordinate set and $\pi_u-\mathrm{MST}_\delta(Y)-|N\setminus\{u\}|\ge2$ (the hypothesis of [[S37381]]), then $|N\setminus\{u\}|\le\pi_u-2$; and the hypothesis of [[S37384]] at $k$ forces $k+1\le\pi_u$. Consequently, for every $a\ge1$ and $\kappa\ge1$, the hypothetical values $K_{a'}=\kappa+a'\sqrt\kappa$ ($a'\le a$), with $K_{a'}$ terms whose block projections all equal $\lceil\sqrt\kappa\rceil$, satisfy $K_{a'}\ge\max(\kappa,\lceil a'/2\rceil)$, the slice inequality $\sum_{t}(\pi_t+1)\ge a'\kappa$ ([[S37661]](b)), and $K_{a'}-K_{a'-2}\ge g$ for every $g\le\max_t\pi_t-1$.
(b) For $\theta\in(0,1]$ and $c>0$: if $\chi(W_a\otimes W_b)\ge c\,a^\theta\chi(W_b)$ for all $1\le a\le b$, then $\chi(W_m\otimes W_m)\ge\frac c2m^{1+\theta}$ for all $m\ge1$.

## Description

Two route-killing facts for the product law. (a) Any descent "R5 move after a Lemma-P (Lagrangian-distance) cluster", fed by the slice count, gains at most the centre's block projection per two coordinates, and these inequalities are consistent with $\chi(W_a\otimes\Phi)\approx a\sqrt{\chi(\Phi)}$; so this route proves nothing beyond $a\sqrt\kappa$ whatever the uniform-cancellation threshold, i.e. at most $n\sqrt{\chi(D^n_2)}=O(n^2)$ at layer 3: never [[S0622]]. With a threshold $N^{\lambda}$ the route gives layer exponents $\beta_k(\lambda)\uparrow\frac2{1+\lambda}$; [[S37663]] is $\lambda=\frac12$. (b) The product law MW$(\theta)$ ([[S33303]]) with $W_b$ in place of $D^b_2$ is the second layer at exponent $1+\theta$; since every ingredient of [[S37662]] holds for every second factor, a proof of MW$(\theta)$, $\theta>\frac45$, that does not use a property of $D^b_2$ absent from $W_b$ proves $\chi(D^n_2)\ge n^{9/5+}$ (against $\frac65$ now). MW(1) at $W_b$ is [[S0339]]-strength. What MW needs is sharing of one pair map by about $\chi(\Phi)$ terms that are far apart in Lagrangian distance, as in product decompositions.

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 1.5 (Proposition B) and Section 2.

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
