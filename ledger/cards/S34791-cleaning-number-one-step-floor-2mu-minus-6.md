---
id: S34791
aliases: [S34791]
kind: lemma
title: one doubling or merge step never beats 2 mu - 6 - the constructions of S34343(d) and S34582(b) give at least 2 mu - 6 cleaners, and at least 13 at mu = 9
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34342, S34343, S34582, S34583, S34790]
assumes: []
concludes: []
related: [S34586, S34345, S34344]
proofs: [attacks/round52-first-rungs/70-referee-63.md]
referees: []
superseded_by:
tags: [restricted-class, cleaning, recursion]
lean:
statement_sha: 1007ab6de4d959bd
---

## Statement

With $\rho$ as in [[S34342]]: (i) the doubling construction of [[S34343]](d) at $\mu=\nu_1+\nu_2$ ($\nu_i\ge1$), applied to any families for $\mathbf 1_{J_{\nu_1}}$ and $\mathbf 1_{J_{\nu_2}}$, has at least $\rho(\nu_1)+\rho(\nu_2)+\mu-2\ge2\mu-6$ cleaners; (ii) the merge construction of [[S34582]](b) from $\mu-1$ to $\mu\ge4$, applied to any family $\mathcal C$ for $\mathbf 1_{J_{\mu-1}}$ and any coordinate $a$, has $|\mathcal C|+s(a)+1\ge\rho(\mu-2)+\mu-2\ge2\mu-6$ cleaners; (iii) at $\mu=9$ every such step gives at least $13$ cleaners.

## Description

(i) The chains contribute $\mu-2$ flats and each $J$-piece needs $\rho(\nu_i)$; $\rho(\nu)\ge\nu-2$ for $\nu\ge2$ and $\rho(1)=0$. (ii) [[S34582]](a) at $\mu-1$ bounds $s(a)$ below. Equality with $2\mu-6$ needs inputs on Lemma J's floor: $\rho(\nu_i)=\nu_i-2$ in (i), $\rho(\mu-2)=\mu-4$ in (ii). (iii) Since $\rho(\nu)\ge\nu-1$ at $\nu=1,5,6,7$ ([[S34343]](c), [[S34583]], [[S34790]]): splits $4+5$, $3+6$, $2+7$, $1+8$ give $\ge13$, and merges from $8$ give $\ge\rho(7)+7\ge13$. So a yes to [[S34586]] at $\mu=9$ needs a genuinely new family, and merges cannot be the source of a refutation of [[S34345]]: merge outputs of size $\le2\mu+c$ for infinitely many $\mu$ presuppose $\rho(\nu)\le\nu+c+4$ infinitely often. For $\mu\ge10$, whether one step can reach the line depends on whether $\rho(\nu)=\nu-2$ for some $\nu\ge8$, which is open.

## Evidence

`attacks/round52-first-rungs/70-referee-63.md`, Section 1.1.4.

## History

- 2026-11-22 created in round 52 by referee line 70 (fix card for line 63).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
