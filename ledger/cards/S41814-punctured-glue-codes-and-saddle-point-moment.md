---
id: S41814
aliases: [S41814]
kind: theorem
title: Joint punctured-glue codes, 1D saddle-point bound, and p=9 single-orbit exclusion
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S41807, S41808, S41813]
related: [S41810, S41815, S41816, S41817]
proofs: [attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md, attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md, attacks/round66-exponent-push/verify_line11.py, attacks/round66-exponent-push/verify_line31.py]
referees: [attacks/round66-exponent-push/28-referee1-line11-new-records.md, attacks/round66-exponent-push/29-referee2-line11-new-records.md, attacks/round66-exponent-push/33-referee1-line31-all-time-records.md, attacks/round66-exponent-push/34-referee2-line31-all-time-records.md]
tags: [T-state, lower-bound, exponent, coding, reed-muller, round66]
statement_sha: 7f283b97491b45fc
---

## Statement

Let $C\subseteq\mathbb F_2^L$ be a linear code of dimension $r_C$ and minimum distance $d(C)$, let $1\le p<d(C)$, and let $\mathcal G_p$ be a nonempty $S_p$-invariant family of ordered full-rank $p$-tuples $P\subset[L]$ ($\dim(C|_P)=p$). Given $N\ge1$, an outer code $B_0\subseteq\mathbb F_2^{pN}$, a permutation $\pi\in S_{pN}$, tuples $P^{(1)},\ldots,P^{(N)}\in\mathcal G_p$, and weight-$1$ subsets $D^{(c)}\subset S^{(c)}:=[L]\setminus P^{(c)}$ of size $s_1$ (with $s:=L-p$, weights $b_a=1$ on $D^{(c)}$ and $b_a=2$ on $S^{(c)}\setminus D^{(c)}$), define the joint punctured-glue code
$$
\mathcal C_p(C;\pi(B_0)) := \Bigl\{\bigl(\tilde u_1|_{S^{(1)}},\ldots,\tilde u_N|_{S^{(N)}}\bigr)\in\mathbb F_2^{Ns} : \tilde u_c\in C,\; \bigl(\tilde u_1|_{P^{(1)}},\ldots,\tilde u_N|_{P^{(N)}}\bigr)\in \pi(B_0)\Bigr\}.
$$
Then:
1. **Deterministic dimension and divisibility:** For every $(\pi,\{P^{(c)}\})$, $\dim(\mathcal C_p) = N(r_C - p) + \dim(B_0)$. If $C$ and $B_0$ are 8-divisible (resp. mod-2 self-triorthogonal), then $\mathcal C_p$ is 8-divisible (resp. mod-2 self-triorthogonal).
2. **Exact Walsh–Hadamard 1D generating-function bound:** For $q_0\in(0,1)$, let $\overline M_t(q_0)$ ($0\le t\le p$) be the uniform average over $P\in\mathcal G_p$ and $D\subset S$ of $\sum_{u\in C:\,u|_P = y} q_0^{2(|u|-t)-|u|_S\cap D|}$ for any $y\in\mathbb F_2^p$ of weight $t$, and let $\widehat f_k = \sum_{t=0}^p K_t(k;p)\overline M_t(q_0)\ge 0$ be its Krawtchouk transform ($\widehat f_0=\overline M_{\mathrm{tot}}$). Letting $C_W^\perp$ be the dual weight enumerator of $B_0^\perp$ and $F_p(x):=\sum_{k=0}^p \binom{p}{k}(\widehat f_k/\widehat f_0) x^k$, averaging uniformly over $(\pi,\{P^{(c)}\},\{D^{(c)}\})$ cancels $2^{\dim(B_0)-pN}$ identically and guarantees a deterministic instance $(\mathcal C_p^*, D^*)$ with
$$
I_{\mathrm{blk}}(\mathcal C_p^*, D^*; q_0) := \frac{\dim(\mathcal C_p^*) - \log_2 M_{\mathcal C_p^*, D^*}(q_0)}{N} \;\ge\; r_C - \log_2(\overline M_{\mathrm{tot}}) - \frac{1}{N}\log_2 S_{\mathrm{joint}}(N),
$$
where $S_{\mathrm{joint}}(N) = \sum_{W=0}^{pN} C_W^\perp \frac{[x^W]\,F_p(x)^N}{\binom{pN}{W}}$.
3. **Exact single-orbit exclusion at $p=9$ for $\mathrm{RM}(2,7)$:** In $\mathrm{RM}(2,7)^\perp=\mathrm{RM}(4,7)$, $B_1=\cdots=B_7=0$, $B_8=188{,}976$ (all affine 3-flats $F_3\subset\mathbb F_2^7$), and $B_9=0$. Hence a 9-subset $P\subset\mathbb F_2^7$ fails to be full-rank in $\mathrm{RM}(2,7)$ if and only if $P=F_3\sqcup\{x^*\}$ (a single $\mathrm{AGL}(7,2)$-orbit of size $22{,}677{,}120$), so $\mathcal G_9$ has exact algebraic coset moments $\overline M_t^{(\mathcal G_9)}(q_0)$ computable in closed form from the $\mathbb F_2^3\times\mathbb F_2^4$ fiber decomposition of $\mathrm{RM}(2,7)$.

## Description

Constructs long 8-divisible and mod-2 self-triorthogonal codes by puncturing $p$ coordinates from each of $N$ copies of an inner code $C$ (notably $\mathrm{RM}(2,7)$ from [[S41808]]) and gluing the $pN$ punctured positions with a single jointly permuted outer code $\pi(B_0)$. Because the outer code's dimension factor $2^{\dim(B_0)-pN}$ cancels identically in the Walsh–Hadamard dual expectation, the per-block rate penalty reduces to a 1D generating-function saddle-point $S_{\mathrm{joint}}(N)$ that can be rigorously bounded in $O(1)$ exact-rational `Fraction` steps on rational boxes.

Part 3 breaks past the $p < d^\perp(\mathrm{RM}(2,7)) = 8$ barrier by excluding the unique bad $\mathrm{AGL}(7,2)$-orbit $F_3\sqcup\{x^*\}$ at $p=9$, yielding the all-time $c_T$ world record in [[S41816]].

## Evidence

Proved in `attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md` (Theorem C) and `attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md` (Theorems 1–2), verified by `verify_line11.py` and `verify_line31.py`. Independently double-refereed PASS in `28-referee1-line11-new-records.md`, `29-referee2-line11-new-records.md`, `33-referee1-line31-all-time-records.md`, and `34-referee2-line31-all-time-records.md` (including brute-force $S_{pN}$ permutation checks with 0 discrepancy and exhaustive $2^{29}$ `RM(2,7)` evaluation on two distinct orbit representatives).

## History

- 2026-11-28 Adopted double-refereed Round 66 Punctured-Glue construction, 1D saddle-point bound, and $p=9$ exclusion theorem.
