---
id: S46340
aliases: [S46340]
kind: theorem
title: IN-FID and IN-SPAN fail on product lists - 3n-4 product stabilizer states with letters 0, 1, + (the cube and a partition of the cube minus three points) whose span contains a unit vector with in-span stabilizer fidelity exactly 3 2^(-n), so every in-span stabilizer basis has Gram floor at most 3(3n-4) 2^(-n)
status: refereed
priority: high
date: 2026-12-04
round: attacks/auto-S44540-subcube-lists
uses: [S0001]
assumes: []
concludes: []
related: [S44540, S43822, S42120, S43742, S43823, S44541, S44542, S45381, S44222, S45380, S44580, S44900, S44380]
proofs: [attacks/auto-S44540-subcube-lists/README.md#02-three-missing-points]
referees: [attacks/auto-S44540-subcube-lists/referees.md#03-referee-s46340]
superseded_by:
lean:
tags: [conditioning, stabilizer-geometry, extent, counterexample]
statement_sha: a1987917c125b4b9
---

## Statement

Let $n\ge2$. For a subcube $Q\subseteq\mathbb F_2^n$ let $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$; it is the product stabilizer state with letter $|{+}\rangle$ on the free coordinates of $Q$ and $|a\rangle$ on each coordinate fixed to $a\in\{0,1\}$. Let the pieces be the subcubes
$A_i=\{x:x_1=\dots=x_{i-1}=0,\ x_i=1\}$ ($3\le i\le n$), $B_j=\{x:x_1=1,\ x_2=\dots=x_{j-1}=0,\ x_j=1\}$ ($2\le j\le n$) and $C_j=\{x:x_1=0,\ x_2=1,\ x_3=\dots=x_{j-1}=0,\ x_j=1\}$ ($3\le j\le n$). Let $W$ be the span of the $k=3n-4$ distinct product stabilizer states $\psi_{\mathbb F_2^n}$ and $\psi_P$, $P$ a piece, and let $u=3^{-1/2}(|0\rangle+|e_1\rangle+|e_2\rangle)$.

1. The pieces partition $\mathbb F_2^n\setminus\{0,e_1,e_2\}$, and $u\in W$ is a unit vector.
2. $\max\{|\langle s|u\rangle|^2:s\text{ a unit stabilizer state lying in }W\}=3\cdot2^{-n}=3\cdot2^{-(k+4)/3}$, attained by $|{+}\rangle^{\otimes n}$.
3. Every basis of $W$ consisting of unit stabilizer states lying in $W$ has Gram least eigenvalue at most $3k\,2^{-n}=3k\,2^{-(k+4)/3}$.

Consequently Q IN-FID ([[S44540]]) and Q IN-SPAN ([[S43822]]) have negative answers: for all constants $A,C$ these lists violate both bounds once $k$ is large.

## Description

**Proof** (`attacks/auto-S44540-subcube-lists/README.md#02-three-missing-points`).
- Item 1: least-index case analysis.
- Item 2: $W=\mathrm{span}\{\mathbf 1_P\}\oplus\mathbb C\mathbf 1_{\{0,e_1,e_2\}}$. A stabilizer state of $W$ that meets $u$ takes one nonzero value on $\{0,e_1,e_2\}$. Its support is affine and contains $0$, so it is linear; it contains $e_1+e_2\in B_2$, hence $B_2$, hence every $e_j=(e_1+e_2+e_j)-e_1-e_2$, so it is all of $\mathbb F_2^n$. Its modulus is then $2^{-n/2}$ throughout.
- Item 3: Cauchy–Schwarz applied to the expansion of $u$ in such a basis.

NORM-BASED: no (exact combinatorics of supports).

**What it closes.** The in-span routes to polynomial rank-extent ([[S42120]]) have false hypotheses: IN-SPAN via [[S43823]], IN-FID via [[S44541]], and the links [[S44542]], [[S45381]], [[S44222]].
- The example does not touch [[S42120]] or HF ([[S43742]]). $u$ has extent at most $3$, and $\{\psi_P\}\cup\{|0\rangle,|e_1\rangle,|e_2\rangle\}$ is an orthonormal stabilizer frame of $W$ with $3n-2$ states.
- The cheap decomposition of $u$ needs the basis states $|0\rangle,|e_1\rangle,|e_2\rangle$, which lie outside $W$. So any polynomial bound on stabilizer spans must allow states outside the span, as frames ([[S43742]]) do.
- The exponent lower bounds of [[S44900]] (IN-SPAN $C\ge2.55$, IN-FID $C\ge3.46$) remain true but are subsumed: in-span fidelity and in-span conditioning can be $2^{-\Omega(k)}$.
- Two letters per qubit do not suffice for such an example: those lists are their own frames with floor $k^{-2}$ ([[S44380]]). Three letters $|0\rangle,|1\rangle,|{+}\rangle$ do.

**Novelty.** I searched for conditioning of stabilizer states inside stabilizer spans and for in-span stabilizer fidelity. I found Gram spectra of stabilizer tensor powers and bases for stabilizer decompositions (arXiv:2311.17384), but nothing on in-span conditioning or in-span fidelity.

## Evidence

Exact enumeration of all stabilizer states at $n=2,3,4,5$ ($60$, $1080$, $36720$, $2423520$). The span contains $3$, $24$, $39$ and $54$ of them, and the maximum overlap with $u$ is $0.75$, $0.375$, $0.1875$ and $0.09375$, equal to $3\cdot2^{-n}$. A hill-climbing search over random $0/1/{+}$ lists at $n=4$, $k=8$ found in-span fidelity $0.047$.

## History

- 2026-12-04 proved by agent E (claim S44540, run 83, PR 189).
- 2026-12-04 refereed: fresh-context referee, verdict Correct, no required fixes (`03-referee-S46340.md`; it recounted the in-span states at $n=2,3$ by hand). Optional fixes 1 (absolute value in the Corollary, proof file) and 2 ("linear" in this Description) applied; the Statement is unchanged.
