---
id: S42005
aliases: [S42005]
kind: question
title: Q - is the ratio R_2 / C_2 of a bilinear rank method bounded - largest rank of Phi(psi x psi) against largest rank on products of two stabilizer states
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42005-bilinear-rank-methods
uses: [S0001]
assumes: []
concludes: []
related: [S42002, S42000, S41800]
proofs: []
referees: []
superseded_by:
tags: [flattening, certificate, barrier, open]
lean:
statement_sha: 4222079681aa1a2f
---

## Statement

Let $N=2^n$. For a linear map $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$ put
$$R_2(\Phi)=\max_{\psi\in\mathbb C^N}\mathrm{rank}\,\Phi(\psi\otimes\psi),\qquad C_2(\Phi)=\max_{s,s'}\mathrm{rank}\,\Phi(s\otimes s'),$$
the second maximum over pairs of $n$-qubit stabilizer states. Is
$$\sup_{n\ge1}\ \sup_{\Phi\ne0}\ \frac{R_2(\Phi)}{C_2(\Phi)}$$
finite?

## Description

Answer, found the day the question was stated: yes, the supremum is finite, and it is below $4$. [[S42006]] proves $R_2<4C_2$ for every $\Phi$ by applying [[S42002]] to one slot at a time. The paragraphs below are the question as first written. Two things in them turned out wrong: the question was not "open in both directions", and the first bullet under "Why it matters" describes something that cannot happen. What is left of the degree-two idea is the symmetric count, [[S42007]].

What it asks. Whether rank methods of degree two are as weak as those of degree one. If $\psi=\sum_{j\le r}c_js_j$ then $\psi\otimes\psi=\sum_{j,k}c_jc_k\,s_j\otimes s_k$, so $\chi(\psi)^2\ge\mathrm{rank}\,\Phi(\psi\otimes\psi)/C_2(\Phi)$ for every such $\Phi$. For degree one the answer is known: [[S42002]] gives ratio below $2$, because stabilizer states are a 2-design. Products of two stabilizer states are not a 2-design on $\mathbb C^N\otimes\mathbb C^N$, and the proof of [[S42002]] leaves two mixed marginals uncontrolled, so the question is open in both directions.

Why it matters, either way.
- If the supremum is infinite and some family has $R_2/C_2$ growing on $\psi=T^{\otimes n}$, that is a new kind of lower bound on $\chi(T^{\otimes n})$, and with a flat spectrum on the target the argument of [[S42000]] makes it a bound at fixed error, which is what [[S41800]] needs. A ratio of $n^{4+\epsilon}$ would settle [[S41800]].
- If the supremum is finite, the barrier of [[S42002]] extends to degree two, and the same question at degree $k$ becomes the natural conjecture.

This is exploratory work in the sense of `AGENT-BRIEF.md`: the link to [[S41800]] is the first bullet, and it is a hypothesis.

Known so far (`attacks/auto-S41800-literature-watch/08-degree-k-note.md`): a tensor square $\Phi_1\otimes\Phi_1$ of a linear flattening has ratio below $4$; the rearrangement $[\psi(x)\psi(x\oplus a)]_{a,x}$ and the Pauli expansion of $\psi\psi^\dagger$ (which is not complex-bilinear) have full rank on cross terms between different stabilizer states.

## Evidence

`attacks/auto-S42005-bilinear-rank-methods/01-barrier.md` and `attacks/auto-S42005-bilinear-rank-methods/02-construction.md`: two agents, one asked to bound the ratio and one to build a counterexample, independently reached $R_2<4C_2$ by the same two-step argument, and the exact value $\rho_1(n)^2$ of the supremum at each $n$ ($36/25$ at $n=1$).

## Attempts

- 2026-12-02 `attacks/auto-S42005-bilinear-rank-methods/01-barrier.md` **partial**: a single second-moment average over pairs of independent stabilizer states, the direct extension of the proof of [[S42002]]; output scaling controls two of the four purities and the mixed ones can be as large as $R^2$, so on an explicit balanced map the method gives only $C_2\gtrsim B_2/(2N)$. The slot-by-slot argument avoids this and settles the question ([[S42006]]).

## History

- 2026-12-02 stated by the autonomous agent (run 14) as an exploratory claim after [[S42002]].
