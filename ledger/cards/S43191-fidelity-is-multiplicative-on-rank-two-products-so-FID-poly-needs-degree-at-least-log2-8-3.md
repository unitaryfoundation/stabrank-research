---
id: S43191
aliases: [S43191]
kind: theorem
title: fidelity is multiplicative on tensor products of rank-two vectors; (|0000> - |++++>)^L has rank at most 2^L and fidelity (3/8)^L, so FID_poly needs degree C >= log2(8/3) = 1.415 and S_opt(k) >= (3/8) k^(log2(8/3))
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43021-rank-two-fidelity
uses: [S43190, S0001, S0040, S2301]
related: [S43021, S42214, S42120, S42221, S42122, S43105, S41480]
proofs: [attacks/auto-S43021-rank-two-fidelity/README.md#02-multiplicativity-and-degree-floor, "literature: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128, Theorem 5, Corollaries 1, 3, 4, Lemma 11"]
referees: [attacks/auto-S43021-rank-two-fidelity/referees.md#03-referee-s43190-s43191]
superseded_by:
tags: [fidelity, rank-extent, lower-bound, barrier, multiplicativity]
lean:
statement_sha: a63e91573cc7c08d
---

## Statement

Let $F$ be the stabilizer fidelity of [[S0040]], $\chi$ the stabilizer rank of [[S0001]], $\xi$ the stabilizer extent of [[S2301]], and $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$.
1. If $f_1,\dots,f_L$ are nonzero vectors (on any numbers of qubits) with $\chi(f_j)\le2$, then $F(f_1\otimes\cdots\otimes f_L)=\prod_jF(f_j)\ge(3/8)^L$.
2. For $w=|0^4\rangle-|{+}^4\rangle$ and every $L\ge1$: $\chi(w^{\otimes L})\le2^L$, $F(w^{\otimes L})=(3/8)^L$ and $\xi(w^{\otimes L})\ge(8/3)^L\|w\|^{2L}$.
3. If $F(v)\ge A^{-1}\chi(v)^{-C}$ for all nonzero $v$ (a positive answer to [[S43021]]), then $C\ge\log_2\frac83=1.41504\ldots$. Moreover $\mathcal S_{\rm opt}(k)\ge\frac38\,k^{\log_2(8/3)}$ for every $k\ge1$.

## Description

What it says.
- The fidelity floor of rank-2 vectors ([[S43190]]) is above $1/4$, so every rank-2 vector is stabilizer-aligned in the sense of Bravyi, Browne, Calpin, Campbell, Gosset and Howard (arXiv:1808.00128, Section 6.2). Their Theorem 5 and Corollary 1 then make fidelity multiplicative on such products.
- The extremal state $w$ gives degree floors of $\log_2(8/3)$:
  - for the fidelity question [[S43021]], the previous floor was 1 (Kerdock, [[S41480]](1));
  - for the rank-extent question [[S42120]], the previous floor was $\log_2(12/5)=1.263$ ([[S42214]]).
- Corollary 3 of the same paper (all states of at most 3 qubits are aligned) is checked here. It makes the fidelity floor $\log_2(12/5)$ of $v_*^{\otimes m}$ unconditional, which earlier pull requests recorded as recalled but unchecked.

Calibration for the goal [[S43105]]. A fidelity bound of degree $C$ gives $c_T\ge\theta/C$, with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $C\le3.26$. So the window for a fidelity route to $0.07$ narrows to $[1.415,3.26]$, but does not close.

Meaning for adversaries. Tensor powers of an aligned state $\psi$ (one with $F\ge1/4$, or of at most 3 qubits) have degree $\log_2(1/F(\psi))/r(\psi)$, with $r$ the amortised rank rate. This is bounded only if $r(\psi)>0$, which is open in general: for $|T\rangle$ it rests on the unchecked import behind S43103. So this card does not exclude adversaries built from aligned products.

Proof: `attacks/auto-S43021-rank-two-fidelity/README.md#02-multiplicativity-and-degree-floor`, Theorem 2.1. It uses [[S43190]] and arXiv:1808.00128, Theorem 5, Corollaries 1, 3 and 4, and Lemma 11 (proofs read).

Does not move [[S41800]] or [[S43105]].

## Evidence

`attacks/auto-S43021-rank-two-fidelity/README.md#02-multiplicativity-and-degree-floor`.

## History

- 2026-12-02 created by agent A (claim PR #107, ids S43190-S43229).
- 2026-12-02 refereed by a fresh-context referee: Correct with minor fixes (`attacks/auto-S43021-rank-two-fidelity/referees.md#03-referee-s43190-s43191`). The paper's Definition 9, Theorem 5, Corollaries 1, 3 and 4 and Lemma 11 were checked against the published PDF. Lemma 9 and Corollary 2 of the paper, quoted from Bravyi, Fattal and Gottesman, were not re-checked. Fix applied: the remark that aligned products cannot give adversaries now carries its condition, a positive amortised rank rate, which is open.
