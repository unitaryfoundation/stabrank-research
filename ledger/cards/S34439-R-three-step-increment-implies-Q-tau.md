---
id: S34439
aliases: [S34439]
kind: theorem
title: reduction - Q5 (tau_3(l) >= tau_3(l-3) + 5) implies tau_3(l) >= 5l/3 for all l, hence Q-tau, hence R1 in the Sym(3)-invariant-term class at slope 5/9
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S33625, S34433]
assumes: [S34437]
concludes: [S33624, S33629]
related: [S33622, S34438, S34440]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, reduction, W-state]
lean:
statement_sha: f70f26e90af71881
---

## Statement

If [[S34437]] holds, then $\tau_3(\ell)\ge\frac53\ell$ for every $\ell\ge1$; consequently [[S33624]] holds with $\varepsilon=\frac16$, $C=0$, and [[S33629]] holds: every decomposition of $W_3\otimes W_{3\ell}$ into $\mathrm{Sym}(3)^\ell$-invariant stabilizer states has at least $\frac59\cdot3\ell$ terms.

## Description

By [[S34433]] the increments are $1$ or $2$ with no two $1$'s in a row; under Q5 the pattern $1,2,1$ is also excluded, so every $1$ is preceded by two $2$'s and the density of $1$'s is at most $\frac13$. Then $\lim\tau_3(\ell)/\ell=2-d_1\ge\frac53$, and since the limit is the infimum (subadditivity, [[S33623]](b), Fekete) the bound holds for every $\ell$. [[S33625]] (Reduction 33.5) converts it into the class statement with $\varepsilon/3=\frac1{18}$.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Reduction 58.9(b).

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
