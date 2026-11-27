---
id: S36551
aliases: [S36551]
kind: theorem
title: NORM-BASED - in a linearly independent decomposition the full cleaners of a maximal term cannot cancel; face-full maximal terms force K >= c m^(4/3)/log^(1/3) m for W_m (x) W_m and c n^(4/3)/log^(1/3) n for D^n_2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S0030, S2303]
assumes: []
concludes: []
related: [S35660, S35866, S4103, S36372, S36373, S36093, S36550, S0338, S1125]
proofs: [attacks/round55-beyond-linear/03-superlinear-adversary.md]
referees: [attacks/round55-beyond-linear/07-referee-03.md]
superseded_by:
tags: [NORM-BASED, uncertainty, second-layer, W-state, Dicke, class-bound, superlinear, round55]
lean:
statement_sha: 5896abe112b7aee0
---

## Statement

Let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. Let $\phi=\sum_{u\in T}c_uu$ with $T$ a linearly independent set of stabilizer states and all $c_u\ne0$. Let $t\in T$, let $I$ be a set of $p$ coordinates whose restrictions to $V_t$ are independent, $r\ge1$, and $Y=A_t\cap\{|x_I|\ge r+1\}$. Assume $\phi$ vanishes on $Y$ and $d_u\le d_t$ for every $u\in T$ meeting $Y$. Let $T_{\rm f}=\{u\in T:A_u=A_t\}$ and let $T_{\rm p}$ be the other terms meeting $Y$. Then
$$\textstyle\sum_{u\in T_{\rm p}}|A_u\cap A_t|\ \ge\ 2^{d_t}\big(\mathcal B(|T_{\rm f}|)^{-1}-\binom p{\le r}2^{-p}\big).$$
Consequently:
(a) if $T_{\rm p}=\emptyset$, then $12\sqrt{K\log_2(2K)}\ge p-\log_2\binom p{\le r}$ with $K=|T|$;
(b) if $T$ is a linearly independent (e.g. optimal) decomposition of $W_a\otimes W_b$ with $K$ terms, $t$ has maximal dimension, $B$ is the block with $p=d^B_t$ largest, $I\subseteq B$, $r=1$, and $T_{\rm p}=\emptyset$, then $12\sqrt{K\log_2(2K)}\ge\frac{ab}{4K}-\frac12-\log_2(a+b+1)$; for $a=b=m$, $K\ge c\,m^{4/3}(\log m)^{-1/3}$;
(c) if $T$ is a linearly independent decomposition of $D^n_2$ with $K$ terms, $t$ has maximal dimension, $I$ is an information set of $A_t$, $r=2$, and $T_{\rm p}=\emptyset$, then $K\ge c\,n^{4/3}(\log n)^{-1/3}$.

## Description

Proof. $G=\sum_{T_{\rm f}}c_uu$ is nonzero (independence, $c_t\ne0$) and supported on $A_t$. On $Y$ it equals $-\sum_{T_{\rm p}}c_uu$. So its support lies in $(A_t\setminus Y)\cup\bigcup_{T_{\rm p}}(A_u\cap A_t)$, and $|A_t\setminus Y|=\binom p{\le r}2^{d_t-p}$. [[S2303]](2) on $A_t$ gives $|\mathrm{supp}\,G|\ge2^{d_t}/\mathcal B(|T_{\rm f}|)$. For (b), block reach $\sum_u(d^{B_2}_u+1)\ge b\lceil a/2\rceil$ (contract with weight-one bras of $B_2$, then [[S0030]]) gives $d_t\ge\frac{ab}{2K}-1$ and $p\ge d_t/2$. For (c), project with $\frac12(I-Z_{B_1})$ for a balanced cut to reach $W\otimes W$; this gives $d_t\ge\frac{n^2-1}{8K}-1$, and $p=d_t$.

What is new: independence removes the alternative "the full terms cancel identically" of the flat dichotomy [[S35660]](i), which is the zero-sum case left open in LC [[S36373]]. At a locally maximal term of an optimal decomposition, full cleaners alone always cost $\Omega(p^2/\log p)$. (a)-(c) form a one-shot superlinear lower bound for the class of decompositions whose maximal term is *face-full* (every term meeting its pair region contains its support). It extends [[S4103]](3)(b) and [[S35866]], where every term is full. The partial form says that in any independent decomposition the partial cleaners of a maximal term cover a $\mathcal B(K)^{-1}$-fraction of $A_t$. That is the full-side complement of [[S36372]]. The open G1 case is deficient partial cleaners ([[S36093]], middle class). NORM-BASED through [[S2303]](2).

## Evidence

`attacks/round55-beyond-linear/03-superlinear-adversary.md`, Section 1.2 (Theorem 1.3, Corollary 1.4).

## History

- 2026-11-22 created in round 55 by line 03.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
