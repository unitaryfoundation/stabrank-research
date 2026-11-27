---
id: S37976
aliases: [S37976]
kind: conjecture
title: Conj NS(eta) - some optimal decomposition of W_m (x) W_m (x) W_m has mean third-block slice multiplicity at most m^(1/5 - eta); implies chi(W_m^(x)3) >= m^(2+eta-o(1)) and S0622 at k = 3
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37977, S37973, S37942, S37881, S37940, S37700, S37385, S0622, S0321, S0318]
proofs: []
referees: []
superseded_by:
tags: [third-layer, W-state, structure, slice-count, existence-form, open]
lean:
statement_sha: a38e6f7d38bbee20
---

## Statement

For a stabilizer state $t$ on blocks $A,B,C$ of $m$ qubits each let $J_t=\{k\in C:\langle e_k|_Ct\ne0\}$. NS$(\eta)$: there is $m_0$ such that for every $m\ge m_0$ some set $T$ of $\chi(W_m\otimes W_m\otimes W_m)$ stabilizer states with $W_m^{\otimes3}\in\operatorname{span}T$ satisfies $\sum_{t\in T}|J_t|\le m^{1/5-\eta}\,|T|$.

## Description

The natural target of the exchange line: minimize the potential $\Psi(T)=\sum_t|J_t|$ over optimal decompositions. NS$(\eta)$ for some $\eta>0$ gives the superquadratic third layer with no move at all ([[S37977]]): the slice count forces $\sum_t|J_t|\ge m\,\gamma(m,m)\ge m^{11/5-o(1)}$ for every decomposition. With a better second layer $\gamma(m,m)\ge m^\beta$ the threshold $m^{1/5-\eta}$ becomes $m^{\beta-1-\eta}$.

Restatement check. (i) No lower bound on $\chi$ implies NS: a lower bound says nothing about which slices the terms of an optimal decomposition meet. (ii) NS implies a superquadratic bound, so it is not vacuous. (iii) It holds with multiplicity $2$ wherever the product decomposition of $W_m^{\otimes3}$ is optimal, and it is not contradicted by the spread decompositions [[S37940]] (multiplicity $2$) or by the $(3,3)$ block identity (multiplicity $\le3$). (iv) It does not collapse to the increment law or to ESM ([[S37942]]): it implies neither stagewise statement and is implied by neither. (v) Its negation is forced for every optimal decomposition whenever $\chi(W_m^{\otimes3})\le m^{2+\eta}$ ([[S37973]](d)): NS says exactly that the goal is not blocked by an adversary all of whose optimal decompositions are polynomially wide. A universal form (every optimal decomposition narrow) is not refuted by any known decomposition, but the existence form is all that is needed.

What a proof needs: an exchange that lowers $\Psi$ at fixed size, i.e. a sub-web $U$ of wide terms (meeting $\ge3$ slices, hence carrying odd-weight junk on $\mathbb F_2^{J_t}$ that cancels against other terms) whose sum has an optimal decomposition by narrower terms. The $(3,3)$ block identity is a wide optimal configuration that cannot be narrowed: by [[S0321]] every optimal decomposition of $W_3\otimes W_3$ is one of its two forms, $\frac12(u\otimes u+v\otimes v)-j\otimes j$ or $\frac12(u\otimes v+v\otimes u)+j\otimes j$ ($u,v=W_3\pm j$, $j=|111\rangle$), so it contains two terms meeting all three slices of each block, while the narrow product needs $4>3$ terms. This is the local obstruction at constant size; NS asks that such configurations stay a polynomially small part of $\Psi$ in some optimal decomposition.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 2.3(b).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: pair-slice Cauchy-Schwarz ([[S40449]]) proves non-NORM-BASED RMS slice multiplicity >= m^((1-eps)/2)/sqrt(2) in at least two blocks when chi(W_m^(x3)) <= m^(2+eps), but does not prevent a sparse set of wide terms carrying the second moment while keeping mean multiplicity <= m^(1/5 - eta).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **partial**: geometric-bucketed thin-frame local closure ([[S40726]]) extends unconditional high-junk-excess pinning at layer 3 up to chi(W_m^(x)3) <= m^(13/10-o(1)) (forcing Omega(m^4 gamma^2 / chi^4) terms with large block-A junk excess), but stays below m^(4/3) and does not rule out wide decompositions near m^2.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
