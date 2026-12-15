---
id: S47916
aliases: [S47916]
kind: proposition
title: "Paired product test - a stabilizer map sends a fault word Z^e CCZ^(2k) to a signed sum of Bell labels in the sector s + G z if its two halves have the same product shift z, and to zero otherwise"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S47915]
assumes: []
concludes: []
related: [S47905, S47917, S47910]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47916, attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47916]
superseded_by:
tags: [approximate-rank, partial-swap, stabilizer-map, CCZ]
statement_sha: 60ea627cfa1381f8
---

## Statement

Let $k,D,G,r,p,B_a,\mathcal S_s$ be as in [[S47915]], without the condition on the weights of $D$. Let $c_{2k}=(CCZ|{+}{+}{+}\rangle)^{\otimes2k}$, with its $6k$ qubits indexed by triples $j=1,\dots,2k$. For a word $e=(e_j)_{j\le2k}$, $e_j\in\mathbb F_2^3$, let $Z^e$ be the product of Pauli $Z$ on the qubits where $e$ is $1$. For a permutation $\pi$ of $\{1,\dots,2k\}$ let $\pi e$ be the word with $(\pi e)_{\pi(j)}=e_j$, and write $(\pi e)_j=(u_{1,j},v_{1,j},z_{1,j})$ and $(\pi e)_{k+j}=(u_{2,j},v_{2,j},z_{2,j})$ for $1\le j\le k$, so that $u_i,v_i,z_i\in\mathbb F_2^k$.

For every integer $\ell\ge0$, every $s\in\mathbb F_2^r$, every $\xi\in(\mathbb F_2^3)^{2k}$, every permutation $\pi$ and every linear map $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$ there is a linear map $\Phi=\Phi_{s,\xi,\pi,h}$ from $(\mathbb C^2)^{\otimes6k}$ to $(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes\ell}$ such that:

(a) $\Phi$ maps every stabilizer state ([[S0001]]) to a scalar multiple, possibly zero, of a stabilizer state;

(b) for every word $e$,
$$\Phi(Z^ec_{2k})=(-1)^{\xi\cdot e}\,[z_1=z_2]\sum_{a=(x,y)\in\mathcal S_{s+Gz_1}}(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}\ B_a\otimes|h(a)\rangle,$$
where $[z_1=z_2]$ is $1$ if $z_1=z_2$ and $0$ otherwise.

(c) Let $e$ be a word and $W$ the number of triples $j$ with $e_{j,3}=1$. Among the $(2k)!$ permutations $\pi$, the fraction with $z_1=z_2$ is $0$ if $W$ is odd and
$$\binom k{W/2}\Big/\binom{2k}W\ \le\ \binom k{W/2}^{-1}$$
if $W$ is even; and $|z_1|=W/2$ whenever $z_1=z_2$.

## Description

The test that replaces the error reduction [[S47910]] in the arXiv version. The two halves of one approximant are compared on the same inputs: a Hadamard on the third register of a CCZ triple turns its phase into the product $x*y$, shifted by the fault $z_i$ on that register, and the two halves agree exactly when the shifts agree. A word that survives has its Bell labels in the sector $\mathcal S_{s+Gz}$ of [[S47915]]. Part (c) is the trade the proof of [[S47917]] uses: at weight $w$ there are $\binom kw$ possible common shifts, and a match has probability at most $\binom kw^{-1}$.

$\Phi$ is: the twirl $CX^\xi C$ with $C=CCZ^{\otimes2k}$; the permutation $\pi$ of the triples; Hadamards on the third registers; CNOTs from the first half to the second and projection of the second half on $|0\rangle$; projection of the product register on $\{q:Gq=s\}$ and then on $\langle+|^{\otimes k}$; the hash $h(x,y)$ written into $\ell$ new qubits; the Clifford map $|x,y\rangle\mapsto B_{(x,y)}$; and the scalar $2^{5k/2}$. The ideal input gives $\Phi(c_{2k})=\sum_{a\in\mathcal S_s}B_a\otimes|h(a)\rangle$.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 3. Manuscript, Sections 4.1 and 4.2, equations (6) and (7). `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 3, applies the eight steps literally to $Z^ec_{2k}$ and compares with (b): at $k=1$ for all $64$ words, both permutations, both values of $s$ and five hashes, and at $k=2$ on $120$ random instances; part 4 counts the matching subsets of (c) for $k\le5$ (log: `attacks/auto-S47913-arxiv-rates/verify_rates.log`).

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763), with the map written out step by step.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47916`, `attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47916`). Each wrote its own implementation of the eight steps and compared it with (b), exhaustively at $k=1$ and on thousands of words at $k=2$, enumerated (c) over all permutations (one for $k\le3$, the other for $k\le4$), and tested (a) on random stabilizer inputs. Remarks: the projections in the map are bras that remove their registers; $CCZ^{\otimes2k}$ alone is not Clifford, only the twirl $CX^\xi C$ is.
