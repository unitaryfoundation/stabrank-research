---
id: S40601
aliases: [S40601]
kind: theorem
title: BJ(delta) implies chi(D^n_2) >= n^(min(16/13, 6/(5 - delta)) - o(1)) and chi(D^n_3) >= n^(2/5 (2 + min(16/13, 6/(5 - delta))) - o(1)) with explicit ranges (corrects S40411) (NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S37700, S3796, S40600]
assumes: []
concludes: []
related: [S37385, S37820, S40408, S40410, S40411]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md, attacks/round62-dicke-beyond-32-25/06-referee-01.md]
referees: []
superseded_by:
tags: [W-state, Dicke, second-layer, third-layer, reduction, junk-excess, NORM-BASED]
lean:
statement_sha: 3dc0a0b42116034b
---

## Statement

If $\mathrm{BJ}(\delta)$ of [[S40410]] holds for some $\delta\in(0,1]$, then with $\alpha=\min\big(\frac{16}{13},\,\frac{6}{5-\delta}\big)>\frac65$ and $\beta=\frac25(2+\alpha)>\frac{32}{25}$,
$$\chi(W_m\otimes W_m)\ge m^\alpha\,2^{-O(\sqrt{\log m})}\quad(m\ge1),\qquad \chi(D^n_2)\ge n^\alpha\,2^{-O(\sqrt{\log n})}\quad(n\ge2),$$
$$\chi(W_m^{\otimes3})\ge m^\beta\,2^{-O(\sqrt{\log m})}\quad(m\ge1),\qquad \chi(D^n_3)\ge n^\beta\,2^{-O(\sqrt{\log n})}\quad(n\ge3),$$
where the implicit constants in $O(\cdot)$ depend only on $m_0$ from [[S40410]]. In particular, for $\delta\ge\frac18$ this gives $\chi(D^n_2)\ge n^{16/13-o(1)}$ and $\chi(D^n_3)\ge n^{84/65-o(1)}$; and if moreover there exists $m'_0$ such that for all $m\ge m'_0$ and $a\in[\lceil m/2\rceil,m]$ some optimal decomposition $T$ of $W_a\otimes W_m\otimes W_m$ satisfies $N_{\mathrm{junk}}\le|T|^{1-\delta}$ (in the notation of [[S40600]]) with $\delta\ge\frac18$, then $\chi(W_m^{\otimes3})\ge m^{220/169}\,2^{-O(\sqrt{\log m})}$ ($m\ge1$) and $\chi(D^n_3)\ge n^{220/169}\,2^{-O(\sqrt{\log n})}$ ($n\ge3$).

## Description

Corrected replacement for [[S40411]]. Adds the explicit ranges $m\ge1$, $n\ge2$ (for $D^n_2\ne0$), and $n\ge3$ (for $D^n_3\ne0$) — avoiding the $D^1_2=0$, $D^2_3=0$ edge cases — cites [[S40600]], records `assumes: [S40410]`, and states the layer-3 bounded-junk-excess hypothesis for the $220/169$ clause explicitly (since [[S40410]] defines $\mathrm{BJ}(\delta)$ at layer 2 only). NORM-BASED via [[S40600]] and [[S37700]].

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.6 and Section 2.1; referee verification in `attacks/round62-dicke-beyond-32-25/06-referee-01.md`.

## History

- 2026-11-25 created in round 62 by referee 06 as corrected replacement for S40411.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
