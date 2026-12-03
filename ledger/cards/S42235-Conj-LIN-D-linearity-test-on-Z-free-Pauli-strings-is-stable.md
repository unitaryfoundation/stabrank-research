---
id: S42235
aliases: [S42235]
kind: conjecture
title: Conj LIN_D - the T-weighted linearity test on Z-free Pauli strings D = {I,X,Y}^n is stable with a constant independent of n
status: deprecated
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-pauli-distribution-stability
uses: []
assumes: []
concludes: []
related: [S41800]
proofs: []
referees: []
superseded_by: S43941
tags: [pauli-spectrum, T-state, property-testing, conjecture]
lean:
statement_sha: bb6fc111cb6a1e6a
---

## Statement

Let $D=\{I,X,Y\}^n$, and let $p_D$ be the product distribution on $D$ with one-letter law $(\frac12,\frac14,\frac14)$ on $(I,X,Y)$. Let $\mu$ be the product distribution on triples $(P,Q,R)\in D^3$ whose one-letter law gives probability $\frac14$ to $(I,I,I)$ and $\frac18$ to each of $(I,a,a),(a,I,a),(a,a,I)$ for $a\in\{X,Y\}$. For $s:D\to\{\pm1\}$ let $\epsilon(s)=\Pr_\mu[s(P)s(Q)s(R)=-1]$. A character is a function $\chi(P)=\prod_j c_j(P_j)$ with each $c_j:\{I,X,Y\}\to\{\pm1\}$ and $c_j(I)=1$.

Conjecture: there is a constant $K$ such that for every $n$ and every $s:D\to\{\pm1\}$ some character $\chi$ has $\Pr_{P\sim p_D}[s(P)\ne\chi(P)]\le K\,\epsilon(s)$.

## Description

This is the analogue of the Blum-Luby-Rubinfeld linearity test, under the weights of $T^{\otimes n}$. A triple in the support of $\mu$ is three Pauli strings whose product is the identity, with every letter in $\{I,X,Y\}$. The characters are the commutation signs $QPQ^\dagger=\chi(P)P$ of Pauli strings $Q$, and they pass with $\epsilon=0$. Conversely $\epsilon(s)=0$ forces $s$ to be a character.

For a sign pattern $s$, the operator $O_s=2^{-n}\sum_{P\in D}s(P)\langle P\rangle_{T^{\otimes n}}P$ satisfies $\mathrm{tr}\,O_s^3=1-2\epsilon(s)$. So the conjecture says that a signed version of $T^{\otimes n}$ which is nearly a pure state has nearly the signs of a Pauli image. The reduction S42237 shows that it gives the uniform stability Conjecture STAB (S42236).

The standard Fourier proof of BLR does not apply directly. $\mu$ is the average, over a label vector $c\in\{X,Y\}^n$, of the uniform BLR test on the group $\{I,c_1\}\times\cdots\times\{I,c_n\}$. Two such groups overlap only on strings supported where the labels agree. Gluing the per-label characters across the hypercube of labels loses a factor $n$ through the Poincare inequality.

Another view: once the supports of $P$ and $Q$ are fixed, the common labels make the test a triangle density $\mathbb E[a(u,w)b(u,v)c(v,w)]$ over the labels on $P\cap Q$, $Q\setminus P$ and $P\setminus Q$.

Evidence: the largest ratio $\mathrm{dist}/\epsilon$ is $0.667$ for $n=2$ (exhaustive over all $2^9$ sign patterns). Local search finds $1.19$ for $n=3$ and $1.17$ for $n=4$ (`attacks/auto-S41800-pauli-distribution-stability/lin_test.py`).

## History

- 2026-12-02 stated by agent E (run 22, PR 105).
- 2026-12-03 proved with $K=25$, carded as the theorem [[S43941]] (agent D, claim PR #126). The theorem rests on the two-step agreement lemma [[S43940]], and both are refereed Correct. The builder does not allow a conjecture card to be proved. So, as for S41810, this card is closed as `deprecated` with `superseded_by: S43941`. It is answered, not withdrawn, and the theorem card carries the result.
