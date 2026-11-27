---
id: S34073
aliases: [S34073]
kind: theorem
title: tau_3(3) = 6 - W_3 times a generic weighted W_3 has stabilizer rank 6, so tau_3(l) = 2l for l <= 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S34071, S34072]
related: [S33929, S33928, S33624, S33622, S33625, S33923, S34070]
proofs: [attacks/round52-first-rungs/48-referee-43.md, attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/54-referee-S34072.md]
superseded_by:
tags: [W-state, pencil, exact-values, lower-bound]
lean:
statement_sha: 41455898451e775a
---

## Statement

$\tau_3(3)=6$. Equivalently, $\chi\big(W_3\otimes(t_1|100\rangle+t_2|010\rangle+t_3|001\rangle)\big)=6$ whenever $t_1,t_2,t_3$ are linearly independent over $\mathbb Q(i)$. Hence $\tau_3(\ell)=2\ell$ for $\ell\le3$.

## Description

Answers [[S33929]]. Known: $5\le\tau_3(3)\le6$ ([[S33623]] with the referee sharpening $\tau_3(\ell)\ge\ell+2$). If $\tau_3(3)=5$, then by [[S34071]] (the corrected [[S33923]]) at least four terms of a minimal family are maximally entangled across $L|P'$ and lie over distinct points of $\mathbb P(V/U)$. Three of them give $M_3-\alpha M_1-\beta M_2=hf^T$ with $\alpha\beta\ne0$ and $f\ne0$ (the reduction [[S33928]]), which [[S34072]] forbids. Meaning for the line-33 programme: the pencil conjecture $\tau_3(\ell)=2\ell$ of [[S33624]] holds in its first open cell. By [[S33622]], a decomposition of $\psi_{3,9}=W_3\otimes W_9$ by $\mathrm{Sym}(3)^3$-invariant terms needs at least $6$ terms. That only equals the general bound $\gamma(3,9)\ge6$ of [[S0317]], so no new bound on $\psi_{3,9}$ results. No growth rate follows either: the step $\tau_3(\ell)\ge\tau_3(\ell-1)+2$ is still open for $\ell\ge4$ ([[S34070]]).

## Evidence

`attacks/round52-first-rungs/48-referee-43.md`, Section 1.6 (Consequence); `attacks/round52-first-rungs/43-pencil-tau.md`, Proposition 43.5.

## History

- 2026-11-22 created by referee line 48 of round 52 (check of line 43). Unrefereed: it rests on S34072, whose proof is new.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/54-referee-S34072.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
