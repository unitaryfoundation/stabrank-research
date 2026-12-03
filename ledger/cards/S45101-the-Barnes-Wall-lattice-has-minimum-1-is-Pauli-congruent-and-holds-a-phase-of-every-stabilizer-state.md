---
id: S45101
aliases: [S45101]
kind: theorem
title: the Barnes-Wall lattice L_n has minimum norm 1, satisfies QL in L and (Q-I)L in (1+i)L for every Pauli Q, and contains a unimodular multiple of every stabilizer state
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S39565-barnes-wall-reduction
uses: [S0001]
related: [S45100, S45102]
proofs: [attacks/auto-S39565-barnes-wall-reduction/README.md#01-lattice]
referees: [attacks/auto-S39565-barnes-wall-reduction/referees.md#03-referee-s45101]
superseded_by:
tags: [lattice, stabilizer-geometry]
lean:
statement_sha: 8b142f1c312c7b4a
---

## Statement

Let $\varphi=1+i$, $L_0=\mathbb Z[i]$, and for $n\ge1$ let $L_n=\{(a,a+\varphi c)/\sqrt2:\ a,c\in L_{n-1}\}\subset\mathbb C^{2^n}$. Here $(a,w)$ is the vector whose components with first bit 0 are $a$ and with first bit 1 are $w$. Then for every $n\ge0$:

1. every nonzero $b\in L_n$ has $\|b\|\ge1$, and $L_n$ is a lattice of $\mathbb Z$-rank $2^{n+1}$ spanning $\mathbb C^{2^n}$;
2. for every Hermitian Pauli operator $Q$ on $n$ qubits (sign $\pm1$), $QL_n\subseteq L_n$ and $(Q-I)L_n\subseteq\varphi L_n$;
3. for every unit stabilizer state $s$ on $n$ qubits there is $\omega\in\mathbb C$ with $|\omega|=1$ and $\omega s\in L_n$.

## Description

**Proof** (`01-lattice.md`). Each part is an induction on $n$ through the $(a,a+\varphi c)$ recursion.
- (1) If $a,w\ne0$, both halves have norm at least 1. If one half vanishes, the other is $\pm\varphi c$, of squared norm $2\|c\|^2$.
- (2) A case check over $Q_1\in\{I,X,Y,Z\}$ on the first qubit, using $2=\varphi\bar\varphi$ and $\bar\varphi=-i\varphi$.
- (3) A stabilizer state with both halves nonzero is fixed by some $X\otimes Q$ or $Y\otimes Q$. Then $t_1=\theta Qt_0$ with $\theta\in\{1,i\}$, and part 2 puts $(a,\theta Qa)/\sqrt2$ in $L_n$.

This is the Barnes–Wall lattice in a complex normalization. Its minimal vectors are known to be the stabilizer states up to phase (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck). Here the parts needed are proved directly. PR 156 (S45022, pending, named only) proves similar facts in another normalization.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S39565, PR 158).
- 2026-12-03 refereed: Correct (`03-referee-S45101.md`, fresh-context referee; every case of parts 1-3 rechecked, hand checks at n=1,2).
