---
id: S0690
aliases: [S0690]
kind: proposition
title: atom-algebra enlargement; two-strand sign chains become lattice-trivial at dimension M+1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0541, S0562, S0662]
assumes: []
concludes: []
related: [S0741, S0743, S0746, S0689, S0544, S0714, S0715, S0663]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, 2-adic, enlargement, sign-chains, atoms]
lean:
statement_sha: cd7186729589141e
---

## Statement

(i) Let $V$ be stabilizer-spanned with atoms $\mathcal A$ ([[S0541]]) and $W_{\mathcal A}=\mathrm{span}\{\mathbf 1_F:F\in\mathcal A\}$ its atom algebra ($\dim W_{\mathcal A}=|\mathcal A|$, $V\subseteq W_{\mathcal A}$). If every atom but at most one, $F^*$, is a flat, and some stabilizer state $s\in W_{\mathcal A}$ has $F^*\subseteq\mathrm{supp}\,s$, then $W_{\mathcal A}$ is stabilizer-spanned with $L_S(W_{\mathcal A})=L_{W_{\mathcal A}}=R^{\mathcal A}$, so every $t\in L_V$ has $e^{\min}(W_{\mathcal A},t)=0$. (ii) For the two-strand sign chains (Definition 3.1 of `attacks/round29-depth/03-catch-up.md`, a special case of [[S0562]]: $q_0=\ell_0\ell_1+\ell_2$, affine $q^k_a$ halving each flat), every piece, hence every element of $V$, is constant on each of the $4L+3$ disjoint sets $F^0_1\times0,F^0_2\times0,N_0\times0$ and $H^k_a\times k,N^k_a\times k$ ($1\le k\le L$, $a=1,2$), all flats except $N_0\times0$; the span $W$ of their indicators contains $V$, contains $u^0=\mathbf 1_{G_0\times0}$, and is lattice-trivial by the argument of (i). Hence every $t\in L_V$ has depth $0$ in a stabilizer-spanned space of dimension $4L+3=\dim V+1$.

## Description

(i): $s$ is atom-constant with unit values, so $\mathbf 1_{F^*}$ is a unit times $s$ minus unit multiples of the flat-atom indicators inside $\mathrm{supp}\,s$, all in $L_S$; the flat-atom indicators and $s$ span $W_{\mathcal A}$. (ii): $\mathbf 1_{N_0\times0}=u^0-\mathbf 1_{F^0_1\times0}-\mathbf 1_{F^0_2\times0}$. So route 03's chains, which have $a_{\max}=2L+2=(M+2)/2$ and refute every law in $M$ below $M/2$ (pending referee), are as shallow as possible after adding one dimension: their whole module, not only the target, dies. This answers route 07's Question 0.7(b) (S0746 context) positively for two-strand chains, at dimension $M+1$ (route 07 had depth $\le2$ for the target at dimension $M^2/2$, S0743). Depth that survives polynomial enlargement must come from non-flat atoms that no stabilizer state of the atom algebra can isolate.

Referee notes (route 14). (a) (ii) depends only on Definition 3.1 / S0662, not on the depth theorem S0663: constancy on the $4L+3$ sets and $\dim V=4L+2$ follow from the definition. For the dimension, use top-down elimination: at each level $k\ge1$, $u'^k_a$ and $\mathbf 1_{T^k_a}$ are independent once $B^k_a$ is gone, and at level $0$, $q_0$ is non-constant. The value $a_{\max}=2L+2$ quoted above is S0663's (pending). (b) Convention in (i): if $\mathcal A$ includes the zero atom of S0541, the Statement is still true; for applications read $\mathcal A$ as the atoms inside $\bigcup\mathrm{supp}$. (i) is the special case of S0714 in which every atom but one is a flat. (c) Route 05's S0715 uses the same $E$, whose $4L+3$ vectors span exactly the atom algebra. So $\dim(V+E)=M+1$, and S0715's "$\le2M$" is correct but not sharp. Route 07's S0743(3) (target only, dimension $\le M^2/2$, depth $\le2$) is weaker and consistent.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Section 6.8 (Enlargement); atom count checked exactly at $L=1$ (`uv run --with numpy python scripts/r29_04_slice.py TS1`: $7$ nonzero atoms, $a_{\max}=4$).

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct after fixes by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0690: (i) and (ii) re-derived from the definition alone, independence of the $4L+2$ pieces checked, comparison with S0714, S0715 and S0743; `uses` + S0101, S0662). Status set to refereed.
- 2026-10-12 archived by the coordinator (ledger review): correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\max}$, both closed by [[S0664]] and [[S0667]]; no open card depends on it; the sharper enlargement form is [[S0826]].
