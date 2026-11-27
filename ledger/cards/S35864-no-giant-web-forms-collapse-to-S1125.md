---
id: S35864
aliases: [S35864]
kind: proposition
title: collapse - every average-dimension or total-junk form of "no giant webs" for decompositions of D^n_2 of size O(chi), universal or existential, is equivalent to S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S35500, S35502]
assumes: []
concludes: []
related: [S1125, S35650, S35653, S35654]
proofs: [attacks/round54-second-layer/03-adversary.md]
referees: [attacks/round54-second-layer/09-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, giant-web, restatement, barrier]
lean:
statement_sha: 08e16c809bd3d950
---

## Statement

For $\theta\in(0,1)$ let $D_\theta$ (resp. $D^\exists_\theta$) say: for all large $n$, every (resp. some) decomposition $T$ of $\delta_{n,2}$ with $|T|\le4\chi(D^n_2)$ has $\frac1{|T|}\sum_{s\in T}(\dim\mathrm{supp}\,s+1)\le|T|^{1-\theta}$; let $L_\theta$, $L^\exists_\theta$ be the same with $\log_2(1+B/|T|)$ in place of the average, $B=\sum_s|\mathrm{supp}\,s\cap\{|x|\equiv2\ (4),\ |x|\ge6\}|$ for the even-projected terms. Then $D_\theta\Rightarrow D^\exists_\theta\Rightarrow\chi(D^n_2)\ge c\,n^{2/(2-\theta)}$ and $L_\theta\Rightarrow L^\exists_\theta\Rightarrow\chi(D^n_2)\ge c\,n^{2/(2-\theta)}$ for a constant $c>0$; conversely, if $\chi(D^n_2)\ge n^{1+\epsilon}$ for large $n$, then $D_\theta$ and $L_\theta$ hold for every $\theta<\epsilon/(1+\epsilon)$. Moreover, for every decomposition $T$ of $\delta_{n,2}$ ($n\ge8$) and $p\le2^{n-2}$ there is one with at most $|T|+3p$ terms containing $p$ terms of dimension $n-1$.

## Description

Layer-2 form of the round-53 collapse of UD ([[S35653]], [[S35654]]), and more complete: giant webs are not a separate obstruction, forbidding them in size language is [[S1125]]. Proofs: [[S35502]](b) gives $\sum_s(d_s+1)\ge(n^2-1)/8$, and (a) on the sieved decomposition ($\le2|T|$ terms) gives $\binom n2\le16|T|(\log_2(1+B/|T|)+6)$; conversely $d_s\le n$ and $B/|T|\le2^n$. Padding: $\phi_\ell-\phi_\ell\mathbf 1_{x_1=0}-\phi_\ell\mathbf 1_{x_1=1}=0$ for $\phi_\ell=(-1)^{\ell\cdot x}\mathbf 1_{\mathrm{Even}}$, $\ell_1=\ell_2=0$ ($2^{n-2}$ non-proportional choices), as in [[S35650]]. An average of per-term log-junk would not do (one term can carry junk $2^{n-3}$); the total is what [[S35502]] uses.

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Section 1.1 (Proposition 1.1).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
