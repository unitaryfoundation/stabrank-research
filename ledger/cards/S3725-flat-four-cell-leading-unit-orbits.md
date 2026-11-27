---
id: S3725
aliases: [S3725]
kind: lemma
title: flat Type (4) cell at depth at least 3 - the four leading units lie in one of four orbits, two of them without opposite pairs
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2342]
assumes: []
concludes: []
related: [S3523, S3089]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round37-referee/referee-R11.md]
superseded_by:
tags: [4-cell, 01-depth, round35]
lean:
statement_sha: ab5eb0c9c9338adf
---

## Statement

Let $t=\sum_lc_ls_l\in R^{2^n}$ and let $\Omega_T\ne\emptyset$ be a realised cell with $T=\{l_1,l_2,l_3,l_4\}$ and $v_\varpi(c_{l_j})=-e$ for all $j$, $e\ge3$. Write $c_{l_j}=\varpi^{-e}\alpha_j$, let $u_j\in\mu_4$ with $u_j\equiv\alpha_j\pmod{\varpi^3R}$, and put $\eta_j(x)=u_js_{l_j}(x)$. Then for every $x\in\Omega_T$ the multiset $\{\eta_1(x),\dots,\eta_4(x)\}$ is, up to multiplication by an element of $\mu_4$, one of $\{1,1,-1,-1\}$, $\{1,-1,i,-i\}$, $\{1,1,i,i\}$, $\{1,1,1,1\}$.

## Description

Successor of clause (4) of [[S3523]], which claimed two opposite pairs at every point; the route's reason is a non sequitur (and "modulo $\varpi R$" is empty, all units being $\equiv1$). The sum of the four units lies in $\varpi^3R$; enumeration of $p+qi$ with $|p|+|q|\le4$ gives these four orbits. The last two contain no opposite pair, and $\{1,1,i,i\}$ occurs at a point (note, Section 3). This is a local list only; whether non-pairing orbits can carry depth is not addressed. Compare [[S3089]](3), which names two of the orbits in the Dicke setting.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 3.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R11.md`): Correct. Sum in $\varpi^3R$ iff $(p,q)\in\{(0,0),(\pm2,\pm2),(\pm4,0),(0,\pm4)\}$; count check of multisets recovers exactly the four orbits. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
