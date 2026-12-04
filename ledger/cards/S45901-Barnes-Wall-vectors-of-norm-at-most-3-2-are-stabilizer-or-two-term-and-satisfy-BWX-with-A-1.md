---
id: S45901
aliases: [S45901]
kind: theorem
title: every Barnes-Wall vector of squared norm 1 is a stabilizer vector and every one of squared norm 3/2 is two-term, for every n; so the 3/2 shell is v_*, its conjugate or |0000>-|++++> up to Cliffords, and BWX holds with A = 1 and C = log4/log(3/2) on products of lattice vectors of norm at most 3/2
status: refereed
priority: high
date: 2026-12-04
round: attacks/auto-S45100-short-vectors
uses: [S45900, S45101, S45740, S45741, S2301]
related: [S45100, S45743, S45660]
proofs: [attacks/auto-S45100-short-vectors/README.md#03-short-shells]
referees: [attacks/auto-S45100-short-vectors/referees.md#06-referee-s45901]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: eb0d2664d2392094
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]], $\xi$ the stabilizer extent of [[S2301]], and use "stabilizer vector" and "two-term vector" as in [[S45740]]. For every $n\ge0$ and every $b\in L_n$:
1. if $\|b\|^2=1$, then $b$ is a stabilizer vector;
2. if $\|b\|^2=3/2$, then $b=p+r$ with $p,r\in L_n$ stabilizer vectors. Hence there are a Clifford $U$, $|\theta|=1$ and $k\in\{3,4\}$ with $Ub=\theta\,v\otimes|0^{n-k}\rangle$ and $v\in\{v_*,\overline{v_*},b_0\}$, and $\xi(b)\in\{18/5,4\}$;
3. if $b=b_1\otimes\cdots\otimes b_m\ne0$ with each $b_j\in L_{n_j}$ of squared norm at most $3/2$, then $\xi(b)\le\|b\|^{2C_2}$ with $C_2=\log4/\log(3/2)$.

Part 2 rests on Nebe's theorem (arXiv:2603.23133, Thm 3.3) that $L_n$ has no squared norm in $(1,3/2)$. Part 1 does not.

## Description

**Proof** (`README.md#03-short-shells`), with $t_\pm$ and $q_Q$ as in [[S45900]].
- (1) $t_\pm\in\{0\}\cup[1,\infty)$ with $t_++t_-=2$, so $q_Q\in\{0,\pm1\}$. Parseval ([[S45900]](4)) gives $2^n-1$ Paulis with $|q_Q|=1$, and [[S45900]](5) gives $b=c\,s$ with $|c|=1$.
- (2) With Nebe's gap, $t_++t_-=3$ leaves the splits $(0,3),(1,2),(3/2,3/2)$ and reverses, so $q_Q\in\{0,\pm1/2,\pm3/2\}$. If no $|q_Q|=1/2$, Parseval and [[S45900]](5) make $3/2$ a sum of two squares, a contradiction. So some $Q$ has $|q_Q|=1/2$; replacing $Q$ by $-Q$ if needed, $(t_+,t_-)=(2,1)$. [[S45900]](2,3) gives $p\in L_n$ with $\|p\|^2=1$ and $\|b-p\|^2<3/2$; also $b\ne p$ because $\|b\|^2\ne1$. Hence $\|b-p\|^2=1$ by the gap. Part 1 makes $p$ and $b-p$ stabilizer vectors. The normal form and the values are [[S45740]](3,4); extent is invariant under Cliffords and under $v\mapsto v\otimes|0\rangle$.
- (3) A nonzero factor of squared norm at most $3/2$ has squared norm exactly $1$ or $3/2$, by [[S45101]](1) and Nebe's gap; so part 3 also rests on Nebe's theorem. By parts 1 and 2 every factor is then a stabilizer vector or a two-term vector, and [[S45741]] applies.

**For BWX ([[S45100]]).** Part 3 proves BWX with $A=1$ on the class of products of lattice vectors of squared norm at most $3/2$, for every $n$; [[S45743]] shows $C_2$ is sharp there. For a lattice vector that forces $C^*>C_2$ in [[S45660]], every factorization into lattice tensor factors has a factor of squared norm at least $7/4$ (the next norm, by Cao–Hu–Huang–Yang, arXiv:2610.15288). Part 1 is the known description of the minimal vectors (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck, arXiv:2404.17677), reproved here by a Parseval count.

**Novelty.** Unchecked. CHHY determine the norms in $(1,2)$ but, as far as checked, do not classify the vectors; Nebe's Thm 3.3 is the gap only.

## Evidence

Proof file above. At $n=5$, all $2027409$ three-term vectors of norm $3/2$ fall into two Pauli-spectrum classes, with fidelity $3/8$ and $5/12$ as part 2 predicts (`attacks/auto-S45100-short-vectors/bw5_three_term.py`, section 04 of the proof file).

## History

- 2026-12-04 proved by agent B (claim S45100, run 81).
- 2026-12-04 refereed by a fresh-context referee (`06-referee-S45901.md`; an earlier referee run was stopped by an API error and wrote nothing): Correct. Required fix, in the Description: part 3 also rests on Nebe's gap (squared norm at most $3/2$ means $1$ or $3/2$). Applied, together with the optional fixes ($Q\to-Q$, $b\ne p$, the factorization wording, "squared norm"). Status refereed.
