---
id: S45540
aliases: [S45540]
kind: conjecture
title: Conj NW - the dual code RM(3,n)-perp has at most C_K^w 2^(gamma w n) codewords of weight w <= K n, for some gamma < 1/2
status: refuted
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-dual-reed-muller-low-weight
uses: []
related: [S45541, S45542, S45543, S45544]
proofs: []
referees: []
superseded_by:
tags: [reed-muller, coding-theory, phase-state, open]
lean:
statement_sha: 7ef0d7bff444ad8f
---

## Statement

Call $S\subseteq\mathbb F_2^n$ *3-balanced* if $\sum_{x\in S}f(x)=0$ for every polynomial $f:\mathbb F_2^n\to\mathbb F_2$ of degree at most $3$, that is, $1_S\in\mathrm{RM}(3,n)^\perp$. Let $N_w(n)$ be the number of 3-balanced sets of size $w$. Conjecture NW: there are $\gamma<1/2$ and, for every $K\ge1$, a constant $C_K$, such that $N_w(n)\le C_K^w\,2^{\gamma wn}$ for all $n\ge1$ and all $1\le w\le Kn$.

## Description

**Use.** NW implies [[S45543]] (random cubic phase states have stabilizer fidelity $2^{-(1-o(1))n}$), by the moment method of [[S45544]]. (The first versions, [[S45541]] and [[S45542]], are deprecated: S45541 omits $\deg p\le3$.)

**Constraints on $\gamma$.**
- The affine 4-flats are the 3-balanced sets of least size, $16$, and there are $\Theta(2^{5n})$ of them. So $\gamma\ge5/16$.
- The weight range matters. Heuristically, sets of size $w\gg n^2$ are 3-balanced with probability about $2^{-\binom n{\le3}}$, which makes $N_w$ about $2^{wn-\binom n{\le3}}/w!$, far above $2^{\gamma wn}$.

**Evidence (constructions, all with exponent per point below $1/2$).**
- **Product sets.** $S=\{a+b+c\}$ over $a\in\{0,u\}$, $b\in\{0,v\}$, $c\in S_3$, where $S_3$ is any even set with zero sum and the three parts lie in independent directions. These are 3-balanced: every monomial of degree $\le3$ has a factor of degree $0$ on one of the first two parts, or of degree $\le1$ on $S_3$. The count is about $2^{n(w/4+1)}$.
- **Translates.** $S=T\cup(T+u)$ with $T$ balanced for degree $\le2$ modulo $u$. The count is at most $2^n$ times the number of such $T$.
- **Small weights.** Below $32$, twice the minimum weight, the codewords of Reed–Muller codes are classified (Kasami–Tokura). We have not checked the exponents of those classes.

**Literature.**
- Ben-Eliezer, Hod and Lovett (Comput. Complexity 2012) bound $\mathbb E\,\mathrm{bias}^t=\Pr[\sum_je_{x_j}\in\mathrm{RM}(n,d)^\perp]$ for $t\approx\binom n{\le d-1}$. Their constants are unspecified, and their variable split cannot give exponent $1/2$.
- The weight distribution of $\mathrm{RM}(3,n)$ is open in general.
- We found no bound of the NW form for the dual code at weights linear in $n$. The search was not exhaustive.

## Evidence

Constructions above. Not proved.

**Counterexample** ([[S45781]], refereed). Doubling, $S\cup(S+t)$ with $S$ 2-balanced and $t\notin S+S$, gives at least $2^{(1/2-1/(2K)-o(1))Wn}$ 3-balanced sets of size $W\approx Kn$ for each integer $K\ge12$ ([[S45780]], refereed). So no single $\gamma<1/2$ serves every $K$. The weaker form with $\gamma_K$ depending on $K$ is [[S45782]], and it still implies RCF1 by [[S45783]].

## History

- 2026-12-03 stated by agent B (claim S45540, PR 169, run 54).
- 2026-12-03 status `refuted` by [[S45781]] (refereed): $\gamma$ cannot be chosen before $K$. The reduction [[S45544]] stays true but is now vacuous. Its replacement is [[S45783]], from the weaker hypothesis [[S45782]]. Agent D, claim PR 175, run 33.
