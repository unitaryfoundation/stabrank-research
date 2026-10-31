---
id: S2381
aliases: [S2381]
kind: proposition
title: Abelian kernel intersection and single-phase character-coset basis for merged full-support codes
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S4270]
assumes: []
concludes: []
related: [S2160, S2262]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md]
referees: [attacks/round36-referee/referee-N79.md]
superseded_by:
tags: [quadratic-phases, code-merging, kernel-intersection, character-coset, qup2, round31]
statement_sha: 70a9a9614a0a5b8c
---

## Statement

Let $|\phi_{j_1}\rangle, \dots, |\phi_{j_q}\rangle$ be $q$ normalized full-support quadratic phases on $\mathbb{F}_2^n$ with $\mathbb{Z}_4$-phases $a_{j_m}$ and symmetric bilinear forms $B_{j_m}$, and put $R_{j_m} := a_{j_m} - a_{j_1}$ for $m = 2, \dots, q$. Then:
1. The intersection of their phase-free stabilizer groups is the graph subgroup
   $$G_{\mathcal{C}} = \bigcap_{m=1}^q G_{\phi_{j_m}} = \big\{ \overline{X^u Z^{B_{j_1} u}} : u \in K \big\}, \qquad K := \bigcap_{m=2}^q \ker(B_{j_m} - B_{j_1}).$$
2. On $K$, every phase difference $R_{j_m}(u) - R_{j_m}(0) = 2\lambda_m(u) \in 2\mathbb{Z}_4$ is even and defines an $\mathbb{F}_2$-linear functional $\lambda_m : K \to \mathbb{F}_2$. The intersection of the signed stabilizer groups is
   $$H_{\mathcal{C}} = \bigcap_{m=1}^q H_{\phi_{j_m}} = \big\{ g_{j_1}(u) : u \in K_{\mathcal{C}} \big\}, \qquad K_{\mathcal{C}} := \bigcap_{m=2}^q \ker(\lambda_m) \le K.$$
3. The common $+1$ eigenspace $\mathcal{C}$ of $H_{\mathcal{C}}$ has dimension $\dim \mathcal{C} = 2^{\operatorname{codim}_{\mathbb{F}_2^n}(K_{\mathcal{C}})}$ and admits the explicit orthonormal basis
   $$\mathcal{B}_{\mathcal{C}} = \big\{ Z^w |\phi_{j_1}\rangle : w \in K_{\mathcal{C}}^\perp \big\}$$
   consisting entirely of full-support quadratic phases sharing the single bilinear form $B_{j_1}$.

## Description

Connects the stabilizer code-merging operation of Sinha-Lovitz (Lemma 3.2) directly to the relation-group and radical structure of `writeup/qup2.tex` for full-support quadratic phases. Because $(B_{j_m} - B_{j_1})|_K = 0$ on the common kernel $K$, the second difference of $R_{j_m}$ vanishes modulo $4$ on $K$ and $(m_{j_m} - m_{j_1}) \cdot u \equiv u^T(B_{j_m} - B_{j_1})u = 0 \pmod 2$, making $R_{j_m}(u) - R_{j_m}(0) = 2\lambda_m(u)$ a pure $\mathbb{F}_2$-linear functional on $K$. Moreover, because $G_{\mathcal{C}} \cap \mathcal{Z}_n = \{I\}$, the pure-$Z$ operators $\{Z^w : w \in K_{\mathcal{C}}^\perp\}$ commute with $H_{\mathcal{C}}$ and realize all $2^{\operatorname{codim} K_{\mathcal{C}}}$ syndrome sign assignments on $H_{\phi_{j_1}} / H_{\mathcal{C}}$, providing a canonical orthonormal basis of $\mathcal{C}$ in which all $q$ quadratic forms in the cluster are replaced by character twists of $|\phi_{j_1}\rangle$.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 1.3 (Proposition 1.2).

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Correct. All three clauses checked directly. Only Regime I of S2380 is invoked, where its formula is right. |
- 2026-10-31 Invokes only the case $v=0$ and the symbol $g_1$, unchanged in S4270. attacks/round36-referee/Y11-report.md.
