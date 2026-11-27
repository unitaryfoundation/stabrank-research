---
id: S35781
aliases: [S35781]
kind: lemma
title: dichotomy-restriction inequality - on a flat with sparse partial cover the full terms cancel, so the partial terms alone must have at least chi of the restriction
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S2303, S35660]
assumes: []
concludes: []
related: [S35780, S35782, S32862, S1125]
proofs: [attacks/round54-second-layer/01-inequality-system.md]
referees: [attacks/round54-second-layer/08-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, uncertainty, restriction, NORM-BASED]
lean:
statement_sha: faccc2a8f608865f
---

## Statement

Let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$, $g=\sum_{t\in T}c_tt$ with $T$ a finite set of stabilizer states and all $c_t\ne0$, and $W$ an affine flat contained in the support of $F\ge1$ terms. Call $t$ partial on $W$ if $\emptyset\ne\mathrm{supp}\,t\cap W\ne W$. If $\big|\mathrm{supp}(g\mathbf 1_W)\cup\bigcup_{t\text{ partial}}(\mathrm{supp}\,t\cap W)\big|<2^{\dim W}/\mathcal B(F)$, then $\#\{t:t\text{ partial on }W\}\ge\chi(g\mathbf 1_W)$.

## Description

[[S35660]](i) read through restriction: below the uncertainty threshold the full terms cancel identically on $W$ (NORM-BASED, S2303), so $g\mathbf 1_W$ is a combination of the partial terms restricted to $W$. Its hypotheses involve only supports, but it uses exact vanishing, and it is strictly stronger than the support-level system: it excludes the cap [[S35780]] at $W=\mathrm{Even}\cap\{x_1=0\}$ for $g=\delta_{n,2}$ (the $K_0$ full states have only the $O(\log n)$ sparse flats $\mathrm{Ev}(P_t)$ as partial neighbours, and $O(\log n)<\chi(D^{n-1}_2)$). Adding the $n$ halves $\{x_i=1\}\cap\mathrm{Even}$ restores it ([[S35782]]).

## Evidence

`attacks/round54-second-layer/01-inequality-system.md`, Section 1.4 (Lemma 1.5, Proposition 1.6(a)).

## History

- 2026-11-22 created in round 54 by line 01.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
