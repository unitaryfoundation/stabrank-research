---
id: S2521
aliases: [S2521]
kind: theorem
title: code-cluster feature degree bound - deg_eps(f) <= C(ceil(log2(C/eps)) + 3) + sum log2(d_j) - 2
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1421, S3814]
assumes: []
concludes: []
related: [S1423, S1425, S1480, S1483, S1700, S2526]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md]
referees: [attacks/round36-referee/referee-N122.md]
superseded_by:
tags: [approximate-degree, stabilizer-codes, feature-clustering, Razborov-Smolensky, round31]
lean:
statement_sha: f6f5be003d5c9225
---

## Statement

If $f:\mathbb F_2^n\to\{0,1\}$ is written as $f=\sum_{j=1}^C v_j$ where each $v_j$ belongs to a stabilizer code $\mathcal C_j\subseteq(\mathbb C^2)^{\otimes n}$ of dimension $d_j=2^{\ell_j}$ ($1\le j\le C$, $C\ge1$), then for every $\epsilon\in(0,1)$ there exists a polynomial $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$ ($x$ uniform on $\mathbb F_2^n$) of degree at most
$$\deg_{\mathbb F_2}(p)\le C\bigl(\lceil\log_2(C/\epsilon)\rceil+3\bigr)+\sum_{j=1}^C\log_2 d_j-2.$$
In particular, if $C=1$ ($f\in\mathcal C_1$), then $\deg_\epsilon(f)\le\lceil\log_2(1/\epsilon)\rceil+\log_2 d_1$.

## Description

Strictly sharpens the pointwise feature bound [[S1421]] (which is the singleton case $C=r$, $d_j=1$, $\log_2 d_j=0$). By [[S2520]], each code cluster $v_j\in\mathcal C_j$ has the form $\mathbf 1_{A_{\mathcal C_j}}(x)\tau^{(j)}_0(x)\Psi_j(\lambda_{j,1}(x),\dots,\lambda_{j,\ell_j}(x))$ with a single master flat $A_{\mathcal C_j}$, a single quadratic phase $\tau^{(j)}_0(x)=i^{\ell^{(j)}_0(x)}(-1)^{q^{(j)}_0(x)}$, and $\ell_j=\log_2 d_j$ linear forms. Since $f(x)\in\{0,1\}$ and $|\tau^{(1)}_0(x)|=1$ everywhere on $\mathbb F_2^n$, $f(x)=1\iff\overline{\tau^{(1)}_0(x)}f(x)\ne0$, which factors out $\tau^{(1)}_0(x)$ completely (removing the quadratic and linear phase of cluster $1$) and replaces $\tau^{(j)}_0$ for $j\ge2$ by $\overline{\tau^{(1)}_0}\tau^{(j)}_0=i^{\tilde\ell_j}(-1)^{\tilde q_j}$. Approximating the $C$ master flat indicators $\mathbf 1_{A_{\mathcal C_j}}$ with codimension $>s=\lceil\log_2(C/\epsilon)\rceil$ by $0$ (or Razborov random products of degree $s$) and keeping those of codimension $\le s$ exact gives error $\le\epsilon$ and degree at most $(s+\ell_1)+\sum_{j=2}^C(s+\ell_j+3)=Cs+3(C-1)+\sum_{j=1}^C\ell_j$. Consequence for Sinha-Lovitz code merging: merging any two clusters $\mathcal C_a,\mathcal C_b$ with $\mathrm{Tr}(P_aP_b)>2^{-(s+3)}=\frac{\epsilon}{8C}$ reduces $C$ by $1$ (saving $s+3$ in degree) while increasing $\sum_j\log_2 d_j$ by $-\log_2\mathrm{Tr}(P_aP_b)<s+3$, strictly lowering the degree bound regardless of coefficient cancellation between clusters.

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 2, Theorem 2.2.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: needs $\deg q\le2$, unit modulus, $\ell_j$ forms, all hold for $q_0'$; sealed bound stands (note N2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Minor. Route's Lemma 2.1 is false for a fixed $\tau_0$; substituting S3814's $q_0'$ leaves feature count, degree count and error bound unchanged. Route proves $-3$, sealed $-2$ is weaker. |
