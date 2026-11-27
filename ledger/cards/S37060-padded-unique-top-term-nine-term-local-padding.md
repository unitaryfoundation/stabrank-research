---
id: S37060
aliases: [S37060]
kind: proposition
title: a nine-term local padding whose padded top term is the unique term of maximal dimension - the petal family h_f has rank 2^f+1, and for f=3 the petal decomposition is profile-minimal optimal
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S36862]
assumes: []
concludes: []
related: [S36863, S36864, S36990, S36991, S37101, S37102, S37104, S37105, S37061, S36476, S36822]
proofs: [attacks/round55-beyond-linear/18-LNP0.md]
referees: [attacks/round55-beyond-linear/22-referee-18.md]
superseded_by:
tags: [padding, local, counterexample, W-state, second-layer]
lean:
statement_sha: fbd1cf0ffb518a50
---

## Statement

For $f\ge2$ take qubits $(a,y)\in\mathbb F_2^f\times\mathbb F_2^{2^{f+1}}$, split the $y$-qubits into $2^f$ pairs $Q_j$ ($j\in\mathbb F_2^f$), let $|\omega\rangle=|01\rangle+|10\rangle+|11\rangle$ and $|{+}{+}\rangle'=\sum_{b\in\mathbb F_2^2}|b\rangle$, and put
$$t_f=\sum_{a\in\mathbb F_2^f}|a\rangle|0\rangle,\qquad u_j=-|j\rangle_a\otimes|{+}{+}\rangle'_{Q_j}\otimes|0\rangle_{\rm rest},\qquad h_f=t_f+\sum_ju_j=-\sum_{j}|j\rangle_a\otimes|\omega\rangle_{Q_j}\otimes|0\rangle_{\rm rest}.$$
(a) $\chi(h_f)=2^f+1$, so $S_f=\{t_f\}\cup\{u_j\}_j$ is an optimal decomposition of $h_f$, and $h_f\equiv0$ on the support of $t_f$. (b) For $f\in\{2,3\}$, the vector $(n_D)_D$, $n_D=\#\{u\in S_f:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among optimal decompositions of $h_f$. (c) For $f=3$, $t_3$ is the only term of $S_3$ of maximal dimension ($3$), the eight others have dimension $2$, and $t_3$ is the only term of $S_3$ whose support lies in the zero set of $h_3$.

## Description

A second counterexample to LNP0 (S36863), stronger than S37101: there the five terms all have dimension 2 and the padded top term is one of five top terms; here ($f=3$, $r=8$ partners) the padded term is the unique top term and all partners are strictly smaller, so "unique top" or "partners of smaller dimension" hypotheses do not rescue NP or NP-B locally. By S36862 (inflation by $|+\rangle^{\otimes m}$) the same holds at every block projection $m$, with the Paulis $I\otimes X_iX_j$ fixing every term and constant relative phases $-1$ on the faces. $h_2$ is the twelve-point circuit type of S37101 (with arbitrary $\mathbb Z_4$-phases allowed).

Proof idea. The support $\mathcal P_f$ ($3\cdot2^f$ points) has as affine relations exactly the unions of whole groups $\{j\}\times(E_j\setminus0)$ over nonzero words of $\mathrm{RM}(f-2,f)$, all of size $\ge12$. Lower bound: drop one point from each group $j\ne0$; the remaining $2^{f+1}+1$ points are affinely independent and their hull meets no dropped point, so restricting to it gives a W-state of that length, rank $2^f+1$ by [[S0030]]. Profile ($f=3$): a lexicographically smaller nine-term decomposition has either all dimensions $\le2$ or one 3-flat and at most seven 2-flats; a count of covered points, junk points (each covered at least twice) and excess incidences, with the facts that a $\delta$-flat holds at most $\delta+1$ support points and that any 2-flat of a 3-flat made of support points and triple junk points forces even multiplicities, excludes both. Not norm-based.

## Evidence

`attacks/round55-beyond-linear/18-LNP0.md`, Sections 1.1 (Lemmas A-C, Theorem 1), 1.2 (Lemmas A_f, B_f, Proposition 2) and 1.3 (Corollary 3).

## History

- 2026-11-23 created in round 55 by line 18 (LNP0).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/22-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
