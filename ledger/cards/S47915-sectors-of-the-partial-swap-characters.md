---
id: S47915
aliases: [S47915]
kind: lemma
title: "Sectors of the partial-swap characters - every sector of Bell labels has between 1 and 2 2^(2k-r) labels and gives I = 2^r U U^T - sum of signed swaps"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: []
assumes: []
concludes: []
related: [S47905, S41802, S47916, S47917, S47918]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47915, attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47915]
superseded_by:
tags: [partial-swap, projector, CCZ]
statement_sha: 047ffde710986c9e
---

## Statement

Let $k\ge1$, let $D\le\mathbb F_2^k$ be a subspace of dimension $r$ with $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, where $|d|$ is the Hamming weight, and let $G$ be an $r\times k$ matrix over $\mathbb F_2$ whose rows are a basis of $D$. For $a=(x,y)\in\mathbb F_2^k\times\mathbb F_2^k$ put $p(a)=x*y$, the coordinatewise product, and
$$B_a=2^{-k/2}\sum_{b\in\mathbb F_2^k}(-1)^{b\cdot y}\,|b,b+x\rangle,$$
a vector on two registers of $k$ qubits. For $d\in D$ let $S_d$ be the permutation matrix that exchanges the two registers at the positions in the support of $d$. For $s\in\mathbb F_2^r$ put
$$\mathcal S_s=\{a\in\mathbb F_2^{2k}:\ G\,p(a)=s\},\qquad M=2^{2k-r},$$
let $\sigma_s:D\to\{1,-1\}$ be the character $\sigma_s(G^{\mathsf T}v)=(-1)^{v\cdot s}$, and let $U_s$ be the real $4^k\times4^k$ matrix whose column $a$ is $B_a$ if $a\in\mathcal S_s$ and $0$ otherwise. Then:

(a) the vectors $B_a$ form an orthonormal basis, and $S_dB_a=(-1)^{d\cdot p(a)}B_a$ for all $d\in D$ and all $a$;

(b) $1\le|\mathcal S_s|\le2M$ for every $s$, and $|\mathcal S_s|\le M$ for at least one $s$;

(c) for every $s$, $\|U_s\|_{op}=1$ and
$$I=2^r\,U_sU_s^{\mathsf T}-\sum_{d\in D\setminus\{0\}}\sigma_s(d)\,S_d .$$

## Description

The sector identity behind the partial-swap projector, stated for all sectors at once. [[S47905]] proves and uses it for one smallest sector inside its proof; the paired product test [[S47916]] moves the syndrome $s$ to $s+Gz$, so the column projection [[S47917]] needs the size bound $2M$ and the label sets of every sector. The identity (c) is what [[S47918]] compares with the identity tensor.

Proof idea. $S_d$ sends $|b,b+x\rangle$ to $|b+d*x,\,b+d*x+x\rangle$, which gives the eigenvalue. The character projector $\Pi_s=2^{-r}\sum_d\sigma_s(d)S_d$ is the projector on the $B_a$ with $a\in\mathcal S_s$, so $|\mathcal S_s|=\operatorname{tr}\Pi_s\le2^{-r}\sum_d2^{2k-|d|}\le2M$, and $U_sU_s^{\mathsf T}=\Pi_s$. Every sector is nonempty because $p(a)=y$ when $x$ is the all-ones vector.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 2. Manuscript, Lemma 5 and the paragraph after it. `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 2, checks (a), (b), (c) entry by entry at $k=3$, $r=2$ for all four sectors (log: `attacks/auto-S47913-arxiv-rates/verify_rates.log`).

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763) of the Labib and Russo manuscript. Searched the cards of the earlier round for the sector identity: it is inside the proof of [[S47905]] for one sector and has no card of its own.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47915`, `attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47915`). Both checked (a), (b), (c) exactly at small $k$, one of them for every subspace $D\le\mathbb F_2^k$ with $k\le4$. Remarks: the weight condition is used only for the bound $2M$ and is needed there ($k=2$, $D=\mathbb F_2^2$ has a sector of $9$ labels against $2M=8$); (a) holds for every $d\in\mathbb F_2^k$.
