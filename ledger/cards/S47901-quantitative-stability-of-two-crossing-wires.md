---
id: S47901
aliases: [S47901]
kind: question
title: "Quantitative planar stability of two crossing identity wires - deficit at most W_x h_2(alpha)/(1-alpha) at relative Frobenius error alpha"
status: deprecated
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S47900]
assumes: []
concludes: []
related: [S47823, S41801, S41575, S47906, S47911, S47912]
proofs: []
referees: []
superseded_by: S47912
tags: [approximate-rank, asymptotic-spectrum, T-state, planar-stability, unchecked-import]
statement_sha: 93775af812e4b96d
---

## Statement

For $0<x<1$ put $y_x=\sqrt{1-x^2}$, $A=(x,y_x)$, $B=(-x,y_x)$, $A'=-A$, $B'=-B$ and $W_x=2(x+y_x)$. For integers $n_A,n_B\ge0$ with $n_A+n_B\ge1$ let $I_{n_A,n_B}$ be the identity matrix of size $2^{n_A+n_B}$, read as a tensor with four legs: row registers of $n_A$ and $n_B$ qubits at $A$ and $B$, column registers of $n_A$ and $n_B$ qubits at $A'$ and $B'$. Put $w=2(n_A+n_B)$ and let $h_2$ be the binary entropy function. Is the following true? For all such $x,n_A,n_B$ and every complex tensor $X$ of the format of $I_{n_A,n_B}$ with
$$\alpha=\log_2\Bigl(1+\frac{3\,\|I_{n_A,n_B}-X\|_F}{\|I_{n_A,n_B}\|_F}\Bigr)<1,$$
$$(1-\alpha)\Bigl(w-\sup_HH(X)\Bigr)\le W_x\,h_2(\alpha),$$
where the supremum is over all compatible planar systems $H$ ([[S47900]]) and $H(X)$ is the value of $X$ with its legs at $A,B,A',B'$.

## Description

The Hypothesis of the projector version of the manuscript, and the one open input of [[S47906]], [[S47908]] and [[S47911]]. The identity is two wires, from $A'$ to $A$ and from $B'$ to $B$, each of length $2$, so every system gives it the value $w$; the question is whether a tensor at small relative Frobenius distance can lose more than a bounded amount in every system at once. It is stronger than [[S47823]] ([[S47902]]): every $x$, unequal bundles, and a loss $o(1)$ in place of $o(k)$.

Source. It is an instance of the final clause of Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry* (December 2026), with $Y=I_{n_A,n_B}$, $Z=X$, $L=Y-X$, $G=0$: the geometric term $K_L$ vanishes because all four corners are at distance $1$ from the origin, and the three-point entropy reduces to $h_2(\alpha)$. Theorem 8.1 assumes a modular spectral flat of dimension two, which is the preprint's Theorem 5.8. The supremum there is over the ordinary complex systems on the whole plane, which are compatible planar systems, so the supremum here is at least as large. The derivation is written out in the audit. The statements were compared with the preprint's LaTeX through a fetch agent's restatement; **no proof in the preprint has been checked by this project**, and the card stays open until Theorem 5.8 at dimension two and Theorem 8.1 are refereed, as was done for the earlier preprint in [[S42165]].

A robust gap at a single spectral point ([[S41575]]) is not needed: the supremum is taken separately for each $X$.

## Evidence

`attacks/auto-S41800-projector-chain/README.md`, Section 2 (statement-level audit against the preprint at commit `0a7d702ba75db81ba09de7600adeefcd637588c1` of `github.com/openai/math`). `attacks/auto-S41800-projector-chain/projector-paper.tex`, Hypothesis "Stability of crossing wires" and the paragraph after it.

## History

- 2026-12-13 stated as the open input of the projector version. Not a theorem of this ledger: its source is an unrefereed preprint.
- 2026-12-14 answered: yes, by [[S47912]], which cards the same statement as a theorem from the preprint, at the owner's request and by the convention of [[S43101]]. The preprint's proof is still unchecked here; the sentence in the Description that the card stays open until Theorems 5.8 and 8.1 are refereed describes the state before this decision, and what it asks for is now the way to move S47912 from `proved` to `refereed`. The builder does not allow a question card to be proved, so, as for [[S41810]], the question is closed as `deprecated` with `superseded_by: S47912`: it is answered, not withdrawn. The reductions that assume it ([[S47902]], [[S47908]], [[S47911]]) are unchanged; their unconditional forms are [[S47913]] and [[S47914]].
