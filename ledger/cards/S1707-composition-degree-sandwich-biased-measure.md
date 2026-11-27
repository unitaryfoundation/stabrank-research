---
id: S1707
aliases: [S1707]
kind: proposition
title: block composition degree sandwich - deg^(p)(F) <= deg(F o g) <= deg^(p)(F) deg(g); bounded inner functions give no counterexample beyond the biased law
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373]
related: [S1486, S1425, S1421, S1708, S0314]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md, attacks/round36-referee/referee-N41.md]
superseded_by:
tags: [composition, approximate-degree, biased-measure, round30]
statement_sha: 6e6f30d86e38e73b
---

## Statement

For $h:\mathbb F_2^N\to\{0,1\}$, $q\in(0,1)$ and $\epsilon\in(0,\frac12)$ let $\deg^{(q)}_\epsilon(h)$ be the least degree of $P\in\mathbb F_2[z_1,\dots,z_N]$ with $\Pr_{z\sim\mu_q}[P(z)\ne h(z)]\le\epsilon$, $\mu_q$ the product measure with $\Pr[z_j=1]=q$, and $\deg_\epsilon=\deg^{(1/2)}_\epsilon$. Let $g:\mathbb F_2^m\to\{0,1\}$ be nonconstant with density $p$, $F:\mathbb F_2^k\to\{0,1\}$, and $(F\circ g)(x^1,\dots,x^k)=F(g(x^1),\dots,g(x^k))$. Then for $\epsilon_1+k\epsilon_2\le\epsilon$:
(a) $\deg^{(p)}_\epsilon(F)\le\deg_\epsilon(F\circ g)\le\deg^{(p)}_{\epsilon_1}(F)\cdot\deg_{\epsilon_2}(g)$, and $\deg_\epsilon(F\circ g)\le m\,\deg^{(p)}_\epsilon(F)$.
(b) $\chi(F\circ g)\ge\chi(F)$. Hence if $\deg_\epsilon(F\circ g)>C\chi(F\circ g)^\beta$ then $\deg^{(p)}_\epsilon(F)>(C/m)\chi(F)^\beta$.

## Description

(a) lower half: random-line embedding. With $a_j$ uniform in $g^{-1}(0)$, $b_j$ uniform in $g^{-1}(1)$, the affine map $z\mapsto x(z)$, $x^j=a_j+z_j(a_j+b_j)$, satisfies $g(x^j(z))=z_j$ and pushes $\mu_p$ to the uniform measure, so $P\circ x$ approximates $F$ under $\mu_p$ on average over $(a,b)$ with $\deg\le\deg P$. Upper half: substitute approximants and take a union bound over blocks; with the exact inner function, $\deg g\le m$. (b): restrict each block to a line $\{a_j,b_j\}$: after an affine change of coordinates (permutation Cliffords) this is a coordinate slice, and slices of stabilizer states are zero or stabilizer ([[S0373]] (1); [[S0314]] is the Dicke case), as in [[S1486]]'s Description. Reading: a counterexample to [[S1425]] by composition with a fixed inner function on $m$ qubits is a counterexample, with the same exponent, to the $p$-biased law [[S1708]] for the outer functions; degree multiplication under composition can only come from approximating the inner function at error $\epsilon/k$, where only the pointwise bound [[S1421]] (linear in $\chi(g)$) is known. The uniform law does not transfer to the biased one this way, since $\chi(F\circ g)$ can exceed $\chi(F)$ by a factor up to $(\chi(g)+1)^k$. Exact compositions on $\le6$ qubits: [[S1709]].

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 3, Lemma 3.1 and Corollary 3.2.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 7): random-line embedding (pushes $\mu_p$ to uniform, $g(x^j(z))=z_j$, degree preserved), substitution with the union bound over blocks, and (b) re-derived. `uses`: S0314 replaced by S0373 (the general slice fact); S0314 to `related`. Statement unchanged. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Minor. (a) and the line restriction in (b) re-derived. The "Hence" clause leaves $\beta$ unquantified and fails for $\beta<0$; it holds for $\beta\ge0$, the range of S1425. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
