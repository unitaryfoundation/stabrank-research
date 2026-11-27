---
id: S34737
aliases: [S34737]
kind: theorem
title: reduction - LG(K) implies every decomposition of D^n_3 with E-multiplicity at most K has at least binom(n,3)/C(K) terms (so LG(2) answers S34557 and gives P(n) = Omega(n^3)); LG with C(K) <= C_0 K^alpha gives chi(D^n_3) >= c n^(3/(1+alpha))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0302, S34732]
assumes: [S34736]
concludes: [S34557, S34738]
related: [S34734, S34730, S34731, S34554]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, reduction, restricted-class]
lean:
statement_sha: 421fcc8cfdc0cf57
---

## Statement

Let $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$. (a) If [[S34736]] holds for a given $K$ with constant $C(K)$, then every finite set $T$ of stabilizer states with nonzero coefficients such that $\sum_sc_ss=\delta_{n,3}$ on $\{x:|x|\equiv3\ (4)\}$, and such that every $x\in E_n$ lies in at most $K$ supports, has $|T|\ge\binom n3/C(K)$. In particular, for $K=2$, every decomposition of $\delta_{n,3}$ in which each point of $E_n$ lies in at most two supports has at least $\binom n3/C(2)$ terms, and $P(n)\ge\binom n3/C(2)-1$ for the $P(n)$ of [[S34734]]. (b) If [[S34736]] holds for every $K$ with $C(K)\le C_0K^\alpha$, then $\chi(D^n_3)\ge(\binom n3/C_0)^{1/(1+\alpha)}$ for all $n$.

## Description

Proof. (a) The $E$-components of [[S34732]] are cancelling groups, each of $E$-multiplicity $\le K$. Each is nonzero on at most $C(K)|C_i|$ triples, and together they are nonzero on all $\binom n3$ of them. The star of any admissible family in [[S34734]] has multiplicity $2$ and $P(n)+1$ terms. (b) Every such $T$ has $E$-multiplicity $\le|T|$, so $\binom n3\le C_0|T|^{1+\alpha}$; decompositions of $D^n_3$ are of this kind.

Readings.
- (a) at $K=2$ answers [[S34557]] positively, with a cubic rather than quadratic bound.
- (b) is superlinear for $\alpha<2$ ([[S33281]]) and quadratic for $\alpha\le\frac12$, which with [[S0302]] gives $\chi(T^{\otimes M})=\Omega(M^2)$.

The general problem is the multiplicity class at $K=|T|$, so (b) is the general problem restated, not a weakening of it.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.6 (Proposition 1.7).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
