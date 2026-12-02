---
id: S42124
aliases: [S42124]
kind: theorem
title: square-rank transfer - S_opt(K) <= (2K+1) M(K,d) (2^(floor(K/r)+1) - 1) with d = floor((4r-6) log2(2K)), M(t,d) the worst extent of rank-t vectors on d qubits
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S39565-square-rank
uses: [S0001, S2300, S2301, S41160]
assumes: []
concludes: []
related: [S39565, S41162, S42125, S42126]
proofs: [attacks/auto-S39565-square-rank/01-square-rank-transfer.md]
referees: [attacks/auto-S39565-square-rank/02-referee-S42124-S42126-S42127.md, attacks/auto-S39565-square-rank/03-referee-S42124-S42126-S42127.md]
superseded_by:
tags: [extent, rank-extent, sinha-lovitz, code-merging, block-elimination]
lean:
statement_sha: af4647ecc9e32b1c
---

## Statement

For integers $t\ge1$ and $d\ge0$ let $M(t,d)=\sup\{\xi(|u\rangle)/\||u\rangle\|^2:\ |u\rangle\in(\mathbb C^2)^{\otimes d}\setminus0,\ \chi(|u\rangle)\le t\}$, with $\xi$ the stabilizer extent of [[S2301]] (for $d=0$ the space is $\mathbb C$ and $M(t,0)=1$). Then for all integers $K\ge2$ and $2\le r\le K$, with $d=\lfloor(4r-6)\log_2(2K)\rfloor$, every vector $|v\rangle$ on any number of qubits with $\chi(|v\rangle)\le K$ satisfies
$$\xi(|v\rangle)\ \le\ (2K+1)\,M(K,d)\,\bigl(2^{\lfloor K/r\rfloor+1}-1\bigr)\,\||v\rangle\|^2 .$$

## Description

The Sinha-Lovitz recursion ([[S2300]](3), [[S2301]]) bounds the extent of a vector inside a stabilizer code of dimension $D$ by the trivial $D$ ([[S2300]](1)). Here that bound is replaced by $M(t,\log_2D)$, the true worst extent of rank-$t$ vectors on $\log_2D$ qubits. Two facts make this possible: projecting a $t$-term decomposition onto a code leaves at most $t$ scaled stabilizer states inside the code, and a stabilizer code of dimension $2^{d'}$ is Clifford-isometric to $d'$ qubits with its stabilizer states going to stabilizer states (the standard encoding Clifford; [[S41160]](1) states it for the cluster codes of the merging), while tensoring with a stabilizer state does not change the extent. The rest is the recursion $b_t\le B+2b_{t-r}$ of [[S2301]](2) with $B=(2K+1)M(K,d)$.

With $M(K,d)\le2^d$ it gives back [[S2301]](2) up to the factor $2K+1$. Its use: the only place the recursion pays more than $2^{K/r}$ is in codes on about $4r\log_2(2K)$ qubits, so the rank-extent question [[S39565]] reduces to vectors whose rank is about the square of their number of qubits ([[S42125]], [[S42126]], [[S42127]]).

## Evidence

`attacks/auto-S39565-square-rank/01-square-rank-transfer.md`, Lemmas 1 to 3 and Theorem 4.

## History

- 2026-12-02 proved by agent C (claim S39565, PR 20).
- 2026-12-02 refereed: two independent referees, both Correct (files 02 and 03). Wording only: read "$t$-term decomposition" as "at most $t$ terms"; the encoding-Clifford citation clarified in the Description.
