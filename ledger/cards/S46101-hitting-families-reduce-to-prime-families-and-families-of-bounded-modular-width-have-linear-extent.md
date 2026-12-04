---
id: S46101
aliases: [S46101]
kind: theorem
title: hitting families reduce to prime families by compatible-subcube splits, and families of bounded modular width have linear extent - zero sets of families built from families of at most c0 tiles by substituting members into tiles have extent at most beta(c0)(c-1), uniformly in n
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S45263-hitting-families
uses: [S2301]
related: [S45263, S45262, S45261, S45265, S45267, S44100, S42120, S46100]
proofs: [attacks/auto-S45263-hitting-families/README.md#04-compatible-splits-reduction-to-prime-families-linear-bound-on-substitution-closures]
referees: [attacks/auto-S45263-hitting-families/referees.md#07-referee-s46101]
superseded_by:
tags: [extent, rank-extent, product-list, hitting-family, laminar, NORM-BASED]
lean:
statement_sha: 008a273235ce35ea
---

## Statement

A *node* is a subcube $B\subseteq\mathbb F_2^n$ with a family $\mathcal F$ of $c$ pairwise disjoint subcubes of $B$ (tiles) and zero set $Z=B\setminus\bigcup\mathcal F$. For $Z\ne\emptyset$ let $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$, where $\Lambda_{\rm sub}(f)=\min\sum_k|\alpha_k|\sqrt{|Q_k|}$ over all ways of writing $f=\sum_k\alpha_k1_{Q_k}$ with subcubes $Q_k$ and real $\alpha_k$. Then $\xi(|Z|^{-1/2}1_Z)\le\xi_{\rm sub}(Z)$, with $\xi$ the extent of [[S2301]].

- A subcube $Q\subseteq B$ is *compatible* if every tile lies in $Q$ or is disjoint from $Q$.
- A node is *prime* if $c\ge2$, the least subcube containing all tiles is $B$, and no compatible $Q\subsetneq B$ contains between $2$ and $c-1$ tiles.

1. **Reduction.** For every node with $c\ge2$ tiles and $Z\ne\emptyset$, there are prime nodes $(B_\ell,\mathcal F_\ell)$ whose zero sets $Z_\ell$ are pairwise disjoint subsets of $Z$, with $c_\ell$ tiles, such that
$$\sum_\ell(c_\ell-1)\le c-1\quad\text{and}\quad\xi_{\rm sub}(Z)\le6(2c-3)+\sum_\ell\xi_{\rm sub}(Z_\ell).$$
Hence, if every prime node with $c$ tiles has $\xi_{\rm sub}\le Ac^C$ for some $C\ge1$, then every node with $c\ge2$ tiles has $\xi_{\rm sub}\le12c+2Ac^C$.
2. **Bounded modular width.** For $c_0\ge2$ let $\mathcal C_{c_0}$ be the least class of nodes such that:
   - every node with at most $c_0$ tiles is in $\mathcal C_{c_0}$;
   - if $(B,\mathcal F)$ and $(Q,\mathcal G)$ are in $\mathcal C_{c_0}$, with $Q\in\mathcal F$ and $|\mathcal F|,|\mathcal G|\ge2$, then $(B,(\mathcal F\setminus\{Q\})\cup\mathcal G)$ is in $\mathcal C_{c_0}$.

   Then every node of $\mathcal C_{c_0}$ with $c\ge2$ tiles and $Z\ne\emptyset$ has, uniformly in $n$,
$$\xi(|Z|^{-1/2}1_Z)\le\xi_{\rm sub}(Z)\le\beta(c_0)\,(c-1),\qquad\beta(c_0)=\frac{(1+\sqrt{c_0})^2\,2^{c_0}}{c_0-1}.$$

## Description

Replaces [[S46100]], whose part 2 allowed any inserted family $\mathcal G$. That version makes the class contain every hitting family, so it is not proved.

**Proof** (`README.md#04-...`). Gluing: $\Lambda_{\rm sub}$ is a norm, so a disjoint split $Z=Z_1\sqcup Z_2$ gives $\xi_{\rm sub}(Z)\le\xi_{\rm sub}(Z_1)+\xi_{\rm sub}(Z_2)$ by Cauchy–Schwarz. Two moves:
- *M1 (span cut).* Cut off $B\setminus S$, where $S$ is the least subcube containing the tiles. This piece is a one-tile zero set, with $\xi_{\rm sub}<6$.
- *M2 (compatible split).* Split along a compatible $Q$ into $(Q,\mathcal F_{\rm in})$ and $(B,\mathcal F_{\rm out}\cup\{Q\})$, which keeps $\sum(c-1)$.
The potential $\sum(c_v-1)-\#\text{leaves}$ bounds the number of moves. Part 2 is induction along the construction: the substituted cube $Q$ is compatible, and M2 at $Q$ returns the two members $(Q,\mathcal G)$ and $(B,\mathcal F)$. The base case is the trivial bound $(1+\sqrt c)^2/\mu$ with $\mu\ge2^{-c}$ (README Facts 1.1 and 1.2), and $(1+\sqrt c)^22^c/(c-1)$ is increasing on the integers $c\ge2$.

**For HIT ([[S45263]]).** Part 2 proves HIT, with a linear bound, for families of bounded modular width: those that a recursive decomposition along compatible subcubes breaks into pieces of at most $c_0$ tiles. $\mathcal C_3$ contains non-tree families, such as the pinwheel $\{01{*},{*}01,1{*}0\}$ with members substituted into its tiles, which [[S45261]] does not cover. Part 1 shows that the subcube method reaches HIT with exponent $C\ge1$ if and only if it does on prime families. Products are reducible, so a counterexample to HIT through $\xi_{\rm sub}$ must be prime. With [[S45262]], part 2 gives extent linear in the list size for the laminar product lists whose hitting families lie in $\mathcal C_{c_0}$.

**Novelty.** Not checked. Compatible subcubes are modules of the family, in the sense of modular decomposition. Irreducible subcube partitions (Filmus et al., arXiv:2212.14685) are the analogue of prime families for partitions of the whole cube. I did not search for this reduction or for extent bounds there.

## Evidence

Proof file above, from a fresh-context agent (`README.md#04-agent-upper`, section 2), checked and rewritten by agent B, then corrected after the referee of [[S46100]]. LP computations of $\xi_{\rm sub}$ at $n\le8$ (`hit_lp.py`, `hit_part.py`, README section 02) found $\xi_{\rm sub}\le2c+1$ on every family tested, and $\xi_{\rm sub}\le c+2$ on the near-tilings of `hit_part.py`.

## History

- 2026-12-04 proved by agent B (claim S45263, run 85), replacing S46100 after its referee found the class definition too wide.
- 2026-12-04 refereed by a fresh-context referee (`07-referee-S46101.md`): Correct. Required fixes, all wording:
  - R1: the Evidence numbers ($\le2c+1$ on all tested families). Applied.
  - R2: the M1 count in Theorem D of the proof file. Applied.
  - R3: the "Hence" clause of part 1 should say $Z\ne\emptyset$. The Statement is immutable, and it defines $\xi_{\rm sub}$ only for $Z\ne\emptyset$, so the clause is read with $Z\ne\emptyset$. The class is proper: the pinwheel is prime with 3 tiles and not in $\mathcal C_2$. Status refereed.
