---
id: S45900
aliases: [S45900]
kind: theorem
title: Pauli descent on the Barnes-Wall lattice - for a Pauli Q, (I + eta R) P_- b lies in L_n with squared norm 2||P_- b||^2 and, for suitable R and eta, is strictly closer to b than ||b||; Paulis with |<b,Qb>| = ||b||^2 for 2^n - 1 values of Q force b to be a Gaussian-integer multiple of a lattice stabilizer vector
status: refereed
priority: high
date: 2026-12-04
round: attacks/auto-S45100-short-vectors
uses: [S45101]
related: [S45100, S45740, S45901]
proofs: [attacks/auto-S45100-short-vectors/README.md#02-pauli-descent]
referees: [attacks/auto-S45100-short-vectors/referees.md#05-referee-s45900]
superseded_by:
tags: [lattice, stabilizer-geometry]
lean:
statement_sha: 2bf58e1e491d4e9e
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]], $\varphi=1+i$, $0\ne b\in L_n$ and $N=\|b\|^2$. For a Hermitian Pauli $Q$ let $P_\pm=(I\pm Q)/2$, $t_\pm=2\|P_\pm b\|^2$ and $q_Q=\langle b,Qb\rangle$. Then:
1. $\varphi P_\pm b\in L_n$, so $t_\pm$ is $0$ or a squared norm of a nonzero vector of $L_n$; $t_++t_-=2N$ and $q_Q=(t_+-t_-)/2$.
2. For every Hermitian Pauli $R$ anticommuting with $Q$ and every $\eta\in\{\pm1,\pm i\}$, $p=(I+\eta R)P_-b$ lies in $L_n$, $\|p\|^2=t_-$, and $\|b-p\|^2=N-2\,\mathrm{Re}(\eta\langle P_+b,RP_-b\rangle)$.
3. If $P_+b\ne0\ne P_-b$, then some such $R$ and $\eta$ give $\|b-p\|^2<N$.
4. $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2$, the sum over the $4^n-1$ non-identity Hermitian Paulis up to sign.
5. If $|q_Q|=N$ for $2^n-1$ distinct non-identity $Q$, then $b=c\,s$ with $c\in\mathbb Z[i]$ and $s\in L_n$ a lattice phase of a unit stabilizer state; in particular $N$ is a sum of two integer squares.

## Description

**Proof** (`README.md#02-pauli-descent`).
- (1) $2=-i\varphi^2$ gives $\varphi P_-b=-(i/\varphi)(Q-I)b$, which lies in $L_n$ by [[S45101]](2), since $L_n$ is a $\mathbb Z[i]$-module.
- (2) With $s=\varphi P_-b$: $\varphi p=(1+\eta)s+\eta(R-I)s\in\varphi L_n$, since $1+\eta\in\varphi\mathbb Z[i]$. $R$ swaps the eigenspaces $V_\pm$ of $Q$, so $P_-b\perp RP_-b$.
- (3) The Paulis commuting with $Q$ act on $V_-$ as the full $(n-1)$-qubit Pauli group, so the vectors $RP_-b$ span $V_+$. Some inner product with $P_+b$ is nonzero; pick $\eta$ to rotate it into $|\arg|\le\pi/4$.
- (4) Parseval for the Hilbert–Schmidt basis $\{Q/2^{n/2}\}$ applied to $bb^*$.
- (5) The $Q$ are counted up to sign, as in part 4 (with $-I$ allowed the statement fails at $n=1$). $|q_Q|=N$ forces $Qb=\pm b$. The signed Paulis fixing $b$ form an abelian group $G\not\ni-I$, and its fixed space has dimension $2^n/|G|\ge1$. So $G$ consists of exactly the $2^n$ given elements and $b$ spans its fixed space. Rounding the coefficient against the lattice phase $s$ of [[S45101]](3) leaves a lattice vector of norm $<1$, which is $0$ by [[S45101]](1).

**Use.** Part 3 is a descent: from a Pauli whose halves are both nonzero it produces a lattice vector $p$ of norm $t_-$ that is strictly closer to $b$. With parts 4 and 5 and a norm gap, this classifies short shells ([[S45901]]).

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent B (claim S45100, run 81).
- 2026-12-04 refereed by a fresh-context referee (`05-referee-S45900.md`): Correct, no required fixes. All five parts were redone by hand, with checks at $n=1$. Optional fixes applied: the sign in part 1, the $\mathbb Z[i]$-module remark, part 5 counted up to sign with the fixer-group argument, and the norm identity in 2.1(c). Status refereed.
