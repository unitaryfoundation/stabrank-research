---
id: S35090
aliases: [S35090]
kind: theorem
title: no amplifier with at most three terms - every weighted W-gadget with s <= 3 terms has all exported weights in mu4, so rho = 1
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S33830]
assumes: []
concludes: []
related: [S33832, S33980, S33831, S33500, S35091, S35092]
proofs: [attacks/round52-first-rungs/numerics/NC3-gadgets.md]
referees: [attacks/round52-first-rungs/numerics/NC3-referee.md]
superseded_by:
tags: [W-state, gadget, amplifier, computation, NORM-BASED, exact]
lean:
statement_sha: ac32a49c4d345094
---

## Statement

Let $G$ be a weighted $(a,b)$-gadget of ratio $\rho$ in the sense of [[S33830]] with $s=\frac{a-b}2\le3$ terms and $b\ge1$, i.e. $\mathbf 1_{E_a}+\rho\sum_{p\in P}\varepsilon_p\delta_p\in\operatorname{span}G$ with $\varepsilon_p\in\{\pm1,\pm i\}$. Then $\rho=1$. The same holds if all exported weights are multiplied by a common phase $e^{i\theta}$: then $\rho e^{i\theta}\varepsilon_p\in\{\pm1,\pm i\}$ for every $p$. In particular every weighted gadget with $b\rho^2\ge a$ (an amplifier, clause (ii) of [[S33832]]) has at least four terms.

## Description

Computer-assisted, exact. Section 1 of the NC3 file. Lemma R there: the gadget plus a pairing of the exported points is an optimal decomposition of $W_a$, so ([[S0316]], [[S0030]]) all terms lie in $O_a$, and restricting at a coordinate that lies in exactly one exported point keeps all $s$ terms nonzero and the weights of the other points. Such a coordinate always exists (disjoint supports for even $a$; for odd $a$ by linear independence). After $b-1$ such restrictions one exported point is left, in a weighted gadget of type $(2s+1,1)$, namely (5,1) for $s=2$ and (7,1) for $s=3$; the ratios of the weights lie in $\mu_4$ by definition, so it suffices that this last weight lies in $\mu_4$. Those were enumerated completely by the lifting chain $W_5\to W_6\to(7,1)$ (resp. $W_4\to(5,1)$): a lifted term is $|0\rangle u+|1\rangle v$ with $v=0$ or $v=i^cZ^zX^xu$. All $7354$ (7,1) and $84$ (5,1) gadgets (complete up to coordinate permutations) have exported weight in $\mu_4$. The same chain continued to (8,2), (9,3) and (6,2), (7,3) found only weights in $\mu_4$ (and no (7,3) gadget). Arithmetic over $\mathbb Z[i]$ throughout; every identity verified pointwise. The case $s=1$ is [[S33830]](d).

So the cases $(7,1)$, $(8,2)$, $(9,3)$ named in [[S33832]] (and the two-term cases left open by [[S33830]](d)) do not occur. The no-amplifier clause is open from four terms on: first types (9,1) with $\rho^2\ge9$, (10,2) with $\rho^2\ge5$, (11,3) with $\rho^2\ge\frac{11}3$, (12,4) with $\rho^2\ge3$. By [[S33980]] the even-$a$ cases follow from the energy clause; (9,1) and (11,3) are the first odd ones.

## Evidence

`attacks/round52-first-rungs/numerics/NC3-gadgets.md` Sections 1.1-1.3; program `numerics/nc3_chain.cpp` (modes `16 4 full`, `16 4 two`); logs `numerics/logs/nc3_chain_fullkeep.log`, `numerics/logs/nc3_chain_two.log` (box `stabrank-r52`, 148 s).

## History

- 2026-11-22 created in round 52 by numerics task NC3.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC3-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
