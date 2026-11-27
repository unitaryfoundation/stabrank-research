---
id: S4366
aliases: [S4366]
kind: theorem
title: Directional-derivative splitting of a corank-1 sign relation and the exact quantifier of the weight drop
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: []
assumes: []
concludes: []
related: [S3564, S3565, S2904, S2462, S4365]
proofs: [attacks/round38-prove/P05-note.md#s4366]
referees: [attacks/round38-prove/referee-Q10.md]
superseded_by:
tags: [Dicke, single-flat, corank-1, directional-derivative, m8, successor, round38]
lean:
statement_sha: 43136d1538b8845a
---

## Statement

Let $K$ be a finite $\mathbb F_2$-vector space, $M\ge2$, $q_1,\dots,q_M:K\to\mathbb F_2$, $\sigma_l=(-1)^{q_l}$, and $w\in\mathbb Z^M\setminus\{0\}$ with $\sum_lw_l\sigma_l\equiv0$ on $K$. For $x,v\in K$ put $D_vq_l(x):=q_l(x+v)\oplus q_l(x)$ and $I_b(x;v):=\{l\in\mathrm{supp}(w):D_vq_l(x)=b\}$.

1. For all $x,v\in K$: $\sum_{l\in I_1(x;v)}w_l\sigma_l(x)=0$, $\sum_{l\in I_0(x;v)}w_l\sigma_l(x)=0$, and $\sum_lw_lD_vq_l(x)\equiv0\pmod2$. A non-empty $I_b(x;v)$ has at least $2$ elements.
2. Suppose the null space of the matrix $(\sigma_l(x))_{x\in K,\,1\le l\le M}$ is $\mathbb Qw$ and $\mathrm{wt}(w)\ge3$. Fix $l_*\in\mathrm{supp}(w)$, put $\tilde q_l:=q_l\oplus q_{l_*}$, and let $\tilde I_b$ be formed from $\tilde q_l$. Then for every $x\in K$ there is $v\ne0$ with
$$2\le|\tilde I_1(x;v)|\le\mathrm{wt}(w)-2.$$
In particular $\mathrm{wt}(w)\ge4$.
3. The quantifiers in clause 2 cannot be exchanged. On $K=\mathbb F_2^2\times\mathbb F_2^2\ni(s,y)$ the eight functions $q_C(s,y)=s^{\mathsf T}Cy$, $C\in\mathbb F_2^{2\times2}$ of odd weight, form such a family with $M=8$, null vector $w_C=(-1)^{C_{11}+C_{22}}$ of weight $8$, and for every $C_*$ and every $v\in K$ there is $x\in K$ with $\tilde I_1(x;v)=\emptyset$.

## Description

Clause 2 of S3564 with its faults removed. The sealed last sentence leaves $x$ unquantified. Read as "for all $x$ there is $v$", it is clause 2 here, for every weight at least 3 and every $M$. Read as "there is $v$ for all $x$", it is false by clause 3. The route's proof chose $v\in\ker(B_{l_2}-B_{l_*})\setminus\{0\}$, which can be empty.

Proof of 2: normalization keeps the relation and puts $l_*$ in $\tilde I_0$; corank 1 makes some $\tilde\sigma_l$ non-constant, so a $v$ moves it; clause 1 then gives both sizes at least 2. No quadratic structure is used. Clause 3: all $q_C$ vanish on $\{s=0\}\cup\{y=0\}$, so $x=(0,v_y)$ and $x+v=(v_s,0)$ see equal values. The null space is computed by a Fourier argument over the six invertible $2\times2$ matrices.

## Evidence

`attacks/round38-prove/P05-note.md`, sections S3564 and S4366.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3564, clause 2.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q10.md`): Correct. Clauses 1, 2 rederived. Clause 3 family checked on all 10 rank $\le1$ values of $\beta$; null space recomputed by Fourier inversion; $x=(0,v_y)$ gives $\tilde I_1=\emptyset$. No cards needed. |
- 2026-10-31 Created as successor of S3564, clause 2; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
