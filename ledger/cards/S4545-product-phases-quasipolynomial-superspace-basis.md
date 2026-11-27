---
id: S4545
aliases: [S4545]
kind: theorem
title: Every span of s product phases lies in a space with a product phase basis of Gram eigenvalue at least 1/2 and dimension s^O(log s)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4541, S4544, S4461]
assumes: []
concludes: []
related: [S4544, S4498, S4461, S4547]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U02.md]
superseded_by:
tags: [gram, conditioning, phase-basis, superspace, product-states, round40]
lean:
statement_sha: 95aee8083c77204f
---

## Statement

Let $S$ be a list of $s\ge2$ product phases $\prod_k\omega_k^{x_k}$, $\omega\in\mu_4^n$, on $\mathbb F_2^n$. Let $r_0=\lceil2\log_2(2s)\rceil$, $N_0=(r_0-1)\binom s2$. Then there is a space $W\supseteq\mathrm{span}(S)$ with a basis of product phases of Gram least eigenvalue at least $\frac12$, and
$$\dim W\le s\,(1+N_0)^{\lfloor\log_{4/3}s\rfloor}.$$
So $\log_2\dim W=O(\log^2s)$. Consequently every $v\in\mathrm{span}(S)$ has $\log_2(\xi(v)/\|v\|^2)=O(\log^2s)$. This class contains the chain of S4461(1) and the span $V_L$ of S4541, where $\lambda^*(V_L)=2^{-s/2}$.

## Description

The relaxed form of round 40 line M01, quasipolynomially, on a class where the span itself can have no good phase basis: conditioning is restored by leaving the span. Proof: choose the bits as in Step 1 of S4544. On a bit there are at most four letters $\omega^x$. Take the most frequent letter $\ell$ and the orthonormal pair $e_0=\ell$, $e_1=\ell(-1)^{x}$, both phases. Every letter is a combination of the two, and $\ell$ has no $e_1$ part. So $W(L)=e_0\otimes W(L_0)\oplus e_1\otimes W(L_1)$, with $|L_1|\le\frac34|L|$. Leaves are near-orthogonal lists, by Gershgorin. The sum is orthogonal, so conditioning does not degrade with depth. This is a decision tree on qubits with the two local bases, each string going down one branch or both.

For exact targets one does better: S4498(3) and S4546. Whether $\dim W$ can be made polynomial in $s$ is open.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 5 (Theorem 5.2).

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U02.md`): Correct. Orthogonal splitting on $e_0,e_1$ and Gershgorin at leaves give $\lambda\ge\frac12$. $D(t,k)\le s\,g(\lfloor\log_{4/3}t\rfloor,k)\le s(1+k)^{\cdots}$ rechecked. $s=2$ gives $32$. Hand run on $V_1$ gives basis $1,Z_x,Z_y$
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
