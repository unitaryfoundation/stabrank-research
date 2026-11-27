---
id: S37942
aliases: [S37942]
kind: conjecture
title: Conj ESM - existence-form move-drop law at layer 3 - for c in [ceil(m/2)+2, m] some optimal decomposition of W_m (x) W_m (x) W_c has a move removing r coordinates of the third block with drop at least c0 r m^(1+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S37941]
assumes: []
concludes: []
related: [S37785, S37703, S37746, S37665, S37943, S37944, S37945, S37940, S0622]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, sharing, move, existence-form, open]
lean:
statement_sha: a3fde52fc8b15956
---

## Statement

There are $\epsilon>0$ and $c_0>0$ such that for all large $m$ the hypothesis of [[S37941]] holds with $\Phi=W_m\otimes W_m$, $a=m$ and $g=c_0\,m^{1+\epsilon}$: for every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ some optimal decomposition $T$ of $W_m\otimes W_m\otimes W_c$, some integer $r$ with $1\le r\le c-\lceil m/2\rceil$ and some admissible move $M$ of length $r$ at $c$ (in the sense of [[S37941]]) satisfy $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge c_0\,r\,m^{1+\epsilon}$.

## Description

The merge of line 04's ESh ([[S37785]]) and line 02's SM ([[S37703]]): both imply ESM ([[S37944]], [[S37945]]), and ESM alone gives [[S0622]] at $k=3$ ([[S37943]]) by the descent [[S37941]]. ESh asks for a single Pauli projector with large drop (merges count, contractions do not), SM for a composite move with large kill count (contractions count, merges do not); ESM counts both, as the drop of the whole move, which is exactly what the descent uses. Replace ESh and SM by ESM as the layer-3 sharing target.

Restatement check. No size hypothesis on $T$. Not vacuous under a lower bound on $\chi(W_m^{\otimes3})$: a lower bound produces no optimal decomposition with a small-image move. Requires $T$ optimal; without that it would be the increment law $\chi(\phi_c)-\chi(\phi_{c-r})\ge c_0rm^{1+\epsilon}$ in disguise (split decompositions), and whether the increment law implies ESM is open. Existence form: not touched by the spread decompositions of [[S37940]], whose drops are $\le m/2$ (universal laws above $m/2$ at layer 3 contradict the exact triple product law at powers of two, [[S37946]]). Holds with every $\epsilon<\frac15$, $c_0=\frac12$, at every stage where the split decomposition $\{t\otimes|00\rangle\}\cup\{s\otimes|0^{c-2}\rangle\otimes\pi_{\{i,j\}}\}$ is optimal (move $\langle00|_{ij}$, drop $\chi(W_m\otimes W_m)\ge m^{6/5-o(1)}$, [[S37385]]), and with drop $\ge\lceil m/2\rceil^2$ wherever the product decomposition is optimal. A proof cannot certify the moved set by closure clusters ([[S37782]](b), at most $\pi\le m$ terms); it must choose the decomposition.

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md` **barrier**: sign-free multi-block closure ([[S40401]]–[[S40403]]) and true directional closure ([[S40407]]) remove +|N| and locally-linear obstructions, but annulus-forcing descents remain capped at O(N^(4/3)) in total qubits ([[S40604]]) without a dense-forcing mechanism.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **barrier**: upgrading TDAC to symmetric directional Prim/Kruskal ([[S40721]]–[[S40723]]) and Telescoping-Cutoff Closure ([[S40724]]) still meets the realizable stabilizer-Lagrangian Disjoint-Cycles Barrier ([[S40840]]) preventing dense >m^(1+eps) move drops from closure axioms alone.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **barrier**: [[S41122]] extends [[S40840]] from MST clusters to arbitrary non-MST common-Pauli codimension and single-Pauli stabilizers (and down to Lambda = 1, capping at 4N), showing non-MST closure alone cannot force >m^(1+eps) single-Pauli drops.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **partial**: [[S41362]] extends single-Pauli R5 to rank-s abelian code-projector R5 (cost <= 2s coordinates), proving uniform ball-size caps |B_{d_A}(u, s-1)| <= 2 G_a^(2s) and multi-scale packing alpha(G_{s-1}) >= (m^3 g)/(s K^(5/2)) 2^(-o(1)) on W_m (x) Phi, but closure alone yields only O(s/Lambda(K)) ball growth matching single-Pauli R5's per-coordinate rate.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`), merging S37785 and S37703.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
