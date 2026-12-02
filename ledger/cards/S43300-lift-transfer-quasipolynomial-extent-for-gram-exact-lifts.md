---
id: S43300
aliases: [S43300]
kind: theorem
title: lift transfer - a span of s full-support phases that lifts to product phases over linear forms with the Gram matrix preserved has extent ratio 2^(O(log^2 s)), in particular for w-sparse lifts over 2w-wise independent forms
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S4580-lift-restrict
uses: [S0001, S2301, S4545]
assumes: []
concludes: []
related: [S4580, S39565, S4547, S3505, S4541, S40641, S42820, S39404]
proofs: [attacks/auto-S4580-lift-restrict/README.md#03-lift-transfer]
referees: [attacks/auto-S4580-lift-restrict/referees.md#04-referee-s43300]
superseded_by:
tags: [extent, conditioning, full-support, product-states, superspace, NORM-BASED]
lean:
statement_sha: 9a0bed3e741e1080
---

## Statement

Let $\ell_1,\dots,\ell_L$ be linear forms on $\mathbb F_2^n$, $M x=(\ell_j(x))_{j\le L}$, and $Rf=f\circ M$ for functions $f$ on $\mathbb F_2^L$. Use $\langle f,g\rangle=\mathbb E\bar fg$ on each space, and identify a function $v$ on $\mathbb F_2^n$ with the vector $2^{-n/2}\sum_xv(x)|x\rangle$. A product phase is $p(y)=\prod_j\omega_j^{y_j}$ with $\omega\in\mu_4^L$. Let $P$ be the span of product phases $p_1,\dots,p_s$ ($s\ge2$) and $D(s)=s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$ with $N_0=(\lceil2\log_2(2s)\rceil-1)\binom s2$. Then:

1. each $Rp_a$ is a $\mathbb Z_4$-quadratic phase on $\mathbb F_2^n$, and every $u\in P$ satisfies $\xi(Ru)\le2D(s)\,\|u\|^2$;
2. if $\langle Rp_a,Rp_b\rangle=\langle p_a,p_b\rangle$ for all $a,b$, then every $v\in R(P)$ satisfies $\xi(v)\le2D(s)\|v\|^2$ and $|v(x)|^2\le2D(s)\|v\|^2$ for all $x$;
3. the hypothesis of (2) holds whenever, for every pair $a\ne b$, the forms $\ell_j$ with $j$ in $D(p_a,p_b)=\{j:\omega_{a,j}\ne\omega_{b,j}\}$ are linearly independent; in particular whenever each $p_a$ has at most $w$ letters different from $1$ and every $2w$ of the forms $\ell_1,\dots,\ell_L$ are linearly independent.

## Description

Proof (`README.md#03-lift-transfer`, with Lemma 1 of `README.md#01-restriction-formula`). Restricting a product phase gives $i^{\sum_jc_j\ell_j(x)}$, and the lift $\ell(x)\equiv\sum_{i\in A}x_i-2e_2(x_A)\pmod4$ makes it $\mathbb Z_4$-quadratic. For (1), expand $u$ in the product-phase basis of the superspace of [[S4545]] (dimension at most $D(s)$, Gram at least $\frac12$), restrict term by term, and apply Cauchy-Schwarz. For (2), the preserved Gram gives $\|Ru\|=\|u\|$. For (3), $\mathbb E_x\prod_jf_j(\ell_j(x))=\sum_{T\in\mathcal C^\perp}\prod_{j\in T}\beta_j\prod_{j\notin T}\alpha_j$ with $f_j=\alpha_j+\beta_j(-1)^y$: only relations $T$ among the forms indexed by $D(p_a,p_b)$ contribute beyond $T=\emptyset$. NORM-BASED.

What it says. Every span of full-support phases is the restriction of a product-phase span (the forms $x_i$ and $x_i\oplus x_{i'}$ suffice), and [[S4545]] conditions product-phase spans quasi-polynomially. The only loss in transferring that bound is the norm ratio $\|u\|^2/\|Ru\|^2$ of the lift (part 1), which vanishes when the lift preserves the Gram matrix of the generators. The class in (3) does not depend on $n$, and its forms need not be the coordinates of any single linear frame (there can be more of them than $n$). Inside it, a point function of $\mathbb F_2^\ell$ needs $2D(s)\ge2^\ell$, that is $2^{\Omega(\sqrt\ell)}$ phases, by the peak bound. This does not exclude the known delta constructions with $2^{\lceil\ell/2\rceil}$ phases, so the class says nothing yet about [[S39404]]. The hard part of [[S4580]] is the norm ratio of part (1) for lifts that do not preserve the Gram matrix. A weaker form of [[S4580]] (extent and peak rather than $\tau$, on a class of spans); it does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S4580-lift-restrict/README.md#03-lift-transfer` (Lemma 3, Theorem 4, Corollary 5) and `attacks/auto-S4580-lift-restrict/README.md#01-restriction-formula` (Lemma 1).

## History

- 2026-12-02 created by agent C (PR 108), status proved.
- 2026-12-02 refereed Correct by a fresh referee (`04-referee-S43300`). Reading of item 3: "every $2w$ of the forms are linearly independent" means every set of at most $2w$ of them (dual distance of $M\mathbb F_2^n$ above $2w$). Read literally it is vacuous when $L<2w$, and item 3 then fails ($n=L=1$, $\ell_1=0$, $w=1$, $p_1=(-1)^y$, $p_2=1$). Required fixes applied to the Description: the "no single linear frame" claim softened, and the claim that the known delta constructions leave the class removed (they use $2^{\lceil\ell/2\rceil}$ phases, for which $2D(s)\gg2^\ell$).
