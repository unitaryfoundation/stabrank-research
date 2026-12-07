---
id: S46661
aliases: [S46661]
kind: theorem
title: barrier - restriction to a uniformly random stabilizer code of codimension c gives only M(k,n) <= 2^c M(k,n-c), the averaging loses between 2^c(1-2^(c-n))^2 and 2^c in extent on every stabilizer state, and the code contains on average k 2^(-c) prod_(j<c) (2^(n-j)+1)^(-1) of k given stabilizer states; so code restriction reduces EXT_lin only to a stronger statement on fewer qubits
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42216-dual-witnesses
uses: [S0001, S2301]
related: [S42216, S45180, S46660]
proofs: [attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual]
referees: [attacks/auto-S42216-dual-witnesses/referees.md#03-referee-s46661]
superseded_by:
tags: [extent, rank-extent, barrier, NORM-BASED]
lean:
statement_sha: d818e3521a3baaa3
---

## Statement

For $m\ge1$ and $k\ge1$ let $M(k,m)=\sup\{\xi(v)/\|v\|^2\}$ over nonzero $v$ on $m$ qubits with stabilizer rank $\chi(v)\le k$, with $\xi$ the extent of [[S2301]]. Let $1\le c<n$ and let $C$ be a uniformly random stabilizer code of codimension $c$ on $n$ qubits: a uniform isotropic $K\subseteq\mathbb F_2^{2n}$ of dimension $c$ with uniform signs. Let $\Pi_C$ be its projector.
1. $\mathbb E\,\Pi_C=2^{-c}I$. For every $v$, $\sqrt{\xi(v)}\le2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}$, and $M(k,n)\le2^cM(k,n-c)$.
2. For every unit stabilizer state $v$, $2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}\ge2^{c/2}(1-2^{c-n})$, while $\xi(v)=1$.
3. For unit stabilizer states $s_1,\dots,s_k$, $\mathbb E\,\#\{i:s_i\in C\}=k\,2^{-c}\prod_{j=0}^{c-1}(2^{n-j}+1)^{-1}$.

## Description

**What it says for [[S42216]].** Via part 1, code restriction proves EXT_lin at $(k,n)$ only from $M(k,n-c)\le2^{\theta'n-c}$. That is an extent bound on $n'=n-c$ qubits at the same rank with the smaller exponent $(\theta'n-c)/n'<\theta'$: a stronger statement for $c$ linear in $n$; for $c=o(n)$ it is circular, implied by EXT_lin at a slightly smaller $\theta'$. Here "codimension $c$" means $\dim K=c$ (the code has $n-c$ logical qubits); in [[S46660]] the codimension of an isotropic $K$ is $n-\dim K$. Part 2 shows the loss is not an artefact of Cauchy-Schwarz: it is there on every stabilizer state even with every restricted extent known exactly. The same inequality holds for the orthogonal split into the $2^c$ sectors of one fixed isotropic $K$. Part 3: a random code of positive codimension contains almost none of the list.

**Proof** (`README.md#01-agent-dual`, section P5).
- Part 1: Clifford invariance and Schur's lemma give $\mathbb E\Pi_C=2^{-c}I$; then the triangle inequality for the norm $\sqrt\xi$, a Clifford map of $C$ to $|0^c\rangle\otimes(\mathbb C^2)^{\otimes(n-c)}$, and Cauchy-Schwarz.
- Part 2: the sector overlap $\|\Pi_Cv\|^2=2^{-c}$ when $K\cap L_v=0$, and $\Pr[K\cap L_v\ne0]<2^{c-n}$.
- Part 3: the count of isotropic subspaces inside a Lagrangian.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42216, run 96, PR 197, ids S46660-S46699); awaiting a referee.
- 2026-12-07 fresh-context referee `03-referee-S46661`: Correct, no required fixes. It checked Schur's lemma and the trace, the triangle and Cauchy-Schwarz steps ($\xi(|0^c\rangle\otimes u)=\xi(u)$ holds with equality), part 2 with a matching upper bound $2^c$ on the loss, and part 3, and it verified $n=2$, $c=1$ by hand. Optional fixes applied: the loss range in the title, the codimension convention and the $c=o(n)$ caveat in the Description, "up to $(1-2^{c-n})^2$" and a duplicate heading in the proof file. Novelty: the Jensen and Cauchy-Schwarz mechanism of [[S2301]](1); the card records it as a barrier. Status refereed.
