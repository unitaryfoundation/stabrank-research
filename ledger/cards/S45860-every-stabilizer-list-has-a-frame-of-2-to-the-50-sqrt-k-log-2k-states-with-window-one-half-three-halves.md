---
id: S45860
aliases: [S45860]
kind: theorem
title: Every list of k unit stabilizer states has a frame of at most 2^(50 sqrt(k) log2(2k)) unit stabilizer states with Gram eigenvalues in [1/2, 3/2], uniformly in n - heavy Pauli splits are lossless and far classes glue
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S44101-heavy-splits
uses: [S0001, S44620, S45180, S45300]
assumes: []
concludes: []
related: [S44101, S43742, S45301, S45700, S2301, S39565, S44102, S45420, S43860]
proofs: [attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames]
referees: [attacks/auto-S44101-heavy-splits/referees.md#02-referee-s45860]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, extent, NORM-BASED]
statement_sha: 092ac34eb1f7937a
---

## Statement

Let $k\ge1$. Every list $X$ of at most $k$ unit stabilizer states on $n$ qubits, for any $n\ge1$, has a list $U$ of unit stabilizer states on $n$ qubits with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$, $|U|\le2^{50\sqrt k\,\log_2(2k)}$, and every eigenvalue of the Gram matrix of $U$ in $[\frac12,\frac32]$.

## Description

**Proof** (`attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames`). A recursion on the number of logical qubits $m$.
- *Splits are free* (Lemma 1). For a Pauli $P$, the eigenspaces of $P$ are orthogonal codes on $m-1$ logical qubits, so frames of the two projected lists glue with a block-diagonal Gram matrix. Factoring out common stabilizers is free for the same reason.
- *Heavy vectors* (Lemmas 2 and 3). Merge the Lagrangians at threshold $T=10\log_2(2k)+12$ as in [[S45180]]. Every node $Q$ of the merge tree has $\mathrm{codim}\,K_Q\le(|Q|-1)T$, by Lemma C of [[S45180]]. If the merge ends with one class and the Lagrangians have no common vector, a node with more than $m/(2T)$ Lagrangians still has $K_Q\ne0$, so some Pauli fixes at least $m/(2T)$ of the states.
- *Far classes glue* (Lemma 4, Lemma 3 of [[S45300]] at threshold $T$). Each gluing widens the window by at most $\frac32k^{3/2}2^{-T/2}$, and a path meets at most $kT$ gluings.
- *Count*. Stop at $m\le\mu\approx2\sqrt{kT\log_2(kT)}$ with an orthonormal basis of $2^m$ states. Above $\mu$, each split removes more than $\mu/(4T)$ states from one side, and Pascal's rule bounds the leaves by $2^\mu k\binom{kT}{\le4kT/\mu}$.

NORM-BASED.

**What it says.** HF_qp ([[S44101]]) and HF ([[S43742]]) hold with $2^{O(\sqrt k\log k)}$ in place of a quasi-polynomial or polynomial, with window $[\frac12,\frac32]$, for every list. The best carded general frame bound before was $2^{O(k\log k)}$ ([[S45180]] with $L\le k$). Through the frame inequality $\xi(v)\le|U|/\lambda_{\min}$ it gives $\log_2\mathcal S_{\rm opt}(k)\le50\sqrt k\log_2(2k)+1$, within a factor $\sqrt{\log k}$ of [[S2301]](3).

**What it does not say.** It stays at the exponent $\frac12$, so it does not give EXT_gamma ([[S39565]]). Lemma 3 certifies an absolute number $m/(2T)$ of eigenstates per split. A fraction $1/\mathrm{polylog}(k)$ of the list at every split would give HF_qp by the same count. That fails, heuristically, for lists clustered near one Lagrangian, which thickening ([[S45420]]) handles.

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent E (claim S44101, run 74); awaiting a referee.
- 2026-12-04 fresh-context referee `02-referee-S45860`: Correct, no required fixes. It re-derived Lemmas 1 to 4, the procedure's case hypotheses, the depth and window inductions, $2^{T/2}\ge3k^{5/2}T$, the Pascal step and the final arithmetic, and checked small cases. Optional clarifications applied: one fixed merge run per node; classes with one Lagrangian give single rays. The $\mathcal S_{\rm opt}$ consequence in the Description is outside the Statement and was not refereed. Status refereed.
