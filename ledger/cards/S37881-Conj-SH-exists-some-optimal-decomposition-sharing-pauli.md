---
id: S37881
aliases: [S37881]
kind: conjecture
title: SH-exists(theta) - for every shape (a,b,c) in [m/2, m]^3 SOME optimal decomposition of W_a (x) W_b (x) W_c has a single-block Pauli fixing c_0 m^theta terms; existential form of S37746, enough for the superquadratic third layer
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37746, S37882, S37883, S37703, S0622, S37880, S37745]
proofs: []
referees: []
superseded_by:
tags: [third-layer, W-state, product, Pauli-projection, structure, open]
lean:
statement_sha: 5b7d00f86c535044
---

## Statement

For a real $\theta>0$, SH$_\exists(\theta)$ is the assertion: there are $c_0>0$ and $m_0$ such that for every $m\ge m_0$ and all integers $a,b,c\in[\lceil m/2\rceil,m]$ there exist a set $T$ of $\chi(W_a\otimes W_b\otimes W_c)$ stabilizer states whose span contains $W_a\otimes W_b\otimes W_c$ (on disjoint blocks $A,B,C$ of sizes $a,b,c$) and a Hermitian Pauli operator $Q$ whose $X$-part has at least two ones in one of $A,B,C$, with $|\{t\in T:Qt=t\}|\ge c_0m^\theta$.

## Description

The existential form of SH$(\theta)$ ([[S37746]]). SH$(\theta)$ implies SH$_\exists(\theta)$. The reduction to the superquadratic third layer needs only this form ([[S37882]]): the descent takes one optimal decomposition per stage.

Why replace S37746 as the target: by [[S37883]], for $m=2n$ ($n$ coprime to $30$) there is a decomposition of $W_m^{\otimes3}$ with $(m/2)^3$ product terms in which every single-block Pauli fixes at most $m/2$ terms. So if product decompositions are optimal, SH$(\theta)$ fails for every $\theta>1$ while SH$_\exists(2)$ holds (through the product decomposition, where $X_xX_{x'}$ on a pair fixes $\lceil b/2\rceil\lceil c/2\rceil$ terms). SH$(\theta>1)$ thus contains an unproved upper bound ($\chi(W_m^{\otimes3})<(m/2)^3$, [[S37884]]); SH$_\exists$ does not.

Restatement check: no size hypothesis on $T$ beyond optimality; a lower bound on $\chi(W_m^{\otimes3})$ says nothing about which Paulis fix terms of optimal decompositions, so it does not imply SH$_\exists$; for $\theta>1$ it implies [[S0622]] at $k=3$, so it is not vacuous; sufficient for, not equivalent to, S0622. Relation to line 02's SM ([[S37703]]): SH$_\exists$ restricted to block $C$ at shapes $(m,m,c)$ with exponent $1+\epsilon'$ implies SM for $\epsilon<\epsilon'$ at $c\ge\frac m2+2$ (move $\langle00|_{ij}\frac12(I-Q)$, $r=2$); in general neither implies the other (SH$_\exists$ may use blocks $A$, $B$; SM allows composite moves). Sufficient structures at a stage: a cluster of $\ge\frac{57}{25}c_0m^\theta$ terms of spanning-tree cost $\le\pi-6$ ([[S37880]]), or $\ge c_0m^\theta$ terms sharing a block factor with a weight-$2$ direction. Known: Theorem CC ([[S37384]]) gives only $\lesssim m/\Lambda(K)$ terms per stage, so no $\theta\ge1$ is known.

## Evidence

`attacks/round57-layer-three/07-referee-03.md` §1.5; `attacks/round57-layer-three/03-local-uncertainty.md` §1.7 (SH and its reduction).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md` **barrier**: sign-free closure ([[S40401]], [[S40403]]) and true directional closure killing locally-linear terms ([[S40407]]) remove both the +|N| certificate cap and locally-linear interference, but single-annulus forcing with Lambda(K) still yields at most O(N^(4/3)) total gain ([[S40604]]) and forces only one distinct class per annulus, not dense >m clusters.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **barrier**: symmetric directional closure and Weighted Directional Kruskal ([[S40721]]–[[S40723]]) upgrade TDAC to a true pseudometric and Prim/Kruskal over directional classes, and Telescoping-Cutoff Closure ([[S40724]]) forces closing prefixes of size Delta^(2-o(1)), but the realizable N-qubit Disjoint-Cycles Barrier ([[S40840]]) proves metric/closure axioms alone cannot force dense clusters above O(N/Lambda(K)).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md` **barrier**: [[S40964]] closes [[S40524]] Scope Note (i) by proving that any MST-certified R5 descent is capped at floor((n_0+1)^2/4) m_max even at Lambda(K) = 1, while separating MST_delta from common-Pauli codimension by an exponential 2^((N-2)^2/4) vs 10 gap.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **barrier**: non-MST Subspace-Shrinking Closure ([[S41120]]-[[S41240]]) removes the Prim ln k loss and bypasses [[S40964]](a) on common-Pauli-clustered families, but [[S41122]] proves closure axioms alone (even across all subgroups H <= L_x and even at unit step Lambda = 1!) admit realizable N-qubit ensembles where NO single nontrivial Pauli fixes (even up to sign) more than 4 floor(N/H_0) = O(N/Lambda(K)) (resp. 4N at Lambda = 1) states.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **barrier**: [[S41520]] refutes universal bounded-distance connectivity kappa_5 <= o(m^2) and common-Pauli covering C_bar_cp(.; 7) <= o(m^2) at exact size m^2/4, [[S41361]](a)-(c) blocks all non-exact (1 + m^-beta)gamma proofs of [[S41043]](a.3) (all constant rho, bridging-free) and [[S41123]](b.4), and [[S41361]](d) shows [[S41122]] closure ensembles force C_bar_cp(X; P) >= Omega(K Lambda(K)/N) for all P <= N - t.

## History

- 2026-11-23 created in round 57 by referee 07 (of line 03), as the existential replacement of S37746.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
