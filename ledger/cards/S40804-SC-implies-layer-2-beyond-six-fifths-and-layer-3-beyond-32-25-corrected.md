---
id: S40804
aliases: [S40804]
kind: theorem
title: SC(eta) implies chi(D^n_2) >= n^((6+eta)/5 - o(1)) and chi(D^n_3) >= n^((32+2eta)/25 - o(1)) with explicit ranges (corrects S40691) (NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0301, S0314, S0320, S37700, S3796, S40800]
assumes: []
concludes: []
related: [S37385, S37820, S40411, S40601, S40690, S40691, S40803]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md, attacks/round62-dicke-beyond-32-25/11-referee-08.md]
referees: []
superseded_by:
tags: [W-state, Dicke, second-layer, third-layer, reduction, coordinate-support, NORM-BASED, round62]
lean:
statement_sha: 046f30524a0b6fcc
---

## Statement

If $\mathrm{SC}(\eta)$ of [[S40803]] holds for some $\eta\in(0,1)$, then with $\alpha=\frac{6+\eta}{5}>\frac65$ and $\beta=\frac25(2+\alpha)=\frac{32+2\eta}{25}>\frac{32}{25}$,
$$\gamma(m,m)\ \ge\ m^\alpha\,2^{-O(\sqrt{\log(2m)})}\quad(m\ge 1),\qquad \chi(D^n_2)\ \ge\ n^\alpha\,2^{-O(\sqrt{\log(2n)})}\quad(n\ge 2),$$
$$\chi(W_m^{\otimes 3})\ \ge\ m^\beta\,2^{-O(\sqrt{\log(2m)})}\quad(m\ge 1),\qquad \chi(D^n_3)\ \ge\ n^\beta\,2^{-O(\sqrt{\log(2n)})}\quad(n\ge 3),$$
where the implicit constants in $O(\cdot)$ depend only on $m_0$ from [[S40803]]. Moreover, if there exists $m'_0$ such that for all integers $m\ge m'_0$ and $a\in[\lceil m/2\rceil,m]$ some optimal decomposition $T$ of $W_a\otimes W_m\otimes W_m$ satisfies $\frac{1}{|T|}\sum_{w\in T}|C(\pi_A(V_w))|\le a^{1-\eta}$, then $\chi(W_m^{\otimes 3})\ge m^{\frac{32+7\eta}{25}}2^{-O(\sqrt{\log(2m)})}$ ($m\ge 1$) and $\chi(D^n_3)\ge n^{\frac{32+7\eta}{25}}2^{-O(\sqrt{\log(2n)})}$ ($n\ge 3$).

## Description

Corrected replacement for [[S40691]]. Restricts to $\eta\in(0,1)$ with `assumes: [S40803]` (since $\mathrm{SC}(1)$ of [[S40690]] is unconditionally false), adds the explicit ranges $m\ge 1$, $n\ge 2$ ($D^n_2\ne 0$), $n\ge 3$ ($D^n_3\ne 0$) and $\log(2m)$/$\log(2n)$ (avoiding the $D^1_2=0,D^2_3=0$ edge cases, as in [[S40601]]), makes the existential quantifier $m'_0$ in the layer-3 clause explicit, and re-points `uses` to [[S40800]]. NORM-BASED via [[S40800]] and [[S37700]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Sections 1.3 and 2.1.
- `attacks/round62-dicke-beyond-32-25/11-referee-08.md`, Section 2.3.

## History

- 2026-11-25 created in round 62 by referee 11 as corrected replacement for S40691.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
