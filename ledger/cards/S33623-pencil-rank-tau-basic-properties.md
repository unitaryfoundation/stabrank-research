---
id: S33623
aliases: [S33623]
kind: proposition
title: tau_3(l), the least number of stabilizer states whose span contains W_3 (x) e_i for all i <= l, equals the rank of W_3 times a generic weighted W_l; subadditive, l + 1 <= tau_3(l) <= 2l, tau_3(2) = sigma(3) = 4
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S33622, S33342, S33460]
related: [S33461, S33624, S0335, S32800]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [W-state, genericity, pencil, lower-bound]
lean:
statement_sha: a51e58b2be8a7964
---

## Statement

Let $\tau(\ell)=\tau_3(\ell)$ be as in [[S33622]] ($a=3$). Then: (a) $\tau(\ell)=\chi\big(W_3\otimes\sum_{i=1}^\ell t_i|e_i\rangle\big)$ whenever $t_1,\dots,t_\ell$ are algebraically independent over $\mathbb Q(i)$; (b) $\tau(\ell_1+\ell_2)\le\tau(\ell_1)+\tau(\ell_2)$, $\tau(\ell)\le2\ell$, and $\tau(\ell)\ge\tau(\ell-1)+1$, so $\ell+1\le\tau(\ell)\le2\ell$; (c) $\tau(1)=2$ and $\tau(2)=\sigma(3)=4$, with $\sigma$ as in [[S33342]].

## Description

(a) Rationality, as in [[S33342]] and [[S33461]]. The set of $\theta$ with $W_3\otimes\sum\theta_ie_i$ in a span of stabilizer states (entries scaled into $\mathbb Q(i)$) is a $\mathbb Q(i)$-defined linear subspace, and a generic point forces it to be everything. So $\tau$ is the rank of $W_3$ against a generic weighted $W$ state. This is the $R$-side mirror of the pencil $\mathbb C^2\otimes W_b$ of [[S33342]], with an $\ell$-dimensional pencil. (b) Padding; two terms per $e_i$; restricting the last qubit to $0$ maps the pencil onto the $(\ell-1)$-pencil and kills the nonzero vector $W_3\otimes e_\ell$ of the span ([[S0373]](1)). (c) A CNOT maps $\mathrm{span}(|10\rangle,|01\rangle)$ to $\mathbb C^2\otimes|1\rangle$, and $\sigma(3)=4$ is [[S33460]].

The lower bound $\ell+1$ is weaker than the trivial bound $\lceil3\ell/2\rceil$ in the invariant class; the open statement that matters is S33624. Theorem A ([[S32800]]) gives only $\ell$ here, because a generic weighted $W$ state has rank $\ell$.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Proposition 33.4.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
