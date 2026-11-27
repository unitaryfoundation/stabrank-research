---
id: S1908
aliases: [S1908]
kind: conjecture
title: Conj - cell-closure log law - restricting the basis states to all intersection flats gives relative exponent at most 2 ceil(log2 mu)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0710]
related: [S1726, S0828, S1905, S1904, S1902, S1909, S0663, S0983, S0562, S0131, S0424, S0425, S1100, S1901, S2100, S2101, S2103, S2107, S2108, S2109, S2161, S2162, S2163, S2165, S2220, S2221, S2260, S2261]
proofs: []
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [conjecture, relaxed, enlargement, multiplicity, cells, round30]
statement_sha: c79e161ded7aaacb
---

## Statement

Let $B=\{\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a stabilizer basis of $V$ of multiplicity $\mu\ge1$ and $V^{\rm cell}=\mathrm{span}\{\tau_l\mathbf 1_{A_T}:\ l\in T\subseteq[M],\ A_T=\bigcap_{l'\in T}A_{l'}\ne\emptyset\}$. Then $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_S(V^{\rm cell})$.

## Description

$V^{\rm cell}$ adds no new phases and no ladders, only restrictions of the given states to intersection flats; $\dim V^{\rm cell}\le\mu N$ with $N$ the number of nonempty intersections, and there is no factor $n$. So the conjecture would give [[S1726]] with $C_0=2$ on every class with $N\le(nM)^C$ (e.g. bounded $\mu$, where it would improve the exponent $2\mu$ of [[S1902]] to $2\lceil\log_2\mu\rceil$ at the same $n$-free cost). It combines the two depth mechanisms: Fourier depth, bounded by $2\lceil\log_2\mu\rceil$ when local images are full ([[S1905]]), and chain depth, carried by constant-ratio cells, which cells remove. Evidence: towers (cells add nothing; exponent $2m=2\log_2\mu$, [[S1904]], sharp); two-strand chains ([[S0663]], $a_{\max}=2(L+1)$): exponent $2$ in the cell closure at $L=2,3$ ([[S1909]]); every random family computed ($\le2$); sign chains [[S0562]] (Sketch: in route 19's proof of [[S0983]] the flat atoms, the flats $E\times k$ and the top pieces restricted to $E\times L$ are cells, and the top ladders can be replaced by half-sums at exponent $2$). Consistency with [[S1906]]: together they predict that families of $2^{O(m)}$ states with $2^{O(m)}$ intersections containing a tower vector have multiplicity $2^{m-O(1)}$ (Question [[S1907]]). The sharp constant (no additive term) is a guess; any $2\log_2\mu+O(1)$ version suffices for the consequence. Scope (referee route 21): when all supports coincide the cells add nothing, so S1908 contains the open single-flat log law $a_{\max}\le2\lceil\log_2M\rceil$ (cf. [[S0131]]; proved under full image by [[S0424]]; consistent with [[S0425]], [[S1100]]). And the constant $2$ is fragile under tensor powers: a single basis with $r(V,V^{\rm cell})>2\log_2\mu$ would, since the exponents relative to $L_{B'}$ add on product bases ([[S1901]]) while $\log_2\mu$ adds, violate the sharp form for large powers unless non-product stabilizer states of the product closure intervene; a $C_0\log_2\mu$ version with $C_0>2$ is the safe reading.

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Sections 1, 5; `scripts/r30_15_chain.py`, `scripts/r30_15_fam.py`; logs `attacks/round30-structure/logs/r30_15_chain.log`, `r30_15_chain_rand.log`, `r30_15_fam.log`.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 checked by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 5): well posed ($A_T$ flats, $V\subseteq V^{\rm cell}$); the two-strand data re-computed independently, and extended to $L=4$ ($e(B)=10$, cell exponent $2$; [[S1909]] History). Description: scope remark added (contains the single-flat log law; sharp constant fragile under tensor powers). Stays stated.
- 2026-10-14 round 30 routes 22 and 25 (`attacks/round30-structure/22-cell-closure.md`, `attacks/round30-structure/25-single-flat-thin-cells.md`): proved unconditionally for $\mu\le 5$ with general $\mu_4$ phases ([[S2101]], [[S2161]]) and for $\mu\le 7$ with real phases ([[S2100]], [[S2162]]), and proved up to $\mu\le 7$ for arbitrary $\mu_4$ phases on the $n$-free affine-phase-cell closure $V^{\mathrm{acell}}$ ([[S2103]], [[S2163]]). Reduced in general to local conjectures [[S2107]] and [[S2108]] ([[S2109]]).
- 2026-10-15 progress in round 30 routes 28 & 30 (S2220, S2221, S2260, S2261): proved S1908 for all real stabilizer bases of multiplicity mu <= 8 (S2221), proved r(V, V^acell) <= 2 ceil(log_2 mu) for all general mu_4 bases of multiplicity mu <= 8 (with strict improvement r(V,V^acell) <= 4 at mu=6 in S2261), and established the Subflat-Puncture Character-Collision Theorem for (L2) in S2220.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
