---
id: S1708
aliases: [S1708]
kind: question
title: biased-measure approximate-degree law - is deg^(p)_eps0(F) <= C_p chi(F)^beta for fixed dyadic p and beta < 1/4
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1425]
related: [S1707, S1486, S1423, S1426]
proofs: []
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by:
tags: [question, composition, approximate-degree, biased-measure, round30]
statement_sha: 7af0a68f70d9922a
---

## Statement

For $p\in(0,1)$ and $F:\mathbb F_2^k\to\{0,1\}$ let $\deg^{(p)}_\epsilon(F)$ be the least degree of $P\in\mathbb F_2[z_1,\dots,z_k]$ with $\Pr_{z\sim\mu_p}[P(z)\ne F(z)]\le\epsilon$, $\mu_p$ the $p$-biased product measure. With $\epsilon_0$ the fixed constant of [[S1425]]: for every fixed dyadic $p=a/2^m\in(0,1)$, are there $\beta<\frac14$ and $C_p$ with $\deg^{(p)}_{\epsilon_0}(F)\le C_p\chi(F)^\beta$ for every $k$ and every $F$?

## Description

At $p=\frac12$ this is [[S1425]]. By [[S1707]], every counterexample to S1425 of the form $F_\nu\circ g$ with a fixed inner function $g$ of density $p$ on $m$ qubits yields a counterexample to this question at that $p$ (same $\beta$, constant divided by $m$); so a yes for all dyadic $p$ removes block composition with bounded inner functions as a source of counterexamples to S1425, which [[S1486]] named as the one structural danger. Conversely S1425 does not obviously imply it: the embedding of $\mu_p$ into the uniform measure by composition can raise the rank by a factor exponential in $k$. Its $p=\frac12$ case already gives the goal through [[S1426]]; the other cases matter only as the exact hypothesis that neutralises compositions.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 3, Corollary 3.2.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 checked by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 7): well posed ($p=\frac12$ is S1425 verbatim; the transfer of counterexamples follows from [[S1707]]). Question, status stays `stated`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
