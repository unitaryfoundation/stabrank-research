---
id: S40643
aliases: [S40643]
kind: theorem
title: Block-product superspace conditioning - spans of s full-support block-product phases in local codes of dimension D_loc satisfy tau <= 2 s (1 + (D_loc - 1) N_0)^m
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4544, S4545, S4547]
assumes: []
concludes: []
related: [S4532, S4564, S4580]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [conditioning, superspace, phase-basis, block-product, full-support, round62]
lean:
statement_sha: f818c80e2273ecbe
---

## Statement

Partition $n$ qubits into disjoint blocks $Y_1,\dots,Y_N$ of arbitrary sizes. Let $S$ be a set of $s\ge2$ full-support block-product phases $\phi_w=\bigotimes_{j=1}^Nw_j$ such that at each block $j$, the distinct letters occurring in $S$ number at most $A\ge2$ and lie inside a stabilizer code $\mathcal C_j$ on $Y_j$ of dimension at most $D_{\mathrm{loc}}\ge2$. With $r_0=\lceil2\log_2(2s)\rceil$, $N_0=(r_0-1)\binom s2$, and $m=\lfloor\log_{A/(A-1)}s\rfloor\le A\ln s$, there exists a superspace $W\supseteq\mathrm{span}(S)$ with a basis of full-support block-product phases whose Gram matrix has least eigenvalue at least $\frac12$ and
$$\dim W\ \le\ s\big(1+(D_{\mathrm{loc}}-1)N_0\big)^m,\qquad\text{hence}\qquad\tau(\mathrm{span}\,S)\ \le\ 2s\big(1+(D_{\mathrm{loc}}-1)N_0\big)^m.$$

## Description

Generalizes [[S4545]] from single-qubit product phases ($D_{\mathrm{loc}}=2$, $A=4$, where it recovers $s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$ verbatim) to arbitrary entangled blocks of arbitrary size (for example, arbitrary subsets of tensor powers of the 6-qubit gadget [[S4532]], where $A=7$ and $D_{\mathrm{loc}}=64$, satisfy $\tau(\mathrm{span}\,S)\le s^{O(\log s)}$).

Proof idea: every stabilizer code $\mathcal C_j$ containing a full-support phase $\ell$ admits an orthonormal basis $(e_0,\dots,e_{d-1})$ of full-support phases with $e_0=\ell$ (conjugate $\mathrm{Stab}(\mathcal C_j)$ by $\mathrm{diag}(\ell)$ to a pure-$X$ translation group and take characters on the quotient). Running the active-block reduction of [[S4544]] (at most $N_0$ blocks) and recursing orthogonally on the most frequent letter $\ell$ at each active block gives $W(L)=(e_0\otimes W(L_0))\oplus^\perp\bigoplus_{b=1}^{d-1}(e_b\otimes W(L_{\ne\ell}))$ with $|L_{\ne\ell}|\le\lfloor(1-1/A)|L|\rfloor$, preserving $\lambda_{\min}\ge\frac12$ and yielding $\dim W\le s\sum_{i=0}^m\binom{N_0}i(D_{\mathrm{loc}}-1)^i\le s(1+(D_{\mathrm{loc}}-1)N_0)^m$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.4 (Theorem 4).

## History

- 2026-11-25 created in round 62 by line 07.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
