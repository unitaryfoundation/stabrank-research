---
id: S39220
aliases: [S39220]
kind: lemma
title: Support code of a term - the C-support of a parity-projected stabilizer state is the odd part of F2^S plus a code without weight-1 words on the missing units
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001]
assumes: []
concludes: []
related: [S38251, S38330, S38850, S39020, S39221, S39222]
proofs: [attacks/round59-bk-star/17-incomplete-terms.md]
referees: [attacks/round59-bk-star/19-referee-17.md]
superseded_by:
tags: [W-tower, incomplete-terms, support, structure]
lean:
statement_sha: fd236d8b8b6fbf6d
---

## Statement

Let $C$ be a set of $m$ qubits, $R$ a disjoint set of qubits, $O\subseteq\mathbb F_2^C$ the odd-weight strings, and $t$ a stabilizer state on $C\cup R$ whose $C$-support $P_t=\{x:\langle x|_Ct\ne0\}$ satisfies $P_t\subseteq O$. Put $S=\{i\in C:e_i\in P_t\}$, $M=C\setminus S$ and $B_t=\pi_M(\mathrm{span}\,P_t)\subseteq\mathbb F_2^M$, with $\pi_M$ the coordinate projection. Then:

(a) $B_t$ is a linear code containing no vector of weight 1, and $P_t=(\mathbb F_2^S\oplus B_t)\cap O$. If $S\ne\emptyset$ then $B_t=\pi_M(P_t)$, and if $|M|\ge1$ then $P_t$ has codimension $|M|-\dim B_t\ge1$ in $O$.

(b) Conversely, for every $S\subseteq C$ and every linear $B\subseteq\mathbb F_2^{C\setminus S}$ without weight-1 vectors, $(\mathbb F_2^S\oplus B)\cap O$, if nonempty, is the $C$-support of a stabilizer state.

(c) Every $x\in P_t$ with $\pi_M(x)\ne0$ has $|\pi_M(x)|\ge2$ and $|x|\ge3$; those with $|x|=3$ are $e_a+b$ with $a\in S$, $b\in B_t$, $|b|=2$, and $b$ with $b\in B_t$, $|b|=3$.

(d) For $I\subseteq C$, the $C$-support of $(\langle0|_{C\setminus I}\otimes I_R)\,t$ is $(\mathbb F_2^{S\cap I}\oplus\{b\in B_t:\mathrm{supp}\,b\subseteq I\})\cap O$.

(e) If $B_t=0$ then $t=t^{(S)}\otimes|0\rangle_M$ for a stabilizer state $t^{(S)}$ on $S\cup R$ with $S$-support the odd strings of $S$, and for every vector $\varphi$ on $C$ and linear $G$ on $R$: $(\langle\varphi|_C\otimes G)\,t=(\langle\varphi_0|_S\otimes G)\,t^{(S)}$ with $\varphi_0=(I_S\otimes\langle0|_M)\varphi$.

## Description

Structure of an incomplete term (one whose support flat misses some unit vectors, the *missing units* $M$) in a decomposition of $W_m\otimes\Psi$ after parity projection (S38850(a)). The support is fixed by the present units and a distance-$\ge2$ code $B_t$ on the missing units. "Missing at least 3 units" forces nothing beyond this: every such code occurs, from $B_t=0$ (hull type, the term is a complete term on a smaller block tensored with $|0\rangle$) to $B_t=E_M$ (codimension 1 in $O$). Off-hull points ($\pi_M(x)\ne0$) have weight $\ge3$; codewords of weight $\ge4$ are invisible below weight 5. By (e), kills and merges of hull-type incomplete terms under bras on $C$ are those of their complete cores under restricted bras, so kill counts see incompleteness only at the unit rate $\mu_t/m$ (S38251(a)).

Proof: $V=\mathrm{span}\,P_t=P_t\sqcup L$ with $L$ the (even) direction space, so $V\cap O=P_t$; $V\supseteq\mathbb F_2^S$, hence $V=\mathbb F_2^S\oplus(V\cap\mathbb F_2^M)$; a weight-1 word of $B_t$ would be an odd point of $V$, hence a unit of $P_t$ outside $S$. Codimension: $\dim P_t=|S|+\dim B_t-1$ and a code of length $|M|$ without weight-1 words is proper. (b) uniform amplitude on a flat. (c) parity count. (d), (e) direct.

## Evidence

`attacks/round59-bk-star/17-incomplete-terms.md` §1.1 (Lemma 1). Referee 14 §1.1 treated the cases $B_t\in\{0,\langle11\rangle,\langle111\rangle,\langle1111\rangle\}$.

## History

- 2026-11-23 created in round 59 (wave 3) by line 17.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/19-referee-17.md (fixes listed there).
