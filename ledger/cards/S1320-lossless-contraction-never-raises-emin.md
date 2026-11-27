---
id: S1320
aliases: [S1320]
kind: lemma
title: lossless contraction - contracting ancillas with a stabilizer functional never raises e_min, and keeps rank-attaining spans when chi is kept
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0101, S0373]
assumes: []
concludes: []
related: [S0586, S1141, S0240, S0925, S0585, S1321]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [exchange, lattice, contraction, slice-and-lift, 0/1-target, round29]
lean:
statement_sha: c8aedcca93151b9c
---

## Statement

Let $\varphi\in(\mu_4\cup\{0\})^{2^k}$ be an unnormalised stabilizer state on $k$ qubits and $\Phi:\mathbb Q(i)^{2^{n+k}}\to\mathbb Q(i)^{2^n}$, $(\Phi t)(x)=\sum_{y\in\mathbb F_2^k}\varphi(y)t(x,y)$. Then (1) for every stabilizer state $s$ on $n+k$ qubits, $\Phi s=0$ or $\Phi s=\sigma s'$ with $s'$ an unnormalised stabilizer state on $n$ qubits and $\sigma\in\mathbb Z[i]\setminus\{0\}$; (2) for every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^{n+k}}$ and $t\in L_V$, $\Phi V$ is stabilizer-spanned, $\Phi t\in L_{\Phi V}$ and $e^{\min}(\Phi V,\Phi t)\le e^{\min}(V,t)$; (3) if $\chi(\Phi t)=\chi(t)$, then $\Phi$ maps every rank-attaining span $V$ of $t$ isomorphically onto a rank-attaining span of $\Phi t$ (a rank-attaining decomposition $t=\sum_lb_ls_l$ onto $\Phi t=\sum_l(b_l\sigma_l)s'_l$), and $e^{\min}(V,t)\ge e^{\min}(\Phi V,\Phi t)\ge e^{\min}(\Phi t)$; in particular $e^{\min}(t)\ge e^{\min}(\Phi t)$.

## Description

Generalises [[S0586]] (the case $\varphi=\delta_{y_0}$, a slice) to every stabilizer functional on the ancillas, in particular to the marginal $\varphi=\mathbf 1$. The point is that slices of $0/1$ vectors are $0/1$ but marginals are integral with arbitrary bounded values, so the lemma lets a $0/1$ target inherit the exchange depth of an integral vector whenever the contraction loses no rank ([[S1321]]). Proof: (1) write $\Phi$ as a Clifford on the ancillas followed by the slice $y=0$ and use [[S0373]](1); $\sigma\in\mathbb Z[i]$ because $\Phi s$ has entries in $\mathbb Z[i]$ and $s'$ has unit entries. (2) $\Phi(L_S(V))\subseteq L_S(\Phi V)$ by (1), and $e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$ ([[S0101]]). (3) $\chi(\Phi t)\le\dim\Phi V\le\dim V=\chi(t)$ forces equality. Dual form: a certificate $\psi$ of [[S0240]] for $\Phi t$ pulls back to the certificate $\psi\otimes\varphi$ for $t$.

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Lemma 2.3 (Section 2b) and Section 4(b).
- Referee check: `uv run --with numpy python scripts/r29_46_checks.py contract` (own enumerator): every contraction of every $4$-qubit stabilizer state by every stabilizer $\varphi$, for $(n,k)=(2,2),(3,1),(1,3)$ ($2.2\cdot10^6$, $2.2\cdot10^5$, $4.0\cdot10^7$ cases), is $0$ or $\sigma s'$ with $s'$ a stabilizer ray and $\sigma=i^a\varpi^h$, $h\ge0$; no exceptions.

Valuation bookkeeping (referee): with the unnormalised conventions of [[S0100]] the scalar is $\sigma=i^a\varpi^h$ with $|\sigma|^2=2^h$ (a stabilizer measurement probability is $0$ or $2^{-j}$), so $v(\sigma)\ge0$ and $\Phi(L_S(V))\subseteq L_S(\Phi V)$; this is why $e^{\min}$ cannot rise. It can drop: $t=(|0\rangle+|1\rangle)a$, $\varphi=(1,1)$, $\Phi t=2a$ is lossless and $e^{\min}(2a)=\max(0,e^{\min}(a)-2)$.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 1): (1) to (3) re-derived, normalisation and the scalar $\sigma=i^a\varpi^h$ made explicit, exhaustive check on $4$ qubits. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
