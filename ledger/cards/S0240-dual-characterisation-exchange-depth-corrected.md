---
id: S0240
aliases: [S0240]
kind: proposition
title: dual characterisation of exchange depth (corrected S0102): relative-divisibility certificates; unit certificate iff t outside varpi L_V + (L_S : varpi^(a-1))
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0105]
related: [S0102, S0107, S0241, S0105, S0054]
proofs: [attacks/round25-exchange/08-referee-01.md]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [exact, 2-adic, exchange, duality]
statement_sha: 36ba83fa546bbb6a
---

## Statement

Let $V$ be stabilizer-spanned and $t\in L_V$. (1) $e^{\min}(V,t)=\max\big\{0,\ \max\{-v(\phi(t)):\phi\in V^*,\ \phi(\Sigma(V))\subseteq R\}\big\}$. (2) For $a\ge1$: $e^{\min}(V,t)\ge a$ if and only if there is $\psi\in R^{2^n}$ with $\psi(t)\ne0$ and $\min_{s\in\Sigma(V)}v(\psi(s))\ge a+v(\psi(t))$; equivalently $e^{\min}(V,t)=\max\big(0,\max_{\psi\in R^{2^n},\psi(t)\ne0}[\min_{s\in\Sigma(V)}v(\psi(s))-v(\psi(t))]\big)$. (3) For $a\ge1$ there is $\psi\in R^{2^n}$ with $\psi(\Sigma(V))\subseteq\varpi^aR$ and $\psi(t)$ a unit if and only if $t\notin\varpi L_V+\{x\in V:\varpi^{a-1}x\in L_S(V)\}$; in particular such a unit-normalised certificate need not exist when $e^{\min}(V,t)\ge a$ (example: $V=V_1^{\otimes4}$ of [[S0105]], $t=2t_1^{\otimes4}$, $a=2$).

## Description

Replacement for [[S0102]], whose "equivalently" clause asserted the unit-normalised certificate for every $t$ with $e^{\min}(V,t)\ge a$; that fails because the functional $\varpi^a\phi$ ($\phi$ integral on $L_S$) need not be integral on $L_V$ when $a<a_{\max}(V)$. The correct dual object is relative divisibility: a depth certificate is a vector $\psi\in R^{2^n}$ that is $\varpi^a$ more divisible against every stabilizer state of $V$ than against $t$. The route-01 readings (closure test functions certify depth for every basis of every span; exchange cannot lower $\nu_T(y)$ at fixed $U$) only use the "if" direction and survive. Proof in `08-referee-01.md` §2: (1) is lattice duality for $L_S(V)$; (2) uses $\psi=\varpi^{a_{\max}}\phi$ extended from the direct summand $L_V$; (3) is read off a Smith basis ($t$ must have a unit coordinate on a direction with elementary divisor $\ge a$).

## Evidence

`attacks/round25-exchange/08-referee-01.md` §2 (proof and both counterexamples); `attacks/round25-exchange/01-basis-exchange.md` Prop 1.4 (the first form).

## History

- 2026-10-02 created and proved in round 25 by referee agent 08, superseding S0102.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Minor. Clauses (1), (2), (3) re-derived. The proof of (3) has $x\in L_V$, the seal has $x\in V$; both sums meet $L_V$ in the same lattice, and $t\in L_V$. |
- 2026-10-31 Per attacks/round36-referee/referee-N70.md, the example clause rests on the rigidity of $V_1^{\otimes4}$ and on $t_1$; S0105 was only in related.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
