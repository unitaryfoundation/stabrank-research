---
id: S0702
aliases: [S0702]
kind: lemma
title: sub-basis splittings - coordinate submodules, G = Q/(Q_B' + Q_B''), two-sided glue bound, additive length
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0700, S0701, S4180]
assumes: []
concludes: []
related: [S0169, S0708]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, a-max, splitting, glue, smith-normal-form]
lean:
statement_sha: bbe7d54c1fcab7a6
---

## Statement

Let $B$ be a lattice-maximal basis of $V$, identify $Q(V)=L_V/L_S(V)=L_V/L_B$ with a submodule of $(\mathbb Q(i)/R)^B$ through coefficients, and for $B'\subseteq B$ put $Q_{B'}=\{q\in Q(V):q_s=0\text{ for }s\notin B'\}$. Then $L_{\mathrm{span}B'}/L_S(\mathrm{span}B')\cong Q_{B'}$. For the sub-basis splitting $W'=\mathrm{span}B'$, $W''=\mathrm{span}B''$, $B''=B\setminus B'$:
$$G(W',W'')\cong Q(V)/(Q_{B'}\oplus Q_{B''}),\qquad \max\big(\gamma,a_{\max}(W'),a_{\max}(W'')\big)\le a_{\max}(V)\le\gamma+\max\big(a_{\max}(W'),a_{\max}(W'')\big),$$
and $\ell(V)=\ell(W')+\ell(W'')+\ell(G(W',W''))$.

## Description

By the hereditary clause of [[S0101]], $L_S(V)=L_{B'}\oplus L_{B''}=L_S(W')\oplus L_S(W'')\subseteq L_{W'}\oplus L_{W''}\subseteq L_V$; a class of $Q$ has a representative in $\mathrm{span}B'$ iff its coefficients outside $B'$ are integral. So for sub-basis splittings the glue is squeezed between $a_{\max}(V)-\max(a',a'')$ and $a_{\max}(V)$, and depth, length and glue are bookkept inside the single module $Q(V)$. The upper bound is [[S0701]].

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Lemma 2.1 (3) and Lemma 4.1.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 2): coefficient embedding, $Q(\mathrm{span}B')\cong Q_{B'}$, $Q_{B'}\cap Q_{B''}=0$, two-sided bound and additivity of length ($\ell(G)$ = $R$-length) re-derived. Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only the exponent and length of $L_V/L_S(V)$ are used, no Hadamard sum; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
