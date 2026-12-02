---
id: S37940
aliases: [S37940]
kind: proposition
title: spread product decompositions (corrected S37783) - W_m (x) W_m and W_m^(x)3, m = 2^r, r >= 3, in m^2/4 resp. m^3/8 disjoint product terms with every single-block Pauli projector dropping at most 1 resp. m/2; pair products of W_m^(x)3 always share m/16
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337]
assumes: []
concludes: []
related: [S37783, S0336, S0339, S0364, S37103, S37170, S37784, S37946, S37782]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md, attacks/round57-layer-three/09-referee-04.md]
referees: [attacks/auto-S37940-referee-spread-products/referees.md#01-referee-s37940]
superseded_by:
tags: [W-state, product, construction, adversary, sharing, barrier]
lean:
statement_sha: cc03c2c841231e2f
---

## Statement

Let $r\ge3$, $m=2^r$, $G=\mathbb F_2^r$ indexing the qubits of each block, $|e_x\rangle$ the weight-one string with its one at $x$, $\pi_{\{x,x'\}}=|e_x\rangle+|e_{x'}\rangle$ ($x\ne x'$). Fix $\omega\in\mathbb F_{2^{r-1}}\setminus\{0,1\}$; the pairs $\{(u,0),(\omega u,1)\}$, $u\in\mathbb F_{2^{r-1}}$, partition $G=\mathbb F_{2^{r-1}}\times\mathbb F_2$ into $m/2$ pairs $\{s_l,s_l+d_l\}$ with pairwise distinct $d_l$.
(a) $W_m\otimes W_m=\sum_{l}\sum_{x\in G/\langle d_l\rangle}\pi_{\{x,x+d_l\}}\otimes\pi_{\{s_l+x,\,s_l+x+d_l\}}$, a sum of $m^2/4$ product stabilizer states with pairwise disjoint supports, pairwise distinct first-block pairs and pairwise distinct second-block pairs.
(b) $W_m^{\otimes3}=\sum_l\sum_{(x,y)\in(G/\langle d_l\rangle)^2}\pi_{\{x,x+d_l\}}\otimes\pi_{\{y,y+d_l\}}\otimes\pi_{\{s_l+x+y,\,s_l+x+y+d_l\}}$, a sum of $m^3/8$ product stabilizer states with pairwise disjoint supports, in which every pair of every block occurs in exactly $0$ or $m/2$ terms.
(c) For every Hermitian Pauli $Q$ whose $X$-part has at least two ones in one block and $\epsilon=\pm1$, the drop $|T|-\dim\operatorname{span}\{\frac12(I+\epsilon Q)t:t\in T\}$ ([[S0337]]) is at most $1$ on the decomposition $T$ of (a) and at most $m/2$ on that of (b); in particular $Q$ fixes at most $1$, resp. $m/2$, terms.
(d) For every $m\ge2$ and every decomposition of $W_m^{\otimes3}$ into $K$ stabilizer states of the form $\alpha\otimes\beta\otimes(|e_z\rangle+\omega'|e_{z'}\rangle)$ with $z\ne z'$ in the third block and $\omega'\in\{\pm1,\pm i\}$, some Hermitian Pauli with exactly two $X$-ones, both in the third block, fixes at least $K/(2m^2)$ terms; if moreover every $\alpha$ and $\beta$ is a phased pair or a basis state, then $K\ge m^3/8$ and this is at least $m/16$.

## Description

Corrects [[S37783]], whose (d) omitted $z\ne z'$ (with $z=z'$ or $\omega'=0$ allowed, the basis-state decomposition of $W_m^{\otimes3}$ is a counterexample); (a)-(c) are unchanged. Example $r=3$ (integers $0..7$ with XOR, $\mathbb F_4=\{0,1,\omega,\omega^2\}$ as bit pairs): pairs $\{0,1\},\{4,3\},\{2,7\},\{6,5\}$ with differences $1,7,5,3$; the 16 squares of (a) are $01{\times}01,23{\times}23,45{\times}45,67{\times}67$; $07{\times}34,16{\times}25,25{\times}16,34{\times}07$; $05{\times}27,14{\times}36,27{\times}05,36{\times}14$; $03{\times}56,12{\times}47,47{\times}12,56{\times}03$. At $r=2$ no rainbow perfect matching exists.

Proof of (c): pick $i\ne j$ among the $X$-ones of $Q$ in one block and restrict to $z_i=z_j=0$; there $Qt$ vanishes (it would need two ones in that block), so the restricted projected terms are half the restricted terms, which have disjoint supports and vanish only for the terms whose pair in that block is $\{i,j\}$. (d): a phased pair is fixed by exactly one of $\pm X_zX_{z'}$, $\pm X_zY_{z'}$; there are at most $2m^2$ such Paulis; a product of pairs and basis states meets at most 8 points of the support. With [[S0364]], a spread decomposition that is optimal has separability constant exactly $1/m$. Under [[S0339]] at even shapes ([[S37103]], [[S37170]]) profile-minimal optimal decompositions of $W_a\otimes W_b$ are exactly partitions of the grid into squares, and the spread ones are among them. Consequences: [[S37784]] (S0336 versus S0339), [[S37946]] (universal sharing laws at layer 3).

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.4; hand check at $r=3$ and the defect of S37783(d) in `attacks/round57-layer-three/09-referee-04.md`, Section 1.1.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`) as the corrected form of S37783 (statement (d): $z\ne z'$, $\omega'\in\{\pm1,\pm i\}$).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
- 2026-12-02 refereed by agent E's fresh referee (claim S37940/S37941, PR 64): `attacks/auto-S37940-referee-spread-products/referees.md#01-referee-s37940`, verdict Correct, with wording issues only and no gap. The report re-proves (a)-(d) and writes out $m=8$. It also confirms that S37783(d) is false (the basis states are a counterexample) and that (d) here repairs it. Wording: (1) the count $4\binom m2\le2m^2$ in the proof of (d) needs each third factor written, up to a scalar, as $|e_a\rangle+\omega|e_b\rangle$ with $a<b$; with ordered pairs the family has $3m(m-1)$ members. (2) "Phased pair" means $|e_a\rangle+\omega|e_{a'}\rangle$ with $a\ne a'$; only a support of size at most $2$ is used. (3) "Product" means across blocks; each block factor is a Bell-type pair. (4) The bounds in (c) hold for every single-block Pauli projector, and are attained.
