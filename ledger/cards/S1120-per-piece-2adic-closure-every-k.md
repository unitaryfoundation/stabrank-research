---
id: S1120
aliases: [S1120]
kind: theorem
title: per-piece 2-adic closure - N <= sum_l D_k(min(d_l, a_N - 1 + ceil((k/2)(3 + delta_l)))) for every exact decomposition of 1_{Lambda_k}
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0047, S4170]
assumes: []
concludes: []
related: [S0620, S0054, S1121]
proofs: [attacks/round29-depth/26-second-layer-exact.md]
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [exact, 2-adic, Dicke, closure, general-k]
lean:
statement_sha: 0352b3d31c09e1aa
---

## Statement

Let $k\ge2$, $n\ge k$, $N=\binom nk$, $a=\lceil\log_2N\rceil$, $\varpi=1+i$, $v=v_\varpi$, $D_k(T)=\sum_{j\le k}\binom Tj$. Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $b_l\in\mathbb Q(i)\setminus\{0\}$, $\tau_l$ Clifford phase functions, $A_l$ flats of dimension $d_l$, and put $\delta_l=\max(0,-v(b_l))$. Let $X=\{l:d_l+\frac k2v(b_l)<a+\frac{3k}2\}$ and $U=\bigcup_{l\in X}A_l$. Then $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$ and
$$N\ \le\ \sum_{l\in X}D_k(d_l)\ \le\ \sum_{l\le M}D_k\Big(\min\big(d_l,\ a-1+\big\lceil\tfrac k2(3+\delta_l)\big\rceil\big)\Big).$$

## Description

The proof of round 24's Theorem 4.2 ([[S0052]], `attacks/round24-k5/04-slack.md` Section 4) with the low set replaced by the set $X$ of exempt pieces. Pair the identity with $p=p_1p_2$, where $p_1$ has degree $\le k$, vanishes on $U$ and has $p_1(y)=1$, and $p_2$ is a product of $\le a$ affine forms isolating $y$ in $\Lambda_k\setminus U$. The left side is $1$, the exempt pieces vanish, and a non-exempt piece has valuation $\ge v(b_l)+\frac2k(d_l-a)-2\ge1$ (Lemma 4.1).

The global depth $e$ of Theorem 4.2 cancels, so the exemption condition is per piece. At $k=2$ it reads $v(c_l)\le a+2$ for the normalised coefficient $c_l=b_l2^{d_l/2}$. [[S0620]] is the special case $\delta_l\le e$ for all $l$. At $k=2$ the method has no $k/2$ gap: isolating a point on a $d$-flat needs $v(b)\le-d$. The second-layer form is [[S1121]].

## Evidence

`attacks/round29-depth/26-second-layer-exact.md` Section 2, Proposition 2.1 (proof), with checks against point masses and the $D^5_2$ sieve pair.

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 refereed Correct by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §1: proof of 04 Thm 4.2 re-derived without rescaling; the exemption needs only $A_l\subseteq U$, so it is per piece and simultaneous; threshold and cap $T_l$ checked, also by brute force in `scripts/r29_28_check.py`). Remark 1.2 there: integrality of valuations allows the cap $a+k+\lfloor k\delta_l/2\rfloor$ at $k\ge3$ (same at $k=2$). Status set to refereed.
- 2026-10-30 $k\ge2$: S4170(3) with $E$ the exempt union; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
