---
id: S43300
aliases: [S43300]
kind: theorem
title: lift transfer - a span of s full-support phases that lifts to product phases over linear forms with the Gram matrix preserved has extent ratio 2^(O(log^2 s)), in particular for w-sparse lifts over 2w-wise independent forms
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S4580-lift-restrict
uses: [S0001, S2301, S4545]
assumes: []
concludes: []
related: [S4580, S39565, S4547, S3505, S4541, S40641, S42820, S39404]
proofs: [attacks/auto-S4580-lift-restrict/03-lift-transfer.md]
referees: []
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

Proof (`03-lift-transfer.md`, with Lemma 1 of `01-restriction-formula.md`). Restricting a product phase gives $i^{\sum_jc_j\ell_j(x)}$, and the lift $\ell(x)\equiv\sum_{i\in A}x_i-2e_2(x_A)\pmod4$ makes it $\mathbb Z_4$-quadratic. For (1), expand $u$ in the product-phase basis of the superspace of [[S4545]] (dimension at most $D(s)$, Gram at least $\frac12$), restrict term by term, and apply Cauchy-Schwarz. For (2), the preserved Gram gives $\|Ru\|=\|u\|$. For (3), $\mathbb E_x\prod_jf_j(\ell_j(x))=\sum_{T\in\mathcal C^\perp}\prod_{j\in T}\beta_j\prod_{j\notin T}\alpha_j$ with $f_j=\alpha_j+\beta_j(-1)^y$: only relations $T$ among the forms indexed by $D(p_a,p_b)$ contribute beyond $T=\emptyset$. NORM-BASED.

What it says. Every span of full-support phases is the restriction of a product-phase span (the forms $x_i$ and $x_i\oplus x_{i'}$ suffice), and [[S4545]] conditions product-phase spans quasi-polynomially. The only loss in transferring that bound is the norm ratio $\|u\|^2/\|Ru\|^2$ of the lift (part 1), which vanishes when the lift preserves the Gram matrix of the generators. The class in (3) is independent of $n$ and contains spans that are product in no single linear frame. Inside it, a point function of $\mathbb F_2^\ell$ needs $2^{\Omega(\sqrt\ell)}$ phases by the peak bound, so the quadratic full-support constructions of the delta (which use the weight-3 relations $x_1,x_2,x_1\oplus x_2$) must leave the class; this is where [[S4580]] and [[S39404]] are hard. A weaker form of [[S4580]] (extent and peak rather than $\tau$, on a class of spans); it does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S4580-lift-restrict/03-lift-transfer.md` (Lemma 3, Theorem 4, Corollary 5) and `attacks/auto-S4580-lift-restrict/01-restriction-formula.md` (Lemma 1).

## History

- 2026-12-02 created by agent C (PR 108), status proved.
