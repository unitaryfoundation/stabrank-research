---
id: S37911
aliases: [S37911]
kind: conjecture
title: Conj SH-abs - absolute sharing law - some optimal decomposition of W_a (x) D^b_2, b/2 <= a <= b, has c_0 b^(1+eps) terms annihilated by one pair map on the W-block
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37665, S37661, S37912, S37913, S37703, S37746, S37664, S0622]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, product, sharing, open]
lean:
statement_sha: 7c436f2e18d0cc4a
---

## Statement

There are $\epsilon\in(0,1)$, $c_0>0$ and $b_0$ with the following property. For all integers $b\ge b_0$ and $a$ with $\lceil b/2\rceil\le a\le b$, let $A$ be the $a$ qubits of $W_a$ in $W_a\otimes D^b_2$. Then some decomposition $T$ of $W_a\otimes D^b_2$ into $\chi(W_a\otimes D^b_2)$ stabilizer states, some pair $\{i,j\}\subseteq A$ and some map $M$, equal to $\langle00|_{ij}$ (restriction of qubits $i,j$ to $|0\rangle$) or to $\langle00|_{ij}\circ\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q$ a Hermitian Pauli operator whose $X$-part contains $i$ and $j$, satisfy $|\{t\in T:Mt=0\}|\ge c_0\,b^{1+\epsilon}$.

## Description

The absolute form of the sharing law [[S37665]]: the descent of [[S37661]](a) over $\approx a/4$ stages needs $b^{1+\epsilon}$ kills per stage, not $a^{\theta-1}\chi(D^b_2)$. It gives [[S0622]] at $k=3$ with no second-layer input ([[S37912]]), and it is implied by S37665 at any $\theta>\frac45$ via [[S37385]] ([[S37913]]); when $\chi(D^b_2)\gg b^{6/5}$ it asks for far fewer kills than S37665. The $W\otimes D_2$ member of the family of line 02's SM ([[S37703]]) and line 03's SH ([[S37746]]).

Restatement check (`attacks/round57-layer-three/08-referee-01.md` §1.3). (1) With $T$ arbitrary and the count replaced by "$|T|-|T_M|\le K_a-g$" it is equivalent to the increment law $K_a\ge K_{a-2}+g$, $K_j=\chi(W_j\otimes D^b_2)$ (the decomposition $\{t'\otimes|00\rangle_p\}\cup\{(|10\rangle+|01\rangle)_p\otimes|0\rangle\otimes s\}$ with $M=\langle00|_p\frac12(I-X_iX_j)$ has exactly $K_{a-2}$ survivors); optimality of $T$ makes it formally stronger, no converse known. (2) Upper bound on kills: for optimal $T$, kills $\le K_a-K_{a-2}\le\chi(D^b_2)$, so the conjecture forces $\chi(D^b_2)\ge c_0b^{1+\epsilon}$, consistent with S37385 for $\epsilon<\frac15$. (3) Not vacuous, and not provable uniformly in the second factor: the same statement with $W_b$ in place of $D^b_2$ is false for large $b$ (kills $\le\lceil b/2\rceil$ by (2)); so the uniformity barrier [[S37664]](b) does not apply, and a proof must use the size or structure of $D^b_2$. (4) Holds with every $\epsilon<\frac15$ wherever the product decomposition is optimal ($X_iX_j$ kills $\chi(D^b_2)\ge b^{6/5-o(1)}$ terms). (5) A term with $A$-support $\{0,e_i\}$ is killed by no pair map, so the kill set is structure, not a count.

## Evidence

`attacks/round57-layer-three/08-referee-01.md`, Section 1.3.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md` **barrier**: sign-free directional closure ([[S40407]]) and junk-aware local closure ([[S40600]]) remove locally-linear terms and pin tight-regime decompositions to massive junk excess, but single-annulus forcing cannot force >b^(1+eps) kills per pair move ([[S40604]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **barrier**: symmetric directional closure ([[S40722]]) and Weighted Directional Kruskal ([[S40723]]) certify dense directional clusters at margin J+1 with fraction 1/2 ([[S40720]]), but [[S40840]] shows closure axioms alone admit realizable stabilizer-Lagrangian configurations with zero dense clusters above O(N/Lambda(K)).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **barrier**: [[S41122]] shows that even full non-MST Subspace-Shrinking Closure and Telescoping-Cutoff Closure across all subgroups H <= L_x cannot force any nontrivial Pauli to stabilize more than O(N/Lambda(K)) states (or 4N states even at Lambda = 1) from closure axioms alone.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **barrier**: [[S41520]](c.2) extends F_4-spreads to W_m^(x)3 at exact size m^3/8 with E[kappa_5] > K^(2/3)/10 and C_bar_cp(.; 5) > K^(2/3)/10, while [[S41361]](d) proves closure axioms alone cannot lower C_bar_cp below Omega(K Lambda(K)/N).

## History

- 2026-11-23 created in round 57 by the referee of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
