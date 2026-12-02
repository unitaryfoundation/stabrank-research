---
id: S42209
aliases: [S42209]
kind: theorem
title: barrier - a product of m nonconstant forms that has degree at most d along every stabilizer direction has d >= m(N+1)/(2N); products of linear forms certify at most 2 in the directional-degree method
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42202, S42002, S42210]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md]
referees: [attacks/auto-S42202-dd-witnesses/02-referee-A.md]
superseded_by:
tags: [barrier, polynomial-method, fat-points]
lean:
statement_sha: 7a0acf5c9fab5c65
---

## Statement

Let $n\ge1$, $N=2^n$, $S$ the set of $n$-qubit stabilizer states, and $f=g_1g_2\cdots g_m$ a product of nonconstant homogeneous forms on $\mathbb C^N$ of total degree $k$. If $\partial_s^{d+1}f\equiv0$ for every $s\in S$ (that is, $f$ lies in the dual $J_{k,d}^\perp$ of [[S42200]]), then
$$d\ \ge\ \frac{N+1}{2N}\,m.$$
Consequently: if every irreducible factor of such an $f$ has degree at most $e$, then $k/d<2e$; a product of $k$ linear forms has $k/d<2N/(N+1)<2$; and a form in $J_{k,d}^\perp$ with $k/d\ge r$ has an irreducible factor of degree greater than $r/2$.

## Description

What it says. In the directional-degree method [[S42200]] a witness certifies $\chi\ge k/d$. Witnesses that factor into small pieces cannot certify more than twice the largest factor degree, whatever their value at the target state. In particular the product witnesses $\prod_i\langle h_i|x\rangle$ (covering bounds) certify at most rank 2, and a witness for Conjecture DD ([[S42202]], $k/d\ge n^{2+\epsilon}$) must have an irreducible factor of degree above $n^{2+\epsilon}/2$.

Proof (`01-witnesses.md`, Theorem 2.6). Let $\deg_sg$ be the degree of $\tau\mapsto g(x+\tau s)$ for generic $x$; it is additive over products (leading coefficients multiply in a domain), and $\partial_s^{d+1}f\equiv0$ means $\deg_sf\le d$. $\deg_sg\ge1$ unless $s\in K_g=\{v:\partial_vg\equiv0\}$, a proper subspace; for a unit $h\perp K_g$, $\langle h|s\rangle\ne0$ forces $s\notin K_g$. For $s$ uniform on the stabilizer states, $X=|\langle h|s\rangle|^2$ has $\mathbb EX=1/N$, $\mathbb EX^2=2/(N(N+1))$ (2-design), so Paley-Zygmund gives $\Pr[X>0]\ge(N+1)/(2N)$. Then $d\ge\mathbb E_s\deg_sf=\sum_i\mathbb E_s\deg_sg_i\ge m(N+1)/(2N)$. Strictness for linear forms (referee A): equality in Paley-Zygmund would force $X\in\{0,2/(N+1)\}$, so an orthonormal stabilizer basis would have $(N+1)/2$ nonzero overlaps with $h$, not an integer; hence $\Pr[X>0]>(N+1)/(2N)$ and $k/d<2N/(N+1)$. The last clause concerns nonzero forms.

Relation. The analogue, for this method, of the 2-design barrier [[S42002]] on linear rank methods, with the same input (the second moment of stabilizer states).

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 2.

## History

- 2026-12-02 created by agent E (pull request 24).
- 2026-12-02 refereed: Correct by fresh-context referee A (`02-referee-A.md`), who supplied the strictness line for $k/d<2N/(N+1)$. Referee B (`03-referee-B.md`): Fixable gap, minor, the same strictness step, with an integrality fix; both fixes added to `01-witnesses.md` 2.6 and the Description; Statement unchanged.
