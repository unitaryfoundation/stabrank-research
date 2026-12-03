---
id: S45661
aliases: [S45661]
kind: theorem
title: a Barnes-Wall vector of squared norm 3/2 and extent 18/5 - its tensor powers force the BWX exponent C >= log(18/5)/log(3/2) = 3.159
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45660-bwx-exponent-floor
uses: [S45101, S42214, S2301]
related: [S45660, S45100, S45103, S43110, S43105]
proofs: [attacks/auto-S45660-bwx-exponent-floor/README.md#02-theorem]
referees: [attacks/auto-S45660-bwx-exponent-floor/referees.md#03-referee-s45661]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: fe1477553f1a4408
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Put $\omega=e^{i\pi/4}$, $|{+i}\rangle=(|0\rangle+i|1\rangle)/\sqrt2$ and $b_*=i\,|{+i}\rangle^{\otimes3}-\omega|000\rangle$. Then for every $m\ge1$, $b_*^{\otimes m}\in L_{3m}$, $\|b_*^{\otimes m}\|^2=(3/2)^m$ and $\xi(b_*^{\otimes m})=(18/5)^m$. Consequently, if there are $A\ge1$ and $C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$ (BWX, [[S45100]]), then $C\ge\log(18/5)/\log(3/2)=3.1591\ldots$.

## Description

**Proof** (`README.md#01-floor`, `#02-theorem`).
- $L_n\otimes L_m\subseteq L_{n+m}$, by induction from the recursive definition.
- $b_*\in L_3$, checked by one more step of that recursion.
- $b_*=-\omega S^{\otimes3}\overline{v_*}$ for the rank-2 vector $v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$ of [[S42214]]. So $\xi(b_*)=\frac{12}5\cdot\frac32$.
- Extent is multiplicative on products of states of at most three qubits (Bravyi et al., arXiv:1808.00128, Prop. 1).

**Consequences.**
- With [[S45103]], the Barnes–Wall route reaches EXT_3 ([[S43110]]) only if BWX holds with some $C\in[3.159,4]$, and the second goal [[S43105]] only with some $C\in[3.159,4.2635]$. This answers part of [[S45660]].
- The previous floor was $1+\log_2(12/5)=2.263$, from S42214 through S45103.

**Evidence on single vectors of $L_3$ (not part of the claim).**
- An exhaustive enumeration of $L_3$ up to $\|b\|^2\le2$ (shells $4320,61440,522720$) finds that the $3/2$ shell is one fingerprint class, of fidelity $5/12$.
- No vector there has a larger ratio $\log\xi/\log\|b\|^2$ (`bw_short.py`, SOCP, one extent per fingerprint class).
- Neither larger norms on three qubits nor lattice vectors that factor into non-lattice pieces are covered (README, Remarks).

## Evidence

Proof file above; script `attacks/auto-S45660-bwx-exponent-floor/bw_short.py`.

## History

- 2026-12-03 proved by agent B (claim S45660, run 57).
- 2026-12-03 refereed by a fresh-context referee (`03-referee-S45661.md`): Correct, no required fixes. Every membership, the identity $b_*=-\omega S^{\otimes3}\overline{v_*}$, the invariances, the use of arXiv:1808.00128 Prop. 1 and the value $3.15917$ were checked by hand. Optional fixes applied: closure under addition stated, both halves checked in Lemma 2, the computational evidence narrowed to single vectors and lattice products, the trivial bound $\xi\le8$ noted, and the BWX_flat remark marked conditional on PR 171. Status refereed.
