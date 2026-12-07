---
id: S46622
aliases: [S46622]
kind: theorem
title: reduction - WALK_qp (S46621) with constant c_1 gives SRE_qp (S42226) with every constant c > 4 c_1, through the qubit reduction for Psi_2 and the rotation-walk embedding; any c_1 > 0 gives superpolynomial approximate rank of T powers at error 2^(-lambda k)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42226-walk-reduction
uses: [S0001, S41400, S46620, S42227]
assumes: [S46621]
concludes: [S42226]
related: [S42080, S41800, S44140]
proofs: [attacks/auto-S42226-walk-reduction/README.md#01-agent-walks]
referees: [attacks/auto-S42226-walk-reduction/referees.md#03-referee-s46622]
superseded_by:
tags: [stabilizer-renyi, rotation-walks, reduction]
lean:
statement_sha: 973d2b0fcf73f260
---

## Statement

Say WALK$(A_1,c_1)$ holds if the inequality of [[S46621]] holds with the constants $A_1\ge1$ and $c_1>0$, without the restriction $c_1<\frac1{32\log_215}$.
1. If WALK$(A_1,c_1)$ holds, then every unit vector $f$, on any number of qubits, with $\chi(f)\le s$ and $s\ge2$ satisfies
$$\Psi_2(f)\ \ge\ \frac1{16s^4A_1}\,2^{-c_1(1+2\log_2s+\log_2\log_2(2s))^2}.$$
Hence for every $c>4c_1$ there is $A=A(A_1,c_1,c)\ge1$ with $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ for all unit $f$. In particular, a positive answer to [[S46621]] answers [[S42226]] positively: $c_1<\frac1{32\log_215}$ leaves room for some $c$ with $4c_1<c<\frac1{8\log_215}$.
2. If WALK$(A_1,c_1)$ holds for some $c_1>0$, then with $\lambda=\log_2\frac43$, for every $c>4c_1$ there is $A\ge1$ with $\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ge\sqrt{(\lambda k-\log_2(13A))/c}$ for every $k$ with $\lambda k>\log_2(13A)$.

## Description

**Converse.** S42226 at constant $c$ implies WALK at constant $c$, since a unit vector in the span of $L$ stabilizer states has rank at most $L$. So walks carry the whole difficulty of S42226, up to the factor $4$.

**Where the 4 comes from.** The qubit reduction pins $m=O(s\log s)$, and the embedding of [[S46620]](3) costs up to $m+1$ steps per transition. So $\log_2L\approx2\log_2s$, and the factor $4$ is the square of this $2$. Shortening the embedding inside cohesive classes would need a gluing lemma for $\Psi_2$ across far classes, which is not known.

**Constants of the frame route** (through [[S44140]](1), not part of the Statement). A frame with Gram eigenvalues in $[\lambda,\Lambda]$ gives $\Psi_2\ge\lambda^4/(|U|^3\Lambda^4)$. So frames of size $2^{A\log_2^2(2s)}$ with window $(\frac12,\frac32)$ reach the threshold of S42226 only if $A<\frac1{24\log_215}$.

**Proof** (`README.md#01-agent-walks`, Theorem A).
- The qubit reduction for $\Psi_2$ of [[S41400]](5) reduces to $m=\lfloor2(s-1)\log_2(2s)\rfloor$ qubits at a cost of $(2s)^{-4}$.
- [[S46620]](3) puts the terms on one walk of length $L\le2s^2\log_2(2s)$.
- Part 2 is [[S42227]](1) applied to part 1.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42226, run 95, PR 196).
- 2026-12-07 refereed by a fresh-context referee (`03-referee-S46622.md`): Correct. The referee checked:
  - that [[S41400]](5) at $q=2$ is exactly the qubit reduction used, with the same $m$ (its proof re-read);
  - that [[S42227]](1) needs only $c>0$;
  - the length bound, the constants, the converse and the frame constants.

  The required bookkeeping fix (the `proofs` anchor resolves after folding) is done in this PR. Optional fixes applied in the Statement: why "in particular" holds, $A\ge1$, and the range $\lambda k>\log_2(13A)$ in part 2. Status refereed.
