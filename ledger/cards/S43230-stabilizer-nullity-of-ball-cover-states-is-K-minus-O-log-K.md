---
id: S43230
aliases: [S43230]
kind: proposition
title: stabilizer nullity of a state whose support contains a Hamming ball of radius t - nu >= K - L with L = log_(4/3)(|supp| / V(K,t)) whenever 3t - 1 < K - L; the states of S42163 have nu >= K - 1.21 log2 K - 9, so a single output needs that many T states
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-ball-cover-nullity
uses: [S42089, S42163]
related: [S42161, S42164, S42088, S43105]
proofs: [attacks/auto-S42161-ball-cover-nullity/README.md]
referees: [attacks/auto-S42161-ball-cover-nullity/referees.md#02-referee]
superseded_by:
tags: [T-count, barrier, combinatorics, stabilizer-nullity]
lean:
statement_sha: f5295f4428de6604
---

## Statement

Let $\nu(\psi)=K-\log_2|G(\psi)|$ be the stabilizer nullity of a nonzero $\psi\in(\mathbb C^2)^{\otimes K}$, as in [[S42089]], let $U=\mathrm{supp}\,\psi$, and $V(m,t)=\sum_{j=0}^t\binom mj$.
(1) If $U\supseteq\{x:|x\oplus c|\le t\}$ for some $c$ and some $t\ge1$, then $|U|\ge2^{K-\nu(\psi)}V(\nu(\psi),t)$.
(2) Under (1), put $L=\log_{4/3}(|U|/V(K,t))$. If $3t-1<K-L$, then $\nu(\psi)\ge K-L$.
(3) With $\theta,\alpha,t_K,\beta$ as in [[S42163]]: for every even $K\ge274$, every $\psi$ with $\langle x|\psi\rangle\ne0$ for all $|x|\le t_K$ and at most $2^{\beta K}$ nonzero amplitudes has $\nu(\psi)\ge K-1.21\log_2K-9$. Hence such a $\psi$ is, up to a nonzero scalar, the image of $|T\rangle^{\otimes n}$ under Clifford gates, stabilizer ancillas and Pauli postselections only if $n\ge K-1.21\log_2K-9$.

## Description

The ball kills every $Z$-type stabilizer, so $\nu=K-\dim A$ with $A$ the $X$-parts of $G(\psi)$, and the support contains the ball plus $A$, whose size is at least $2^{\dim A}V(K-\dim A,t)$ (pick $K-\dim A$ unit vectors whose classes form a basis of $\mathbb F_2^K/A$). The profile $2^{K-m}V(m,t)$ is nonincreasing and drops by a factor $\frac34$ per step once $m\ge3t-1$, which gives (2). For (3) the support bound $2^{\beta K}$ of [[S42163]] exceeds the ball volume only by a factor $O(\sqrt K)$, so $L=O(\log K)$. The last sentence is the monotonicity [[S42089]](1).

Reading. A single circuit preparing a ball-cover state of [[S42161]] needs about $K$ copies of $|T\rangle$, so [[S42164]] then gives at most $c_T\ge0.02298134$. Sums of several outputs are not covered: nullity is not subadditive.

## Evidence

`attacks/auto-S42161-ball-cover-nullity/README.md#01-ball-cover-nullity`, Lemmas 1 to 4, Proposition 5 and Corollary 6.

## History

- 2026-12-02 proved by agent D (claim S42161, PR 109).
- 2026-12-02 refereed Correct with minor fixes by a fresh-context referee (`02-referee.md`): all constants recomputed; the title now carries the hypothesis $3t-1<K-L$, and README Lemma 3 states $t\ge1$.
