---
id: S4282
aliases: [S4282]
kind: lemma
title: Intersection-level three-regime shared coordinate pinning and in-layer anchor nullvector law with the sign of S3761
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S2560, S2621, S2722, S3760, S3761, S3762, S3763, S3829]
assumes: []
concludes: []
related: [S3562, S3563, S3992, S0023, S0045, S0351, S0622, S2149, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md, attacks/round36-referee/referee-N87.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [dicke, three-regime, shifted-cone, coordinate-pinning, anchor-difference, nullvector, round36, successor]
lean:
statement_sha: 02d5e33f8768c86b
---

## Statement

1. **(Free-coordinate meet and shared non-free coordinate.)** For any non-empty intersection flat $A_T=\bigcap_{l\in T}A_l\subseteq\mathbb F_2^n$ ($m=|T|\ge2$), with $C_0$ of [[S2560]],
   $$C_0(A_T)=\bigcap_{l\in T}C_0(A_l),\qquad\mathrm{supp}(y)\setminus C_0(A_T)=\bigcup_{l\in T}\big(\mathrm{supp}(y)\setminus C_0(A_l)\big)\qquad\forall y\in A_T\cap\Lambda_k.$$
   Consequently, with $m_{\mathrm{nf}}(y;A):=|\mathrm{supp}(y)\setminus C_0(A)|$ and $\Lambda_k^{(m)}(A)$ of [[S2722]]:
   - if $m_{\mathrm{nf}}(y;A_T)=0$, then $\mathrm{supp}(y)\subseteq C_0(A_l)$ for all $l\in T$;
   - if $m_{\mathrm{nf}}(y;A_T)=1$, there is a unique $i_*\in\mathrm{supp}(y)$ with $\mathrm{supp}(y)\setminus C_0(A_T)=\{i_*\}$; moreover $\mathrm{supp}(y)\setminus\{i_*\}\subseteq C_0(A_l)$ and $\mathrm{supp}(y)\setminus C_0(A_l)\subseteq\{i_*\}$ for all $l\in T$, with equality in the latter for at least one $l\in T$ and for every $l\in T$ with $m_{\mathrm{nf}}(y;A_l)>0$;
   - $(A_T\cap\Lambda_k)\setminus(\Lambda_k^{(0)}(A_T)\cup\Lambda_k^{(1)}(A_T))=\Lambda_k^{(\ge2)}(A_T):=\bigsqcup_{m\ge2}\Lambda_k^{(m)}(A_T)$, and for $k\ge2$, $|\Lambda_k^{(\ge2)}(A_T)|\le R_k(A_T)$ with $R_k$ of [[S3829]]. (At $k=1$ this set is empty.)
2. **(In-layer anchor nullvector law.)** In the setting of [[S3760]], let $T=\{l_1,\dots,l_m\}\subseteq H$ ($m\ge2$) have $\Omega_{T,a}^\circ\ne\emptyset$, with anchor $x_0\in\Omega_{T,a}^\circ$, and let $\hat q_{1j}$ be the functions of [[S3761]]. Then at every $x\in\Omega_{T,a}^\circ$,
   $$\sum_{j=2}^m\hat q_{1j}(x)\,c_{l_j}\zeta_{1j}^*=\frac12\Big(\overline{\tau_{l_1}(x_0)}-\overline{\tau_{l_1}(x)}\Big)\in\Big\{0,\ \pm1,\ \pm i,\ \frac{\pm1\pm i}2\Big\}\subseteq\varpi^{-1}R,$$
   and whenever $\lambda_{l_1}(x)=\lambda_{l_1}(x_0)$, the sum lies in $\{0,\pm1,\pm i\}\subseteq R$. By the formula of [[S3761]], $\hat q_{1j}(x)=(q_{l_j}\oplus q_{l_1})(x)\oplus(q_{l_j}\oplus q_{l_1})(x_0)$ whenever $a_j=0$ or $\lambda_{l_1}(x)=\lambda_{l_1}(x_0)$.

## Description

Successor of [[S3562]] (referee N87: Wrong). Part 1 is its sealed text. Sealed part 2 defined $\hat q_{1j}$ by $(q_j\oplus q_1)\oplus(q_j\oplus q_1)(x_0)$, which omits the term $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$ of [[S3761]]. The law then fails at $a_j=1$ when $\lambda_{l_1}$ moves. N87's decomposition: $n=3$, $k=1$, $T_*=1$, $A=\{x_3=0\}$, $c=\frac{1-i}2$,
$$\mathbf 1_{\Lambda_1}=c\,i^{x_1}\mathbf 1_A+c\,i^{x_2}\mathbf 1_A-(1-i)\mathbf 1_{\{000\}}-(1+i)\mathbf 1_{\{110\}}+\mathbf 1_{\{001\}}.$$
At $x_0=100$, $x=010$, the sealed left side is $0$ and the right side is $-\frac{1+i}2$. With the function of S3761, $\hat q_{12}(010)=1$ and the left side is $c\cdot(-i)=-\frac{1+i}2$.

What changed. In part 2, $\hat q_{1j}$ is the function of S3761, so the display is [[S3763]] at a point of $\Omega_{T,a}^\circ$. The last sentence records where the sealed formula is still right; there the sealed clause stands. In part 1, $R_k$, undefined on S3562, is the $R_k$ of [[S3829]], and the bound comes from [[S2722]](1), (3) with Vandermonde (N87), not from S3182 or [[S3992]], which are about flats in a subcube. `uses` drops S2101, S2561, S2620, S2720, S2721, S3992 and adds S3760, S3762, S3829.

Proof: route 16 Lemma 2.1, with the route's anchor formula read through [[S3762]].

## Evidence

- `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 2.1 (Lemma 2.1).
- `attacks/round36-referee/referee-N87.md`, notes on S3562 (the decomposition, the check of part 1).
- [[S3563]]: `scripts/round32_krypton_audit.py` Experiment 2 computes the sign in the integer-exponent convention $\tau_j=i^{\lambda+a_j+2q_j}$ (lines 569-572, 605-609), where its $\hat q_{1j}$ is that of S3761.

## History

- 2026-10-31 created in round 36 by agent Y12 as successor of S3562 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: successor of S3562, nullvector law with the $\hat q_{1j}$ of S3761; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Correct. Part 1: De Morgan, S2560(2), S2722(1),(3) with Vandermonde. Part 2 is S3763 at a layer point. Sealed example of the Description recomputed. |
