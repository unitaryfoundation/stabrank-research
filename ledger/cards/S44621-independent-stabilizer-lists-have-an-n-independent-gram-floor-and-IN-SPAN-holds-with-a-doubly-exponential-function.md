---
id: S44621
aliases: [S44621]
kind: theorem
title: every linearly independent list of k stabilizer states has Gram lambda_min >= c(k) = 2^(-O(k log k (2k)^(k(k-1)))), independent of n; so IN-SPAN holds with an n-independent doubly exponential function
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-n-independent-floor
uses: [S44620]
related: [S43822, S43823, S40887, S43742, S2301]
proofs: [attacks/auto-S43822-n-independent-floor/README.md#01-floor]
referees: [attacks/auto-S43822-n-independent-floor/referees.md#03-referee-s44621]
superseded_by:
tags: [conditioning, superspace]
lean:
statement_sha: e704e27eb0b3b291
---

## Statement

Let $c(1)=1$ and, for $k\ge2$,
$$c(k)=\tfrac12\,k^{-5k/2}\,2^{-6k\log_2(2k)\,(2k)^{k(k-1)}}.$$

1. For every $n$ and every linearly independent list of $k$ unit stabilizer states on $n$ qubits, the Gram matrix has $\lambda_{\min}\ge c(k)$.
2. For every $n$ and every subspace $W$ spanned by $k\ge1$ unit stabilizer states, some sublist of the spanning list is a basis of $W$ with Gram $\lambda_{\min}\ge c(k)$, and every unit $u\in W$ has $|\langle s|u\rangle|^2\ge c(k)/k$ for some unit stabilizer state $s$ lying in $W$.

## Description

**Proof** (`attacks/auto-S43822-n-independent-floor/README.md#01-floor`, Theorem 3 and Corollary 4).
- Among the $\binom k2$ distances $D_{ij}$ of [[S44620]], pigeonhole a scale gap $(T_t,T_{t+1}]$ that holds none of them, with $T_{t+1}=4k^2T_t+6k\log_2(2k)$.
- Cluster by $D\le T_t$. By the triangle inequality, clusters have diameter at most $(k-1)T_t$, and cross-cluster overlaps are below $2^{-T_{t+1}/2}$.
- [[S44620]](3) bounds each block. Weyl's inequality absorbs the cross terms.
- Part 2 takes a maximal independent sublist; then $\|G c\|^2\ge\lambda_{\min}c^*Gc$.

**What it says.**
- [[S43822]] (IN-SPAN) holds with the $n$-independent function $c(k)$ in place of $A^{-1}k^{-C}$. The basis can even be taken from the given spanning list.
- The open part of IN-SPAN is therefore purely quantitative: polynomial against doubly exponential.
- Before this, the $n$-independent conditioning bounds in the ledger were for superspaces ($\tau_{\rm stab}$ of [[S40887]]), and the extent bound [[S2301]] goes through code states outside the span.

**Where it is lossy.** Lemma (3) of [[S44620]] is singly exponential at bounded diameter. The second exponential comes only from lists whose distances grow geometrically with ratio about $k^2$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 144); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44621.md`: Correct, with no required fixes.
  - It checked the pigeonhole, the cluster diameters, the cross-cluster entries, the integer $\Delta$ and monotonicity in $m$, the Schur-test bound and Weyl's inequality.
  - It checked the recursion for every $k\ge2$, the constant $c(k)$ and its monotonicity, and Corollary 4, including $d=1$ and pairs with $D=0$.
  - Its optional fixes are applied in the proof file: the factor $2k(k-1)/(4k^2-1)$, the floor and monotonicity spelled out, the Schur test named, and $D=0$ noted.
  - Status set to refereed.
