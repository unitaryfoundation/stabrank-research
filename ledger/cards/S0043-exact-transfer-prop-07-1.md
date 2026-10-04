---
id: S0043
aliases: [S0043]
kind: theorem
title: exact transfer (Prop 07.1): chi(D^n_5) <= chi(T^m), m = O(n)
status: deprecated
date: 2026-09-29
round: attacks/round24-k5
uses: [S0001, S0004]
proofs: [attacks/round24-k5/07-referee-04.md, attacks/round24-k5/REPORT.md]
referees: [attacks/round25-exchange/07-referee-S0043.md]
superseded_by: S0302
tags: [Dicke, transfer, T-state, exact]
statement_sha: 80e4559de412a471
---

## Statement

There is $m=O(n)$ with $\chi(D^n_5)\le\chi(T^{\otimes m})$. Consequently $\chi(D^n_5)\ge n^{2+\epsilon}$ (exact rank) implies $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$.

## Description

Prepare $|+\rangle^{\otimes n}$, compute a saturating weight counter with $O(n)$ Toffolis (7 $T$ gates each), inject every $T$ gate from a $|T\rangle$ by CNOT with postselection on 0, project the counter onto $|5\rangle$. Postselection and Cliffords send stabilizer states to stabilizer states or 0. The same construction works for any fixed $k$. Strategic consequence: the goal reduces to the EXACT rank of $D^n_5$ ([[S0045]]), where leakage, near-kernels, conditioning and padding are vacuous and the residual is 2-adic depth ([[S0054]]). Coordinator-verified; no independent referee record beyond route 07 (which proposed it).

## Evidence

`attacks/round24-k5/REPORT.md` ("KEY STRATEGIC POINT"), `07-referee-04.md`. Paper item pending: add to the Dicke transfer section.

Referee (round 25, `attacks/round25-exchange/07-referee-S0043.md`): full re-derivation with explicit circuits. Fixes, all cosmetic: (F1) the constant is explicit, $m\le28n$ with standard 7-$T$ Toffolis (carry-save adder tree, $n-\lfloor\log_2n\rfloor-1$ full adders, project the weight register onto $|5\rangle$, then uncompute), $m\le49n$ for the saturating one-hot counter of the Description, $m\le4n$ with the Jones/Gidney 4-$T$ AND gadget (literature, not re-derived); (F2) 07.1's general Boolean-$g$ statement needs a clean (garbage-free) circuit, or $14t$ with garbage; (F3) saturation is unnecessary for an exact counter but is what makes the one-hot counter uncomputation-free; (F4) the ancilla removal is the nontrivial direction $\chi(\psi\otimes\sigma)\ge\chi(\psi)$, re-proved there; (F5) the passage to all large $m$ uses monotonicity of $\chi(T^{\otimes m})$ in $m$. The same circuit gives $\chi(D^n_k)\le\chi(T^{\otimes28n})$ for every $0\le k\le n$ ([[S0220]]), and with the one-line converse $\chi(T^{\otimes n})\le(n+1)\max_k\chi(D^n_k)$ the Dicke family and $T^{\otimes n}$ are equivalent for exponential growth ($c_T\le c_{\mathrm{sym}}\le28c_T$).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-02 refereed Correct by round-25 agent 07 (`attacks/round25-exchange/07-referee-S0043.md`): status `proved` -> `refereed`; explicit constant $m\le28n$; cosmetic fixes F1--F5 in Evidence; general-$k$ version is [[S0220]].
- 2026-10-03 deprecated, superseded by [[S0302]]: the statement is correct and was refereed, but it is the case $k=5$, $m=4n-4$ of S0302 (all layers, sharp constant, machine-checked). Dependents [[S0111]] and [[S0155]] re-pointed to S0302. The implication to the goal is the reduction card [[S0354]].
