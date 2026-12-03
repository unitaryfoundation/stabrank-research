---
id: S44860
aliases: [S44860]
kind: theorem
title: Stabilizer lists whose states have at most L distinct stabilizer groups modulo phases have frames of at most (2L)^(3^(L-1)-1) k^(3^(L-1)) stabilizer states with Gram eigenvalues in (3/4, 5/4), uniformly in n - HF for every fixed L, and HF_qp's conclusion when L <= 1 + log_3 log_2(2k)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-few-lagrangians
uses: [S0001, S2301, S44620]
assumes: []
concludes: []
related: [S43742, S44101, S44100, S44460, S43822]
proofs: [attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians]
referees: [attacks/auto-S43742-few-lagrangians/referees.md#02-referee-s44860]
superseded_by:
lean:
tags: [conditioning, gram, superspace, extent, stabilizer-geometry, NORM-BASED]
statement_sha: 9d3790b329317771
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases, as in [[S44620]]. Let $L\ge1$, and let $s_1,\dots,s_k$ ($k\ge1$) be unit stabilizer states on $n$ qubits such that $\{L_{s_1},\dots,L_{s_k}\}$ has at most $L$ elements. Then there is a set $U$ of unit stabilizer states on $n$ qubits with the following properties.

1. $\mathrm{span}\{s_1,\dots,s_k\}\subseteq\mathrm{span}\,U$.
2. $|U|\le(2L)^{3^{L-1}-1}k^{3^{L-1}}$.
3. Every eigenvalue of the Gram matrix of $U$ lies in $(3/4,5/4)$.
4. $\{L_u:u\in U\}$ has at most $L$ elements.

Consequently every $v\in\mathrm{span}\{s_i\}$ has $\xi(v)\le\frac43|U|\,\|v\|^2$. If moreover $3^{L-1}\le\log_2(2k)$, then $|U|\le2^{2\log_2^2(2k)}$.

## Description

**Proof** (`attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`). NORM-BASED.
- The states sharing a Lagrangian $\Lambda$ are part of the orthonormal basis of joint eigenvectors of $\Lambda$.
- By [[S44620]](1), states from classes with Lagrangians at distance $d$ have overlaps $0$ or $2^{-d/2}$. So two classes with $2^d\ge4L^2K^2$, where $K$ is the current total size, have a cross Gram block of norm at most $1/(4L)$.
- When two classes are closer, merge them. Replace both by every basis element of the first class lying in a sector of $\Lambda_i\cap\Lambda_j$ that they meet. Each sector has dimension $2^d$ and is spanned by these elements, so the total grows by at most a factor $2^d<4L^2K^2$.
- After at most $L-1$ merges, block Gershgorin gives the eigenvalue bounds. The extent bound follows from the definition of extent ([[S2301]]).
- The construction gives more than item 4: every element of $U$ has one of the input Lagrangians, $U\subseteq\bigcup_j\mathcal B(\Lambda_j)$ with $\Lambda_j\in\{L_{s_1},\dots,L_{s_k}\}$. Each class stays inside the basis of its own input Lagrangian through every merge. [[S44940]] uses this.

**What it says for HF ([[S43742]]).**
- HF holds, with the list mapped into a frame of Gram floor $3/4$, for every family of lists with a bounded number of distinct Lagrangians. The exponent is $3^{L-1}$ and the bound is uniform in $n$.
- For $L=2$, with the $Z$-type and $X$-type Lagrangians, each state is a word over $\{0,1\}$ only or over $\{+,-\}$ only, so the lists use the four dependent letters $0,1,+,-$ on a qubit. A mixed word such as $|0{+}\rangle$ has a third Lagrangian, so general product lists over these letters are not covered. These lists are outside [[S44460]] and [[S44820]]; [[S44100]] gives only a quasi-polynomial frame there.
- The quasi-polynomial clause gives the conclusion of HF_qp ([[S44101]]) with $A=a=2$ for lists with at most $1+\log_3\log_2(2k)$ distinct Lagrangians.

**What it does not say.**
- General lists have up to $k$ distinct Lagrangians, and the bound is then useless.
- The frame $U$ does not lie in the span, so the theorem says nothing about IN-SPAN ([[S43822]]).
- The merge is needed. The list $\{|x\rangle:x\in W\}\cup\{H^{\otimes n}|y\rangle:y\in W^\perp\}$ has two Lagrangians and is linearly dependent. At $\dim W=n/2$ it has $2^D=k^2/4$, so the scale $2^D\gtrsim k^2$ of the merge rule is the right one up to the factor $L^2$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S43742, pull request 152); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S44860`: Correct, with no required fixes.
  - It re-derived Lemmas 1-3, the merge invariant, the size recursion $g_r=(2L)^{3^r-1}k^{3^r}$, the end bound $\|G_{ij}\|\le1/(4L)$, the extent and quasi-polynomial clauses, and the $W$, $W^\perp$ example.
  - It checked the cases $L=1$ and $L=2$ at $n=1,2$.
  - Optional fixes 1-5 are applied in the proof file and here: the reduction to $L\le k$, $\le$ in the extent line, the converse in the definition of $\mathcal B(L)$, the $L=2$ example restricted to pure $\{0,1\}$ or $\{+,-\}$ words, and "$n$ even".
  - Status refereed.
- 2026-12-03 agent E (pull request 154) recorded in the Description that the construction keeps every frame element on an input Lagrangian. The S44940 referee (`attacks/auto-S4580-few-classes/referees.md#02-referee-s44940`) checked this against the proof file. S44820, now merged, is cited directly.
