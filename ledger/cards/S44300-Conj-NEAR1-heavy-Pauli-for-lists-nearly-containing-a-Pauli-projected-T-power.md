---
id: S44300
aliases: [S44300]
kind: conjecture
title: Conj NEAR1 - lists of m^(2+eps) stabilizer states capturing 3/4 of a Pauli-projected T^m have a Pauli fixing m^(1+eps) terms at mass cost 1/4
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S43620-symmetric-esr
uses: [S0040]
assumes: []
concludes: []
related: [S43620, S43380, S43381, S42132, S40641]
proofs: []
referees: []
superseded_by:
tags: [conjecture, capture, approximate-rank, T-state, open]
lean:
statement_sha: a64d8a32cce0d6e5
---

## Statement

Let $v=|T\rangle^{\otimes m}$. For a signed Pauli $g$ put $Q_g=\frac{I-g}2$. For a list $L$ of stabilizer states let $f_g(L)$ be the number of terms $s$ with $gs=s$. A projected target is a vector $x=Q_{g_j}\cdots Q_{g_1}v$ with $j\ge0$ and signed Paulis $g_1,\dots,g_j$ on $m$ qubits.

There are $\epsilon>0$ and $c_0>0$ such that for all sufficiently large $m$ the following holds. Let $x$ be a projected target with $\|x\|^2\ge2^{-c_0m}$, and let $L$ be a list of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits whose span $V$ satisfies $\|x-P_Vx\|^2\le\frac14\|x\|^2$. Then there is a signed Pauli $g$ with $f_g(L)\ge m^{1+\epsilon}$ and $\langle x|g|x\rangle\le\frac12\|x\|^2$.

## Description

NEAR1 is a heavy-Pauli statement, like MC ([[S43380]]), but restricted to lists that nearly contain their target. It implies ESR ([[S43620]]) through [[S44301]]: the descent of [[S43381]] is run with a moving target $x_{j+1}=Q_gx_j$. The absolute error then never grows, so about $cm/2$ halvings are affordable at error $2^{-cm/2-1}$.

Necessary condition: no list of fewer than $m^{1+\epsilon}$ terms captures $\frac34$ of a projected target of mass at least $2^{-c_0m}$.
- For single terms this holds when $c_0<\log_2(1/\cos^2\frac\pi8)$.
- For $x=v$ it holds by the Sinha-Lovitz bound.

The lists without a heavy Pauli that stopped earlier descents (the compressed chain [[S40641]]) capture too little of $v$ to meet the hypothesis at $x=v$. Notes: `attacks/auto-S43620-symmetric-esr/README.md#03-near-one-remarks`.

## Evidence

None beyond the remarks above.

## History

- 2026-12-03 stated by agent C (claim S43620, PR 135, ids S44300-S44339).
