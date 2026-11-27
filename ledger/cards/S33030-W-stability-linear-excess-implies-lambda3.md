---
id: S33030
aliases: [S33030]
kind: theorem
title: reduction - W-stability at linear excess (S32869) implies lambda(3) >= 1/2 + min(eps, beta / (11.2 + 20 2^w)) (R1, S32804)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S0326, S0350, S0373, S32800, S32801, S32802]
assumes: [S32869]
concludes: [S32804]
related: [S32870, S32806, S33031, S33036]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, reduction, entangled-terms, stability]
lean:
statement_sha: 8f16844e801a425d
---

## Statement

If [[S32869]] holds with constants $\epsilon,\beta,w,m_0$, then $\gamma(3,b)\ge\bigl(\frac12+\min(\epsilon,\frac{\beta}{11.2+20\cdot2^w})\bigr)b$ for every $b\ge m_0$; in particular $\lambda(3)>\frac12$ ([[S32804]]).

## Description

The coordinator's sketch of round 52 wave 2, checked line by line in the route file (Section 1); the sketch's constant $\beta/(11.2+56\cdot2^w)$ is correct and is improved here. Take an optimal decomposition $T$ of $\psi_{3,b}$; it lies in $\mathcal D(3,b)$ ([[S0326]]). If $|T|\le(\frac12+\epsilon)b$, the nonzero slices $s_{e_1}$ span $W_b$ ([[S0373]] (1)), so W-stability gives at least $\beta b$ terms whose slice at $e_1$ has support dimension at most $w$. At most $11.2e$ of them have Schmidt rank at most $2$ ([[S32800]], $e=|T|-\lceil b/2\rceil$). A Schmidt-rank-4 term has all four slices of the same dimension $d_s$ ([[S32801]]); [[S32802]] (i) charges the $k$-aligned ones $2^{-d_s}$ against $4e$ for each $k$, and (ii) charges the $L$-classical ones, whose $R$-dimension is $d_s+2$, against $2e$. So at most $(12+8)2^we$ low-dimensional terms have Schmidt rank $4$, and $\beta b\le(11.2+20\cdot2^w)e$. (Charging by the $R$-dimension $\tilde d_s\le d_s+2$ alone, as in the sketch, gives $14\cdot2^{w+2}=56\cdot2^w$.)

R1 implies R2 through [[S0320]], so this reproves the conclusion of [[S32870]] (with a smaller constant) and adds R1. Only the row $e_1$ and only $Z_R$-odd slice sets are used, so [[S32869]] may be restricted to sets of $Z$-odd states. A weaker, basis-free hypothesis suffices: [[S33036]].

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Sections 1.1–1.3 (Theorem R-lin).

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
