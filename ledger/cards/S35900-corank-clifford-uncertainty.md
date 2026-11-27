---
id: S35900
aliases: [S35900]
kind: theorem
title: NORM-BASED - corank Clifford uncertainty - a sum of at most k scaled partial Cliffords of corank at most c has stable rank at least 2^(n-c) / B_*(k), tight at k = 1
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S2300, S2302, S2303]
assumes: []
concludes: []
related: [S2301, S35901, S35902]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [uncertainty-principle, Clifford-rank, sinha-lovitz, operator-picture, NORM-BASED, round54]
lean:
statement_sha: 540dcac56bec215e
---

## Statement

For $n\ge1$ call $X=\lambda C_1(\mathbb 1^{\otimes(n-c)}\otimes|0\rangle\langle0|^{\otimes c})C_2$, with $\lambda\in\mathbb C^\times$ and $C_1,C_2\in\mathrm{Cliff}_n$, a scaled partial Clifford of corank $c$. Let $\mathcal B_*(k)=\min\{\frac{4^k-1}3,\min_{2\le r\le k}(2k)^{4r}\frac{4^{\lfloor k/r\rfloor+1}-1}3\}\le2^{12\sqrt{k\log_2(2k)}}$. If $X=\sum_{\nu=1}^tX_\nu\ne0$ with $t\le k$ and every $X_\nu$ a scaled partial Clifford of corank at most $c$, then $\Lambda_C(X)^2\le2^c\,\mathcal B_*(k)\,2^{-n}\|X\|_F^2$ and $\|X\|_F^2/\|X\|_{\mathrm{op}}^2\ge2^{n-c}/\mathcal B_*(k)$. For $k=1$ and every $c$ equality is attained by $X=\mathbb 1^{\otimes(n-c)}\otimes|0\rangle\langle0|^{\otimes c}$.

## Description

Task (1) of round 54 line 04. Scaled partial Cliffords of corank $c$ are exactly the operators $\mathrm{Op}(s)$ of stabilizer states $s$ on $n:n$ qubits with Schmidt rank $2^{n-c}$, i.e. entanglement deficit $c$ (Lemma 0 of the proof file). The proof of [[S2302]] is an induction over the number of terms run simultaneously over all deficits $a$: a combination of $t$ stabilizer states of deficit $\le a$ has $\Lambda_{\mathcal M}^2\le2^ab_t\|\cdot\|^2$. The card S2302 records only $a=0$; this card records the general $a$, then uses $\|X\|_{\mathrm{op}}\le\Lambda_C(X)$ as in [[S2303]](1). The loss $2^c$ is exact, so the corank extension adds nothing beyond this. The difficulty in applying it is that real decompositions mix coranks; see [[S35902]].

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.0 (Lemma 0) and Section 1.1 (Theorem 1, with the induction written out from the lemmas of `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md`, Sections 1 and 3).

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
