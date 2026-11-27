---
id: S38684
aliases: [S38684]
kind: theorem
title: A stabilizer-spanned space containing W_m tensor Psi whose unit-bra kernels are at most kappa_0 and which is invariant under every CZ network of the W_m block has dimension at least binom(ceil(m(1 - kappa_0/dim)), 3); in a stall in the window the optimal span is never unique
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38680, S38682, S38683, S38251, S38501, S38190]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [W-tower, BK-star, symmetry, CZ-network, uniqueness, choice-of-decomposition]
lean:
statement_sha: 431a1dbbd851df7b
---

## Statement

Let $m\ge3$, $\Psi\ne0$ on a qubit set $R$, $\Phi=W_m\otimes\Psi$ on $C\cup R$ with $|C|=m$, and let $V\ni\Phi$ be spanned by stabilizer states with $K=\dim V$ and $\dim(V\cap\ker\langle e_i|_C)\le\kappa_0$ for every $i\in C$. If $D_GV=V$ for every graph $G$ on $C$, where $D_G=\mathrm{diag}\big((-1)^{\sum_{ab\in G}x_ax_b}\big)\otimes I_R$, then $K\ge\binom{n}{3}$ with $n=\lceil m(1-\kappa_0/K)\rceil$. In particular, if $0<\epsilon<1$, $m\ge\max(12,88^{1/(1-\epsilon)})$, $\kappa_0\le K/2$ and $K<m^{2+\epsilon}$, no such $V$ is invariant under all $D_G$.

## Description

Proof.
- Take a basis $T$ of $V$ made of stabilizer states. $\langle e_i|_CV$ is spanned by the slices $\langle e_i|_Ct$, so at least $K-\kappa_0$ terms have $\langle e_i|_Ct\ne0$. Summing over $i$, some $t$ has $n_t\ge n$ nonzero unit slices.
- The $C$-support of $t$ is an affine flat, so it contains $e_a+e_b+e_c$ for distinct $a,b,c$ among them. Hence $\langle x|_CV\ne0$ for $\binom n3$ weight-$3$ strings $x$.
- The $D_G$ form an abelian group $\cong\mathbb F_2^{\binom m2}$, so an invariant $V$ is the sum of its isotypic parts. The character of $|x\rangle$, $G\mapsto(-1)^{|G\cap\binom{\mathrm{supp}\,x}2|}$, determines $\mathrm{supp}\,x$ when $|x|\ge2$. So the isotypic projector is $|x\rangle\langle x|_C\otimes I$, and $|x\rangle\otimes\langle x|_CV\subseteq V$.
- These are independent for distinct $x$, so $K\ge\binom n3$.
- Numbers: $n\ge m/2$, and for $m\ge12$, $\binom{\lceil m/2\rceil}3\ge\frac{5m^3}{432}>\frac{m^3}{87}$, which exceeds $m^{2+\epsilon}$ when $m^{1-\epsilon}>87$.

Where it applies. Unit bras satisfy $\chi(\langle e_i|_C\Phi)=\chi(\Psi)$, so $\dim(V\cap\ker\langle e_i|_C)\le K-\chi(\Psi)$ for every optimal span ([[S38680]]).
- In a stall $K<(1+\delta)\chi(\Psi)$ with $\delta\le1$: $\kappa_0=K-\chi(\Psi)<\frac\delta{1+\delta}K\le\frac K2$.
- On an optimal span where the kernel form of BK$^*$ ([[S38501]]) fails with $\delta'\le\frac12$: $\kappa_0<\delta'K\le\frac K2$.

In both cases, in the window $K<m^{2+\epsilon}$ no optimal span is CZ-invariant. A unique optimal span would be fixed by every Clifford symmetry ([[S38680]](3)), so **the optimal span of the tower is not unique** there.

Meaning for the choice of decomposition. The freedom in choosing $T$ is real: $\mathcal D_C$ has nontrivial orbits on the optimal spans. But by [[S38680]] the orbits carry no new collapse. Their intersections carry exactly the kernel of [[S38682]] (the part of $V\cap D_GV$ on $\{\sum_{ab\in G}x_ax_b=1\}$, killed by every $\langle e_i|_C$), which a counterexample caps at $\kappa_0$ ([[S38683]]).

Same count for partial invariance: invariance under all CZ networks on a subset $A\subseteq C$ forces $K\ge\binom{|A\cap S_t|}3$ for every term $t$ ($S_t$ its nonzero unit slices). So such $A$ have $|A|\le m-n_t+(6K)^{1/3}+2$.

$T\otimes T$ check: $m=1$ has no CZ network, so the statement is vacuous. It is $W$-specific through the unit-slice count and the weight-$3$ points of near-full flats.

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §1.5 (Theorem 1.5 and remarks).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
