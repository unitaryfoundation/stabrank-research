---
id: S44500
aliases: [S44500]
kind: conjecture
title: Conj NEARF - lists of at most 2^(c1 m) stabilizer states capturing 3/4 of a Pauli-projected T^m have a Pauli fixing a constant fraction of the terms at mass cost 1/4
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S41583-fractional-near-descent
uses: [S0040]
assumes: []
concludes: []
related: [S41583, S43381, S43380, S40641]
proofs: []
referees: []
superseded_by:
tags: [conjecture, capture, approximate-rank, T-state, open]
lean:
statement_sha: 068c38ddef824cdf
---

## Statement

Let $v=|T\rangle^{\otimes m}$. For a signed Pauli $g$ put $Q_g=\frac{I-g}2$. For a list $L$ of stabilizer states let $f_g(L)$ be the number of terms $s$ with $gs=s$. A projected target is a vector $x=Q_{g_j}\cdots Q_{g_1}v$ with $j\ge0$ and signed Paulis $g_1,\dots,g_j$ on $m$ qubits.

There are constants $0<\alpha<1$, $c_0>0$ and $c_1>0$ such that for all sufficiently large $m$ the following holds. Let $x$ be a projected target with $\|x\|^2\ge2^{-c_0m}$, and let $L$ be a nonempty list of at most $2^{c_1m}$ stabilizer states on $m$ qubits whose span $V$ satisfies $\|x-P_Vx\|^2\le\frac14\|x\|^2$. Then there is a signed Pauli $g$ with $f_g(L)\ge\alpha|L|$ and $\langle x|g|x\rangle\le\frac12\|x\|^2$.

## Description

NEARF asks for a Pauli that fixes a constant fraction of a list, but only for lists that nearly contain a Pauli-projected $T^{\otimes m}$. It implies TE ([[S41583]]) through [[S44501]], and hence the goal [[S41800]] through [[S41584]].

The mechanism is a descent in which the target moves with the list:
- the target becomes $Q_gx$ and the list is projected by Lemma 1 of the proof of [[S43381]];
- the absolute error never grows;
- so about $cm/2$ steps fit at error $2^{-cm/2-1}$, each removing a fraction $\alpha$ of the list.

What is known about the statement:
- It can hold only with $c_0<\log_2(1/\cos^2\frac\pi8)$; see the proof file, Remark 2.
- MC ([[S43380]]) asks for a heavy Pauli in every list of non-negligible capture. NEARF asks only about lists that capture $\frac34$ of their target.
- The list without heavy Paulis, the compressed chain [[S40641]], captures too little of $v$ to meet the hypothesis at $x=v$.
- PR 135 (pending) proves the polynomial analogue, heavy Paulis fixing $m^{1+\epsilon}$ terms, implies the weaker ESR.

**Caveat: NEARF is at least as strong as exponential approximate rank at constant error.** This was observed by the referee of [[S44501]] and is not carded. Pad any list that captures $\frac34$ of $v$ with random stabilizer states up to $2^{c_1m}$ terms. Every Pauli fixes few padding terms, so NEARF at $x=v$ already gives $\chi_{1/2}(T^{\otimes m})\ge(\alpha-o(1))2^{c_1m}$. That is stronger than the goal and needs $c_1\le\log_2(1/\cos^2\frac\pi8)$. So NEARF is not an easier route to TE: the fractional heavy-Pauli condition must be restricted to unpadded lists before it can be weaker. See the proof file, Remark 3.

## Evidence

None. Proof file of the reduction: `attacks/auto-S41583-fractional-near-descent/README.md#01-nearf-implies-te`.

## History

- 2026-12-03 stated by agent C (claim S41583, PR 140, ids S44500-S44539).
