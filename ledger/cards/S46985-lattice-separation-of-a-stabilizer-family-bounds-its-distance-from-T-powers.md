---
id: S46985
aliases: [S46985]
kind: theorem
title: Lattice separation of a stabilizer family bounds its distance from T powers - for the span W != C^N of given functions s_1..s_R with values in {0,+-1,+-i}, dist(T^m, W) >= sep(W)^2 2^(-7m/2-2) and sep(W) >= (dim W + 1)^(-dim W/2)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S41585]
assumes: []
concludes: []
related: [S44741, S44740, S46980, S46981, S46982, S41583, S46986]
proofs: [attacks/auto-S44741-certificate-height/README.md#3-full-integer-certificates-are-governed-by-the-separation-of-w-from-mathbb-zin]
referees: [attacks/auto-S44741-certificate-height/referees.md#06-referee-s46985]
superseded_by:
tags: [T-state, approximate-rank, integrality, error-ladder, lattice, NORM-BASED]
lean:
statement_sha: 75bf177f3fda1b3b
---

## Statement

Let $m\ge1$, $N=2^m$, and let $s_1,\dots,s_R$ be functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$ (scaled stabilizer states, viewed as vectors in $\mathbb C^N$). Let $W=\mathrm{span}_{\mathbb C}\{s_1,\dots,s_R\}$, $D=\dim W$, and assume $W\ne\mathbb C^N$. Define
$$\mathrm{sep}(W)=\min\{\mathrm{dist}_2(z,W):z\in\mathbb Z[i]^N,\ z\notin W\}$$
and the relation lattice $L=\{\lambda\in\mathbb Z[i]^N:\sum_x\lambda_xs_i(x)=0\text{ for }i=1,\dots,R\}$, viewed as a lattice in $\mathbb R^{2N}$ with its dual $L^*$ taken in the real span of $L$.
1. The minimum defining $\mathrm{sep}(W)$ is attained, $\mathrm{sep}(W)>0$, and $\mathrm{sep}(W)=\lambda_1(L^*)$.
2. If $T^{\otimes m}\notin W$, then $\mathrm{dist}(T^{\otimes m},W)\ge\mathrm{sep}(W)^2\,2^{-7m/2-2}$.
3. $\mathrm{sep}(W)\ge(D+1)^{-D/2}$.
4. For $z\in\mathbb Z[i]^N\setminus W$ let $h(z)=\min\{\|\lambda\|_2:\lambda\in L,\ \sum_x\lambda_xz_x\ne0\}$. Then $h(z)\le2N/\mathrm{sep}(W)$ for every such $z$, and $h(z^*)\ge1/\mathrm{sep}(W)$ when $z^*$ attains $\mathrm{sep}(W)$.

## Description

Successor of [[S46982]], whose sealed Statement, read literally, took $W$ to be the span of all $\{0,\pm1,\pm i\}$-valued functions (that is, $\mathbb C^N$) and did not assume $W\ne\mathbb C^N$. This card states what the proof gives: a given finite family, with $W\ne\mathbb C^N$. The mathematics and the proof are unchanged.

What it says. The integrality method of [[S41585]] needs an integer relation of $W$ that does not kill $\tau_m$; small relations are plentiful ([[S46981]](4)), and the difficulty is finding one outside the sublattice that kills $\tau_m$. By transference, the height of the worst such certificate is $1/\mathrm{sep}(W)$ up to a factor $2N$, and $\mathrm{sep}(W)$ depends on $W$ alone, not on $T$. Items 2 and 3 together give $\mathrm{dist}(T^{\otimes m},W)\ge(D+1)^{-D}2^{-7m/2-2}$, which is [[S44740]](1) up to a factor $2^{-3m}$. A uniform improvement of item 3 for stabilizer spans is impossible: padded growth gadgets have $\mathrm{sep}(W)<3^{-(D+1)/4}$ ([[S46986]]), which refutes the separation question [[S46983]] and leaves the reduction [[S46984]] vacuous. Item 2 can still help for a particular span if its separation is controlled.

Proof sketch. (1) The real orthogonal complement of the relation space $U$ is $\overline W$; $L$ is primitive in the unimodular $\mathbb Z^{2N}$ and spans $U$, so $L^*=\pi_U(\mathbb Z^{2N})$ and $\|\pi_Uz\|=\mathrm{dist}(\bar z,W)$; $W\ne\mathbb C^N$ makes $U\ne0$. Attainment and positivity in (1) follow from $\mathrm{sep}=\lambda_1(L^*)$ and the discreteness of $L^*$; $L$ is primitive because it is the intersection of $\mathbb Z^{2N}$ with a subspace, so $\mathbb Z^{2N}=L\oplus C$. (2) Banaszczyk's transference theorem (W. Banaszczyk, Math. Ann. 296 (1993) 625-635: $\lambda_i(L)\lambda_{n-i+1}(L^*)\le n$ for every lattice of rank $n$; used at $i=n$) gives $n=\mathrm{rank}\,L$ independent relations of length at most $2N/\mathrm{sep}$; they cannot all kill $\tau_m$, because $\tau_m\notin W$; take one that does not, use $\|\lambda\|_1\le\sqrt N\|\lambda\|_2$ and [[S41585]](1), and multiply by $2^{-m/2}$. (3) Restrict to a circuit $X$ (as in [[S46980]](1)); there $\det(BB^*)\,\mathrm{dist}^2$ is a positive integer, and Hadamard bounds the Gram determinant by $(D_X+1)^{D_X}$. (4) Upper bound as in (2); lower bound by Cauchy-Schwarz on $\sum_x\lambda_x(z^*-w)_x$. The constant $2N$ can be sharpened to $2(N-D)$. NORM-BASED.

## Evidence

`attacks/auto-S44741-certificate-height/README.md#3-full-integer-certificates-are-governed-by-the-separation-of-w-from-mathbb-zin`; hand check at $m=1$ ($\mathrm{sep}=2^{-1/2}$, equality in item 3).

## History

- 2026-12-07 created by agent B (claim PR 205) as the successor of [[S46982]], after the coordinator asked that the Statement itself, not the Description, carry the corrected reading.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`06-referee-S46985.md`), reading the Statement literally: all four items proved; $W\ne\mathbb C^N$ is exactly the condition needed. Expository remarks applied in the Description: attainment and positivity via discreteness of $L^*$, primitivity of $L$, and the full Banaszczyk reference with the exact form used.
