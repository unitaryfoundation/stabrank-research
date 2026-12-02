---
id: S41673
aliases: [S41673]
kind: question
title: Question SA_T - is cap_W(T^n) <= F^n dim W for every stabilizer span W (subadditive capture, sparsification optimal)
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
related: [S41671, S41670, S41660, S41668, S41583, S0023, S2305, S41819]
proofs: []
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, sparsification, open, round64]
lean:
statement_sha: 2665acb4449b5450
---

## Statement

Let $F=\cos^2(\pi/8)$ and, for a subspace $W$, $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$ with $P_W$ the orthogonal projector onto $W$. Is
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ F^n\,\dim W$$
for every $n\ge1$ and every subspace $W$ of the $n$-qubit space that is spanned by stabilizer states?

## Description

What it asks. Whether the capture of $T^{\otimes n}$ by a span of stabilizer states is at most the sum of the best single fidelities ($F^n$ is the stabilizer fidelity of $T^{\otimes n}$). In the notation of [[S41671]] a positive answer is $\varrho_n=\xi^n$ for all $n$ ($\xi=1/F$), equivalently the rate $\alpha^*$ equals $\log_2\xi\approx0.2284$: sparsification is optimal for approximate rank at constant error.

Why it matters, in both directions.

- A positive answer gives $\chi(T^{\otimes m})\ge\chi_\delta(T^{\otimes m})\ge(1-\delta^2)\xi^m$ by [[S41671]], far beyond [[S0023]]. The author of the pointer does not claim it is true. Any weaker bound $\mathrm{cap}_W(T^{\otimes n})\le F_1^n\dim W$ with a constant $F_1<1$ already gives an exponential bound at constant error, hence [[S41583]].
- A negative answer is a finite object: one span $W$ on $n_0$ qubits with $\mathrm{cap}_W(T^{\otimes n_0})>F^{n_0}\dim W$ ("superadditive capture") gives $\chi_\delta(T^{\otimes kn_0})\le2\delta^{-2}\varrho(W)^k$ with $\varrho(W)<\xi^{n_0}$, an approximation exponent below the best known $\log_2\xi$.

Known cases (pointer, Section 6, items 1 to 5; item 2 is refereed as [[S41670]], the others are proved in the pointer and not refereed).

1. It holds when $W$ has an orthonormal basis of stabilizer states (stabilizer code spaces, two states of overlap $2^{-1/2}$): the capture is then a sum of fidelities.
2. It holds for every sub-family of the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ ([[S41670]]).
3. It holds trivially when $F^n\dim W\ge1$, so for all $W$ with $n\le4$. First open case: $(n,\dim W)=(5,2)$, two stabilizer states capturing more than $2F^5\approx0.906$ of $T^{\otimes5}$.
4. No pair of product stabilizer states is superadditive. For two states with overlaps $b_1,b_2$ with the target and mutual overlap $\gamma$, superadditivity needs $\mathrm{Re}(\bar b_1\gamma b_2)<0$ ("anti-aligned" overlaps), and on one qubit the anti-aligned pair is $\{|-\rangle,|{-i}\rangle\}$, the two states of lowest fidelity.
5. The analogue for general targets is false: $\psi\propto|0000\rangle-|{+}{+}{+}{+}\rangle$ has stabilizer fidelity $\frac38$ and is captured completely by a span of dimension 2. So a positive answer would be a property of $T^{\otimes n}$, not of stabilizer spans.

Every candidate analysed in the pointer (Section 7) has $\varrho(W)\ge\xi^n$: exact decompositions, symmetric stabilizer states, rational plane vectors ([[S41660]]), orbit sums, ill-conditioned product families. What a proof would need, according to the pointer: positivity ("alignment") of the matrix $(\bar b_iG_{ij}b_j)$ on the stabilizer states of large fidelity, persisting for entangled states. A conditioning statement for the Gram matrix alone cannot do it: [[S41668]] is refuted.

Deciding the first open case is a finite search (two stabilizer states on 5 qubits, then $\varrho_n$ for $n\le7$); round 64 excluded computation.

## Evidence

`attacks/round64-spectral-point/13-adversary.md`, Section 6 (Question SA$_T$ and items 1 to 5) and Section 7.
Round 66 (`attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`, double-refereed as [[S41819]]) settled the first open cases: every 2-dimensional stabilizer span for all $n\ge 1$ and every stabilizer span of any dimension for $n\le 6$.

## Attempts

- 2026-11-28 `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` **partial**: exact top-2 stabilizer fidelities of $|T\rangle^{\otimes n}$ settle all 2-dimensional stabilizer spans for every $n\ge 1$ and all stabilizer spans at $n\le 6$ ([[S41819]]); first remaining open case is $(n, \dim W) = (7, 3)$.
- 2026-12-02 `attacks/auto-S41673-three-dim-spans/01-three-dim.md` **partial**: code capture $\|P_CT^{\otimes n}\|^2\le F^{n-D}$ ([[S42040]]) settles every span with $\dim W\ge\xi^{D(W)}$ ([[S42041]]), and orthogonal splitting settles 3-dimensional spans with a distance-1 pair ([[S42042]]); open 3-dimensional case: no common stabilizer beyond rank $n-7$ and no distance-1 pair. The perturbative bound around the closest pair fails because the 2-dimensional bounds of [[S41819]] without top states are not sharp; Gram conditioning alone fails (smallest Gram eigenvalue 0.124 for 3-qubit triples).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/13-adversary.md` (round 64, wave 2, proposed id kept). Open; the reduction to [[S0023]] is carried by [[S41671]]. Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md` checked Theorem 6.1 and Theorem 5.5' (items used above) and did not referee items 1, 3, 4, 5.
- 2026-11-28 Round 66 settled all 2-dimensional stabilizer spans ($\forall n$) and all spans at $n\le 6$ via [[S41819]]; first remaining open case moves to $(n, \dim W) = (7, 3)$.
