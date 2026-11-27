---
id: S35865
aliases: [S35865]
kind: proposition
title: layer-2 block splitting - 1_{E2} on a + b qubits is the two block junks plus at most 4a - 2 high-dimensional states minus W_a (x) W_b; the giant web reduces to the cross block gamma(a,b)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0301]
assumes: []
concludes: []
related: [S0320, S35540, S0338, S0339, S35860]
proofs: [attacks/round54-second-layer/03-adversary.md]
referees: [attacks/round54-second-layer/09-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, junk, giant-web, recursion, barrier]
lean:
statement_sha: 6c6a622493d2f58d
---

## Statement

For $n\ge1$ let $E^{(2)}_n=\{x\in\mathbb F_2^n:|x|\equiv2\ (4),\ |x|\ge6\}$ and $M^{(2)}_n=\{|x|\equiv2\ (4)\}$. For $a,b\ge1$ and $z=(x,y)\in\mathbb F_2^a\times\mathbb F_2^b$,
$$\mathbf 1_{E^{(2)}_{a+b}}=\mathbf 1_{E^{(2)}_a}\otimes|0^b\rangle+|0^a\rangle\otimes\mathbf 1_{E^{(2)}_b}+R_{a,b}-W_a\otimes W_b,$$
$$R_{a,b}=\mathbf 1_{M^{(2)}_{a+b}}\cdot\big(\mathbf 1_{(\mathrm{Even}_a\setminus0)\times(\mathrm{Even}_b\setminus0)}+\mathbf 1_{\mathrm{Odd}_a\times\mathrm{Odd}_b}\big),$$
and $R_{a,b}$ is a linear combination of at most $4a-2$ stabilizer states. Hence $\chi(\mathbf 1_{E^{(2)}_{a+b}})\le\chi(\mathbf 1_{E^{(2)}_a})+\chi(\mathbf 1_{E^{(2)}_b})+\gamma(a,b)+4a-2$.

## Description

The layer-2 analogue of the splitting that makes layer-1 giant webs cheap ([[S35860]]). Proof: classify points by $y=0$, $x=0$, both nonzero even (weight $\ge4$), both odd (weight $\ge4$ unless both have weight 1, which is $W_a\otimes W_b$); write $\mathbf 1_{(\mathrm{Even}_a\setminus0)\times(\mathrm{Even}_b\setminus0)}=\mathbf 1_{(\mathrm{Even}_a\setminus0)\times\mathrm{Even}_b}-\mathbf 1_{(\mathrm{Even}_a\setminus0)\times\{0\}}$, two staircases of $a-1$ flats each, and use $\mathbf 1_{M^{(2)}}\mathbf 1_G=\frac12(\mathbf 1_G-S^{\otimes n}\mathbf 1_G)$ for flats $G\subseteq\mathrm{Even}$.

Meaning: the high-dimensional part of any such web costs $O(a+b)$; the whole difficulty is the cross block $\gamma(a,b)$, which is $\chi(J_a\otimes J_b)$ up to $O(a+b)$ by [[S35540]]. Layer-1 webs multiply under tensor products, so the constraint that blocks a sub-quadratic giant web is tensor sub-multiplicativity of layer-1 junk, which by [[S0320]] and [[S35540]] is the negation of [[S0338]]. This is the recursion of [[S0320]] again, so no new upper bound.

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Section 1.4 (Proposition 1.5).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
