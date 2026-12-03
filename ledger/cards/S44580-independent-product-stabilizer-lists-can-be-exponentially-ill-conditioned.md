---
id: S44580
aliases: [S44580]
kind: proposition
title: Independent product stabilizer lists can be exponentially ill-conditioned - N linearly independent product stabilizer states on N qubits, with rays |+>, |+i>, |-i> on each qubit, have Gram least eigenvalue at most 1/(2^N - 1), while their span has a product stabilizer basis with Gram least eigenvalue at least 3 - 2 sqrt 2; so sublists are not frames for product lists
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-independent-product-lists
uses: [S0001, S2301, S40887]
assumes: []
concludes: []
related: [S43742, S43822, S40641, S43860, S42120]
proofs: [attacks/auto-S43742-independent-product-lists/README.md#01-sublist-barrier]
referees: [attacks/auto-S43742-independent-product-lists/referees.md#02-referee-s44580]
superseded_by:
lean:
tags: [extent, conditioning, superspace, gram, block-product, barrier, NORM-BASED]
statement_sha: 018c3e59920357a9
---

## Statement

For every $N\ge1$, let $f_j=|{+}\rangle^{\otimes j}\otimes|{+}i\rangle^{\otimes(N-j)}$ for $0\le j\le N-1$. Let $e_j=|{+}\rangle^{\otimes j}\otimes|{-}i\rangle\otimes|{+}i\rangle^{\otimes(N-j-1)}$ for $0\le j\le N-2$, and $e_{N-1}=f_{N-1}$. Here $|{+}\rangle=(|0\rangle+|1\rangle)/\sqrt2$ and $|{\pm}i\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2$. Then $e_0,\dots,e_{N-1}$ are linearly independent $N$-qubit product stabilizer states, and the least eigenvalue of their Gram matrix is at most $1/(2^N-1)$. Their span $V$ equals $\mathrm{span}\{f_0,\dots,f_{N-1}\}$, and the Gram matrix of $(f_j)$ has least eigenvalue at least $3-2\sqrt2$. Consequently $\tau_{\rm stab}(V)\le(3+2\sqrt2)N$ ([[S40887]]), and $\xi(v)\le(3+2\sqrt2)N\|v\|^2$ for every $v\in V$, with $\xi$ the extent of [[S2301]].

## Description

Proof (`README.md#01-sublist-barrier`):
- The identity $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$ on one qubit gives $e_j=if_j+(1-i)f_{j+1}$. So $(e_j)$ is an upper bidiagonal, invertible transform of $(f_j)$ whose superdiagonal is larger than its diagonal by the factor $\sqrt2$.
- The coefficients $c_t=(1+i)^t$ for $t\le N-2$, with $c_{N-1}=-(1-i)c_{N-2}$, make every coefficient of $f_t$ with $t\ge1$ vanish. That leaves $\sum c_je_j=if_0$ with $\|c\|^2=2^N-1$.
- The $f_j$ have Gram entries $\rho^{l-j}$ with $\rho=(1-i)/2$, a Kac-Murdock-Szegő Toeplitz matrix. Its symbol, the Poisson kernel, is at least $(1-|\rho|)/(1+|\rho|)=3-2\sqrt2$.

NORM-BASED.

**What it closes.** This is a route on HF ([[S43742]]) and IN-SPAN ([[S43822]]) for product lists: use the list, or a maximal linearly independent sublist of it, as the frame. The route fails exponentially as soon as three rays occur on a qubit, even though the span here is polynomially conditioned. It is the product-state analogue of the compressed chain [[S40641]]. A frame for a product list must therefore in general be chosen, not extracted.
- With two rays per qubit, or linearly independent rays on each block, the list itself is a polynomial frame. These are pull requests 137 and 139 (S44380, S44460), pending and named here only.
- The quasi-polynomial frames of pull request 130 (S44100, pending, named only) are not sublists, and this card does not touch them.

## Evidence

`attacks/auto-S43742-independent-product-lists/README.md#01-sublist-barrier`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 143), status proved.
- 2026-12-03 refereed: Correct, no required fixes (fresh-context referee, `02-referee-S44580`, which also checked $N=2,3$ explicitly). Optional fixes 1-4 applied: fix 1 to this Description, fixes 2-4 to the proof. Status refereed.
