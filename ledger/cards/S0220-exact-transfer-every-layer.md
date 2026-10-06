---
id: S0220
aliases: [S0220]
kind: theorem
title: exact transfer for every layer: chi(D^n_k) <= chi(T^(28n)) for all 0 <= k <= n
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004]
related: [S0043, S0042, S0023, S0045]
proofs: [attacks/round25-exchange/07-referee-S0043.md]
referees: []
superseded_by: S0302
tags: [Dicke, transfer, T-state, exact]
statement_sha: 2b222a406434e7ab
---

## Statement

For every $n\ge1$, every $0\le k\le n$ and every $m\ge28n$: $\chi(D^n_k)\le\chi(T^{\otimes m})$.

## Description

The exact transfer [[S0043]] for every Dicke layer at once, with an explicit constant and a $k$-independent circuit. Proof (round-25 referee file, Theorem 4.1): a carry-save adder tree of $n-\lfloor\log_2n\rfloor-1$ full adders and at most $\lfloor\log_2n\rfloor$ half adders computes the binary weight $|x|$ of the data register reversibly with fewer than $2n$ Toffolis and at most $n-1$ clean ancillas; apply it to $|+\rangle^{\otimes n}|0\rangle$, project the weight register onto the binary expansion of $k$ (a product of Pauli projectors), and uncompute with the inverse circuit. The result is exactly $2^{-n/2}\mathbf 1_{\Lambda_k}\otimes|0\rangle$. Each of the $<4n$ Toffolis is Clifford$+7T$ exactly, and each $T^{\pm1}$ gate is realised by a CNOT onto a fresh $|T\rangle$ followed by the Pauli projector $|0\rangle\langle0|$ on the magic qubit, which gives exactly $2^{-1/2}T$ with no correction. The whole construction is one fixed linear map built from Cliffords and Pauli projections applied to $|+\rangle^{\otimes n}|0\rangle\otimes|T\rangle^{\otimes m}$, $m<28n$; replacing $|T\rangle^{\otimes m}$ by a stabilizer state gives a stabilizer state or $0$, so by linearity $\chi(\mathbf 1_{\Lambda_k}\otimes|0\rangle)\le\chi(T^{\otimes m})$, and dropping the fixed $|0\rangle$ factor does not change $\chi$. Monotonicity of $\chi(T^{\otimes m})$ in $m$ gives every $m\ge28n$.

Why it matters: an exact super-quadratic bound at any layer, fixed or growing with $n$, including $k=n/2$, gives $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ with no log loss and no robustness ([[S0023]] from [[S0045]]). With the one-line converse $\chi(T^{\otimes n})\le(n+1)\max_k\chi(D^n_k)$ (from $T^{\otimes n}=2^{-n/2}\sum_k\omega^k\mathbf 1_{\Lambda_k}$, referee file Prop 8.1) the Dicke family and the magic state are equivalent for exponential growth: Bravyi--Gosset holds iff some Dicke layer has exponential rank, and $c_T\le c_{\mathrm{sym}}\le28c_T$ for the Dicke paper's two exponents. The constant $28$ can be lowered to $4$ with the Jones/Gidney 4-$T$ AND gadget (literature; not re-derived, so not in the statement). Whether the postselected $T$-count of $\mathbf 1_{\Lambda_k}$ can be sublinear is open (referee file Question 6.3); a sublinear count would amplify every transferred exponent.

## Evidence

`attacks/round25-exchange/07-referee-S0043.md` §3 (explicit circuits and counts), §4 (Theorem 4.1), §8 (Prop 8.1, the converse). Paper item: add to the Dicke draft's transfer section together with [[S0043]].

## History

- 2026-10-02 created in round 25 by agent 07 (referee of S0043), with a full proof in the referee file.
- 2026-10-03 deprecated, superseded by [[S0302]]: the statement is correct, and follows from S0302 ($4n-4\le28n$ and monotonicity of $\chi(T^{\otimes m})$ in $m$). Dependent [[S0221]] re-pointed to S0302.
