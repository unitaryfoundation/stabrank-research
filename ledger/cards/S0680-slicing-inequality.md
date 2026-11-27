---
id: S0680
aliases: [S0680]
kind: lemma
title: slicing inequality a_max(V) <= max over the two slices + slicing cost; cost 0 for Z_j-invariant V
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0373, S0543]
assumes: []
concludes: []
related: [S0563, S0681, S0682]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, 2-adic, exchange, qubits, slicing]
lean:
statement_sha: 63d050b9b9028d9d
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned, $j$ a qubit, $\pi_c$ the restriction to $\{x_j=c\}$ viewed on $n-1$ qubits, $V_c=\pi_cV$, and $W_j=V+Z_jV=V_0\otimes\delta_0\oplus V_1\otimes\delta_1$. Then $V_0,V_1,W_j$ are stabilizer-spanned, $a_{\max}(W_j)=\max(a_{\max}(V_0),a_{\max}(V_1))$, and with $c_j(V)$ the exponent of $(L_S(W_j)\cap V)/L_S(V)$,
$$a_{\max}(V)\le\max\big(a_{\max}(V_0),a_{\max}(V_1)\big)+c_j(V),\qquad c_j(V)\le a_{\max}(V).$$
If $Z_jV=V$ then $W_j=V$, $c_j(V)=0$ and $a_{\max}(V)=\max_ca_{\max}(V_c)$.

## Description

The induction-on-qubits frame for Question 3.7 of round 28 route 01. Slices of stabilizer states are stabilizer states or $0$ (S0373(1)), so $L_S(W_j)=L_S(V_0)\otimes\delta_0\oplus L_S(V_1)\otimes\delta_1$ and $L_{W_j}$ splits the same way; then $\varpi^{a_{\max}(W_j)}L_V\subseteq L_S(W_j)\cap V$. The whole difficulty sits in the cost $c_j$: it is a cancellation across the cut in the dual certificate (S0240). The diagonal case of S0563 costs $0$, not $2$. S0681 shows the cost is not bounded by $2$ even at the best qubit.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Definition 1.0, Lemma 1.1, Section 2.1.

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0680: $W_j$ identity, finiteness of the cost module, the inequality, $c_j\le a_{\max}$, the $Z_j$-invariant case and agreement with S0563 re-derived). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
