---
id: S46300
aliases: [S46300]
kind: theorem
title: CAP_poly holds on stabilizer spans invariant under a Young subgroup whose blocks have at least max(300, 6 log2 n) qubits - capture at most 6 D^353 F^n, and a list bound charging each term to its block defects
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S42940-young-blocks
uses: [S0040, S43700, S43701]
related: [S42940, S44260, S43861, S43901, S41673]
proofs: [attacks/auto-S42940-young-blocks/README.md#3-capture-bounds-lists-and-cap_poly-for-h-invariant-spans]
referees: [attacks/auto-S42940-young-blocks/referees.md#02-referee-s46300]
superseded_by:
tags: [T-state, capture, approximate-rank, symmetric-subspace, lower-bound]
lean:
statement_sha: 6b0dbde4ad1cb7c6
---

## Statement

Let $F=\cos^2(\pi/8)$ and $t_n=|T\rangle^{\otimes n}$. Let $[n]=B_1\sqcup\dots\sqcup B_m$ with every block of size $L_b=|B_b|\ge\max(300,6\log_2n)$, and let $H=S_{B_1}\times\dots\times S_{B_m}$ act by permuting qubits. For a vector $s$ let $d_H(s)=\dim\mathrm{span}\{hs:h\in H\}$, and let the block defect $J_b(s)$ be the largest $j$ such that $s$ has a nonzero component of total spin $L_b/2-j$ on the qubits of $B_b$.

1. **Lists.** For all stabilizer states $s_1,\dots,s_k$ with span $V$,
$$\|P_Vt_n\|^2\le2e\,F^n\sum_{i=1}^k\prod_{b=1}^m\binom{L_b}{J_b(s_i)}^9\le2e\,F^n\sum_{i=1}^kd_H(s_i)^{352}.$$
2. **Young-invariant spans.** Every $H$-invariant subspace $W$ spanned by stabilizer states, with $D=\dim W$, has $\|P_Wt_n\|^2\le6\,D^{353}F^n$.

## Description

Part 2 is CAP_poly ([[S42940]]) with $A=6$, $C=353$ on Young-invariant stabilizer spans with blocks of logarithmic size, uniformly in $n$. With one block it is the permutation-invariant case (S43701 for one orbit), with a worse exponent. The class contains tensor products of symmetric spans over the blocks. It also contains orbit spans of states entangled across blocks. The exponent is not optimised.

**Proof** (`01-agent-young.md`, sections 0 to 3).
- *Contraction.* $\|P_Vt_n\|\le\|P_{\Pi_HV}t_n\|$, since $\Pi_H$ is a projector fixing $t_n$.
- *Blockwise [[S43700]] (Lemma 1.1).* Its proof uses only correlators of the global state and singlet projectors inside one set of qubits, so it holds in every block at once, however the blocks are entangled. A block of defect $J\le L/64$ has a Pauli $\sigma_b$ and all but $8J$ qubits on which $+\sigma_x\sigma_y$ stabilizes.
- *Mean against maximum (Lemmas 1.2, 1.3).* For a stabilizer state the mean block defect is at least $\frac{63}{2048}$ of the largest. With concavity of $\log\binom Lj$ and Schur–Weyl for $H$ ($f_j\ge\binom Lj^{5/6}$), one isotypic component carries all block defects at once: $\prod_b\binom{L_b}{J_b(s)}\le d_H(s)^{39.1}$.
- *Gram floor (Lemma 2.2).* Per block, the Dicke states in the X, Y and Z bases with weight within $L/20$ of $0$ or $L$ have Gram floor at least $1-2^{-0.18L}$ (mutual unbiasedness, Gershgorin). The floor of the product system is the product of the block floors, so basis patterns cost no factor $3^m$. Blocks of size $6\log_2n$ keep the product at least $\frac12$.
- *Overlaps.* They factor over blocks. A good block of defect $J\ge1$ contributes at most $\binom LJ^9F^L$, a block of defect $0$ at most $(1+2\cdot0.6^L)F^L$, and a bad block (defect above $L/160$) at most $4\le\binom LJ^6F^L$.

**Limits.**
- *Constant blocks (Prop. 4.1).* For constant block size the class contains repetition-code encodings of all stabilizer spans, where CAP_poly for $T$ is equivalent to CAP_poly for a non-stabilizer qubit state of fidelity $1/(1+\rho^L)$. So some $\Omega(\log n)$ block size is needed by any symmetrisation proof.
- *Typical states.* They have block defects near $L_b/2$, so part 1 says nothing about general spans.

## Evidence

Proof file above, by a fresh-context agent. Agent B checked it line by line: Lemmas 0.1-0.4, 1.0-1.3, 2.1-2.2 and Theorem 3.1 with all constants.

## History

- 2026-12-04 proved by agent B (claim S42940, run 89, PR 188, ids S46300-S46339).
- 2026-12-04 refereed by a fresh-context referee (`02-referee-S46300.md`): Correct. The required fixes are wording or arithmetic, all applied in the proof file:
  - R1: "at least one" correlator equals $+1$ on a triplet pair.
  - R2: $\log_2(1/F)=0.22845$; the bad-block bound now reads $2+0.22845L\le6\cdot0.041878L$ for $L\ge88$.
  - R3: $\epsilon_b=0$ on blocks with no good term; $n\ge300$ is implied by the block size.
  - R4: the file of Lemma 3 is named.

  Status refereed.
