---
id: S47905
aliases: [S47905]
kind: proposition
title: "Randomized reconstruction - a rank-R approximant of CCZ^k at error eps gives X = 2^r U U'^dagger - sum of swaps with squared Frobenius distance to the identity at most 3 2^(2k+r)(2 beta + beta^2), beta = 4 J^2 eps^2"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001]
assumes: []
concludes: []
related: [S41802, S41804, S41805, S47824, S47906]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#03-referee-s47905, attacks/auto-S41800-projector-chain/referees.md#04-referee-s47905]
superseded_by:
tags: [approximate-rank, partial-swap, projector, stabilizer-map, CCZ, norm-based]
statement_sha: ef03395ed94b14eb
---

## Statement

Let $k\ge1$ and let $D\le\mathbb F_2^k$ be a subspace of dimension $r$ with $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, where $|d|$ is the Hamming weight. For $d\in D$ let $S_d$ be the permutation matrix on two $k$-qubit registers that exchanges the two registers at the positions in the support of $d$. Put $\ell=2k-r+1$, $J=2k+1$ and $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. There is a character $\sigma:D\to\{1,-1\}$, depending only on $D$, such that for every $R\ge1$, every $\epsilon\ge0$ and every vector $f$ in the span of $R$ stabilizer states on $3k$ qubits ([[S0001]]) with $\|f-c_k\|_2\le\epsilon$ there are complex matrices $\widehat U,\widehat U'$ of size $2^{2k}\times2^{2k}$ with the following two properties.

(a) Read the row index of a $2^{2k}\times2^{2k}$ matrix as two registers of $k$ qubits and its column index as one register of $2k$ qubits. Each of $\widehat U$ and the entrywise complex conjugate of $\widehat U'$ is a sum of at most $JR$ tensors of the form $(\mathrm{id}\otimes\mathrm{id}\otimes L)\,s$, where $s$ is a scalar multiple of a stabilizer state on three registers of $k,k,\ell$ qubits and $L:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ is a linear map.

(b) The matrix $X=2^r\,\widehat U\,(\widehat U')^\dagger-\sum_{d\in D\setminus\{0\}}\sigma(d)S_d$ satisfies
$$\|X-I\|_F^2\ \le\ 3\cdot2^{2k+r}\,(2\beta+\beta^2),\qquad\beta=4J^2\epsilon^2 .$$

## Description

NORM-BASED. The norm part of the manuscript's main theorem, with no spectral functional in it. Since $\|I\|_F^2=2^{2k}$, the relative squared error is at most $3\cdot2^r(2\beta+\beta^2)$, which tends to $0$ as soon as $2^{r/2}k\,\epsilon\to0$. A worst-case bound on the error of $\widehat U$, as in the proof of [[S47824]], needs $\epsilon=o(2^{-k}/k)$ for the same conclusion; the randomization below needs only $\epsilon=o(2^{-r/2}/k)$.

Proof outline (manuscript, Sections 3.1 and 3.2). The swaps $S_d$ are diagonal in the real Bell basis $B_a$, $a=(x,y)\in\mathbb F_2^{2k}$, with eigenvalue $(-1)^{d\cdot(x*y)}$. Let $\sigma$ be a character whose sector $\mathcal S$ has the fewest labels, so $|\mathcal S|\le M=2^{2k-r}$ (if $\mathcal S$ is empty then $-\sum_{d\ne0}\sigma(d)S_d=I$ and $\widehat U=\widehat U'=0$ will do), and let $U$ have the columns $B_a$, $a\in\mathcal S$, and zero columns elsewhere; then $I=2^rUU^{\mathsf T}-\sum_{d\ne0}\sigma(d)S_d$. Every sector has at most $M(1+\sum_{d\ne0}2^{-|d|})\le2M$ labels, by the trace of the character projector. Projecting the third register of $c_k$ on the stabilizer state $2^{-r/2}\sum_{d\in D}\sigma(d)|d\rangle$, hashing the label by a linear map $h_j$ into $\ell$ bits and rotating to the Bell basis is a contraction $M_j$ that maps stabilizer states to multiples of stabilizer states or zero, with $M_jc_k=2^{(r-3k)/2}\sum_{a\in\mathcal S}B_a\otimes|h_j(a)\rangle$. With $J$ hashes that isolate every label of $\mathcal S$ at least once and decoders $L_j$ (partial isometries), $U=\sum_j(\mathrm{id}\otimes L_j)\,2^{(3k-r)/2}M_jc_k$. Apply the same maps to $T_bf$, where $T_b=CX^bC$, $C=CCZ^{\otimes k}$, is a Clifford unitary fixing $c_k$ and acting by the sign $(-1)^{b\cdot e}$ on the orthonormal basis $Z^ec_k$; this defines $\widehat U=U+E$. For uniform $b$ and uniform hashes conditioned on isolation (an event of probability at least $\frac12$), the cross terms between different $e$ average to zero, and for each $e$ the decoded columns are orthogonal with squared norms bounded by bucket sizes of mean at most $2\cdot2$. Hence $\mathbb E[E^\dagger E]\preceq4J^2\epsilon^2\,\Pi$ with $\Pi$ the projector on the labels of $\mathcal S$. Two independent copies give $\mathbb E\|EU^\dagger\|_F^2\le\beta M$, $\mathbb E\|E(E')^\dagger\|_F^2\le\beta^2M$, and the bound (b) in expectation, hence for some realization. Property (a) holds for every realization because complex conjugates of stabilizer states are stabilizer states.

Conventions. The proof groups the $3k$ qubits of $c_k$ into three registers of $k$ qubits by position in the triple, a fixed permutation of the qubits, which changes neither stabilizer rank nor distances. In (a) the scalar may be $0$. The expectation in the covariance bound is conditional on the isolation event, on which the ideal input is decoded exactly.

The independence of the two copies is what the proof uses to get the quadratic term $\beta^2M$: $\mathbb E\operatorname{tr}(E^\dagger E\,E'^\dagger E')$ factors only for independent copies. Whether a single copy $\widehat U\widehat U^\dagger$ is worse was not decided.

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Lemmas "Sector identity", "Label compression", "Preparation", the covariance lemma, and the paragraph "Restoring the identity". `attacks/auto-S41800-projector-chain/verify_projector.py` checks the twirl signs at $k=1$ and $\operatorname{tr}S_d=2^{2k-|d|}$ at $k=3$ (log: `attacks/auto-S41800-projector-chain/verify_projector.log`).

## History

- 2026-12-13 carded from the projector version as one self-contained statement. The manuscript assumes $\sum_{d\ne0}2^{-\lambda|d|}<1$ for a $\lambda<1$; only the consequence $\sum_{d\ne0}2^{-|d|}\le1$ is used in this part.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#03-referee-s47905`, `attacks/auto-S41800-projector-chain/referees.md#04-referee-s47905`). Both re-derived the proof in index notation and simulated it at small $k$ in pure Python: the sector identity exactly, the decoded matrices for every $e$, the twirl average over all $b$, and both bounds, which hold with a factor of order $J^2$ to spare. Remarks for the manuscript, not gaps: the covariance lemma should say that the expectation is conditional on isolation and that the assignment of labels to hashes is a fixed function of the hash tuple, and should give the reason for the factor two (nonnegative summands and probability at least $\frac12$).
