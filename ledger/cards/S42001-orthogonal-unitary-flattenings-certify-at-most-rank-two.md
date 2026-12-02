---
id: S42001
aliases: [S42001]
kind: proposition
title: barrier - a flattening by Hilbert-Schmidt orthogonal unitaries (Paulis included) has rank at least D(N+1)/(N+D) on some stabilizer state, so it certifies at most stabilizer rank 2 (NORM-BASED)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-literature-watch
uses: [S0001]
assumes: []
concludes: []
related: [S42000, S41800, S4512, S39690]
proofs: [attacks/auto-S41800-literature-watch/02-flattening-note.md, "literature: Kueng and Gross, Qubit stabilizer states are complex projective 3-designs, arXiv:1510.02767 (2015)"]
referees: [attacks/auto-S41800-literature-watch/04-referee-S42001.md]
superseded_by:
tags: [flattening, barrier, certificate, 2-design, NORM-BASED]
lean:
statement_sha: e83d9ce7a96f9f89
---

## Statement

Let $N=2^n$ and let $A_1,\dots,A_D$ be unitary operators on $(\mathbb C^2)^{\otimes n}$ with $\mathrm{tr}(A_i^\dagger A_j)=0$ for all $i\ne j$. For a vector $\varphi$ let $M(\varphi)$ be the matrix with columns $A_1\varphi,\dots,A_D\varphi$. Then some $n$-qubit stabilizer state $s$ has
$$\mathrm{rank}\,M(s)\ \ge\ \frac{D(N+1)}{N+D},$$
and consequently $\mathrm{rank}\,M(\psi)<2\max_s\mathrm{rank}\,M(s)$ for every vector $\psi$, the maximum being over $n$-qubit stabilizer states.

## Description

What it says. The bound $\chi(\psi)\ge\mathrm{rank}\,M(\psi)/C$ with $C=\max_s\mathrm{rank}\,M(s)$, and its fixed-error form [[S42000]], never certify rank $3$ when the operators are orthogonal unitaries: the certified number is below $2$, so by integrality at most $\chi\ge2$ follows, and that much can be reached (the referee report has seven Paulis on three qubits with $C=6$ and rank $7$ on a non-stabilizer vector). So such flattenings can detect that a vector is not a stabilizer state and nothing more. Pauli operators that are distinct modulo phase are such a family, of bounded weight or not, so the literal port to stabilizer rank of the Majorana-matrix certificate of Wei, Wu, Liu and Liu (arXiv:2610.02172) fails. Their open problem asks for such a certificate.

Why the fermionic proof does not meet this. There every Gaussian state has the same small rank, because Gaussian unitaries preserve the degree filtration of the Majorana monomials. Stabilizer states form a projective 2-design and Gaussian states do not; the 2-design average is the whole proof below.

Proof. For a unit vector $\varphi$, $\mathrm{tr}(M^\dagger M)=\sum_i\|A_i\varphi\|^2=D$ and $Y(\varphi)=\mathrm{tr}((M^\dagger M)^2)=\sum_{i,j}|\langle\varphi|A_i^\dagger A_j|\varphi\rangle|^2$. Over a projective 2-design, $\mathbb E|\langle\varphi|B|\varphi\rangle|^2=(|\mathrm{tr}\,B|^2+\mathrm{tr}(B^\dagger B))/(N(N+1))$ for every operator $B$. With $B=A_i^\dagger A_j$, a unitary of trace $N\delta_{ij}$, and the stabilizer states as the design, $\mathbb E_sY(s)=(DN^2+D^2N)/(N(N+1))=D(N+D)/(N+1)$. Take $s$ with $Y(s)$ at most this. A positive semidefinite matrix has rank at least $(\mathrm{tr})^2/\mathrm{tr}(\cdot^2)$, so $\mathrm{rank}\,M(s)\ge D^2/Y(s)\ge D(N+1)/(N+D)$. Finally $\mathrm{rank}\,M(\psi)\le\min(D,N)$ and $\min(D,N)(N+D)<2D(N+1)$ in both cases $D\le N$ and $D>N$.

Scope. Not covered: unitaries far from orthogonal (the same computation gives $\mathrm{rank}\,M(s)\ge D^2(N+1)/(N\|G\|_F^2+D^2)$ for some $s$, with $G_{ij}=\mathrm{tr}(A_i^\dagger A_j)/N$, which is weak when $\|G\|_F^2\gg D$), operators that are not unitary, and linear maps to matrices that are not of the form "operators applied to the vector". Any 2-design in place of the stabilizer states gives the same bound.

Connections. [[S4512]] is the same factor $2$, by the same trace inequality, for Cayley flattenings and full-support rank; a Cayley flattening is the case of shift operators with a row restriction, which this card does not cover. [[S39690]] uses the 2-design property against elimination identities.

## Evidence

`attacks/auto-S41800-literature-watch/02-flattening-note.md`, Proposition 2, which also has a counting proof for Pauli families and the remark on local Clifford invariance.

## History

- 2026-12-02 created by the autonomous agent (run 7). Duplicate check as for [[S42000]]; S4512 and S39690 are the nearest cards and are not the same statement. Not refereed.
- 2026-12-02 referee (`attacks/auto-S41800-literature-watch/04-referee-S42001.md`, fresh-context subagent): Correct for the Statement and its proof. The 2-design property of uniform stabilizer states was re-derived for all $n$ and the bound checked by hand on four families at $n=1$, two at $n=2$ and one at $n=3$. The referee found the Description and title wrong as first written ("never certify rank 2", "rank below 2"): a ratio between $1$ and $2$ certifies $\chi\ge2$, and an explicit three-qubit family reaches it. Both were reworded the same day to "at most rank 2", and the card file was renamed to match before the first build (the referee report names the old file, `S42001-orthogonal-unitary-flattenings-certify-rank-below-two.md`). The Scope formula, the counting proof and the remark on local Clifford invariance were confirmed. Status set to refereed; `ledger/build.py` not yet run on this card.
