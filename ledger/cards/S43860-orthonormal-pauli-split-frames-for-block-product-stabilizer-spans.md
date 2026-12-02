---
id: S43860
aliases: [S43860]
kind: theorem
title: orthonormal Pauli-split frames for block-product spans - k stabilizer states that are products over a fixed partition into blocks of at most b qubits span a subspace of the span of at most sum_(i <= d) C(n,i) orthonormal block-product stabilizer states, d <= (2^(b+1)+2) ln k
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-block-local-frames
uses: [S0001, S2301, S40887]
assumes: []
concludes: []
related: [S4544, S40643, S4545, S42120, S43460, S41800]
proofs: [attacks/auto-S41800-block-local-frames/README.md#01-frame]
referees: [attacks/auto-S41800-block-local-frames/referees.md#01-referee-s43860]
superseded_by:
tags: [extent, conditioning, superspace, block-product, heavy-pauli, rebasis, NORM-BASED]
lean:
statement_sha: 7ee427e914c57104
---

## Statement

Let $b\ge1$, $n\ge0$, and let $\mathfrak B$ be a partition of $[n]$ into nonempty blocks of at most $b$ qubits. Call $\phi=\bigotimes_{B\in\mathfrak B}w_B$, with each $w_B$ a stabilizer state on the qubits of $B$, a block-product stabilizer state for $\mathfrak B$. Put $\theta_b=1-1/(2^{b+1}+2)$ and, for $k\ge1$, $d_b(k)=\lfloor\log_{1/\theta_b}k\rfloor$. Let $\phi_1,\dots,\phi_k$ ($k\ge1$) be block-product stabilizer states for $\mathfrak B$ and $V=\mathrm{span}\{\phi_1,\dots,\phi_k\}$. Then there is an orthonormal family $U$ of block-product stabilizer states for $\mathfrak B$ with $V\subseteq\mathrm{span}\,U$ and
$$|U|\le\sum_{i=0}^{\min(d_b(k),n)}\binom ni\le\min\big(2^n,\,(n+1)^{(2^{b+1}+2)\ln k}\big).$$
Consequently every $v\in V$ has stabilizer extent $\xi(v)\le|U|\,\|v\|^2$, every vector $\psi$ has $\|P_V\psi\|^2\le\sum_{u\in U}|\langle u|\psi\rangle|^2$, and $\tau_{\rm stab}(V)\le|U|$ with $\tau_{\rm stab}$ as in [[S40887]].

## Description

Proof (`README.md#01-frame`). Induction on $n$. On any block $B$ of $m\ge1$ qubits, an $m$-qubit stabilizer state is fixed up to sign by $2^m-1$ of the $4^m-1$ nonidentity Paulis, so some Pauli $P$ on $B$ fixes the letters at $B$ of at least $k/(2^b+1)$ of the states. Split $v=\Pi_+v+\Pi_-v$ with $\Pi_\pm=\frac12(I\pm P)$. A fixed state goes to one side, an unfixed one to both sides as $2^{-1/2}$ times a block-product stabilizer state. After a Clifford on $B$ taking $P$ to $Z_1$, each side is a list of block-product stabilizer states on $n-1$ qubits, and the smaller side has at most $\theta_bk$ rays. The two child frames lie in orthogonal eigenspaces, and their lifts form $U$. Counting with $\beta(k,n)\le\beta(k,n-1)+\beta(\lfloor\theta_bk\rfloor,n-1)$ gives the binomial sum, since $d_b(\lfloor\theta_bk\rfloor)\le d_b(k)-1$. No coefficient, residual or Gram eigenvalue of the list enters, so ill-conditioned block lists are covered. NORM-BASED.

Relation to known cards. [[S4544]] runs the recursion on the most frequent letter with an $n$-free count of active blocks and pays $1/A$ for $A$ letters per block; here the Pauli count pays $1/(2^b+1)$ for any number of letters, and the count is against $n$. [[S40643]] builds non-orthonormal frames for full-support block lists in local codes. The factor $n$ is the price of orthonormality: on $|0^n\rangle,|{+}^n\rangle$ the recursion uses $n+1$ leaves, while the pair is its own frame with $\lambda_{\min}=1-2^{-n/2}$.

Use: [[S43861]] (capture of $T^{\otimes n}$ by block-local lists).

## Evidence

`attacks/auto-S41800-block-local-frames/README.md#01-frame`.

## History

- 2026-12-02 created by agent E (claim S41800, pull request 124), status proved.
- 2026-12-02 refereed Correct by a fresh referee (`01-referee-S43860.md`): (F1)-(F3), the children, orthonormality and block form of $U$, the counting induction and base cases, the tail bounds and the three consequences checked; Statement matches the proof. Optional remarks applied to the proof (multiples of rays, induction for all $k$ at once, $-I\notin\langle\pm P,S_0\rangle$, the reason for $(n+1)^d$). Statement unchanged.
