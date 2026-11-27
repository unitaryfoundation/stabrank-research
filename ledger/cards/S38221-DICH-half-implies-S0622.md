---
id: S38221
aliases: [S38221]
kind: theorem
title: DICH_1/2 (S38220) implies chi(W_m^(x)3) >= min(m^(5/2), c0 (floor(m/2)-1) m^(1+eps)) and chi(D^n_3) >= n^(2+min(eps,1/2)-o(1)), hence S0622 at k = 3
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941, S34130]
assumes: [S38220]
concludes: [S0622]
related: [S38097, S37943, S38096]
proofs: [attacks/round57-layer-three/17-referee-13.md]
referees: []
superseded_by:
tags: [W-state, third-layer, reduction, dichotomy]
lean:
statement_sha: e8e3703ee5115c2c
---

## Statement

If [[S38220]] holds with constants $\epsilon>0$, $c_0>0$, then for all large $m$
$$\chi(W_m\otimes W_m\otimes W_m)\ \ge\ \min\big(m^{5/2},\ c_0(\lfloor m/2\rfloor-1)\,m^{1+\epsilon}\big),$$
and $\chi(D^n_3)\ge n^{2+\min(\epsilon,1/2)-o(1)}$; in particular [[S0622]] holds at $k=3$.

## Description

Proof. Contracting $m-c$ qubits of the third block with $\langle0|$ maps $W_m^{\otimes3}$ to $W_m\otimes W_m\otimes W_c$ and stabilizer states to stabilizer states or $0$, so $\chi(W_m^{\otimes3})\ge\chi(W_m\otimes W_m\otimes W_c)$ for every $c\le m$. If some $c\in[\lceil m/2\rceil+2,m]$ has $\chi(W_m\otimes W_m\otimes W_c)>m^{5/2}$, the bound holds. Otherwise S38220 gives, at every $c$ of that range, the hypothesis of the descent [[S37941]] with $\Phi=W_m\otimes W_m$, $a=m$, $g=c_0m^{1+\epsilon}$ (the descent only visits stages of that range), and S37941 gives $\chi(W_m^{\otimes3})\ge(\lfloor m/2\rfloor-1)c_0m^{1+\epsilon}$. Transfer: $\chi(D^n_3)\ge\chi(W_{\lfloor n/3\rfloor}^{\otimes3})$ ([[S34130]], as in [[S37943]]).

Same argument as [[S38097]], which is correct but whose hypothesis [[S38096]] is equivalent to $\chi(W_m^{\otimes3})\ge m^{2+\epsilon'}$ itself; this card is the reduction for the corrected, non-restating form.

## Evidence

`attacks/round57-layer-three/17-referee-13.md`, Section 1.7.

## History

- 2026-11-23 created in round 57 by the referee of line 13 (file 17).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
