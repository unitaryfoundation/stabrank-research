---
id: S4460
aliases: [S4460]
kind: lemma
title: The peak kernel K_V of a span - basis-free form of 1^T G^(-1) 1, dual formula, average dim V, and K <= 4 for two phases
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S2303, S3421, S1710]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T03.md]
superseded_by:
tags: [gram, peak, reproducing-kernel, full-support, round39]
lean:
statement_sha: d9b98e27842ed66b
---

## Statement

Let $V\ne0$ be a space of functions on $\mathbb F_2^n$, $\langle f,g\rangle=\mathbb E_x\bar fg$, $(e_i)$ an orthonormal basis, $K_V(x)=\sum_i|e_i(x)|^2$. Then: (a) $K_V(x_0)=\max_{0\ne g\in V}|g(x_0)|^2/\|g\|_2^2$, and $V\subseteq V'$ implies $K_V\le K_{V'}$. (b) $\mathbb E_xK_V(x)=\dim V$. (c) If $\phi_1,\dots,\phi_s$ is a basis of $V$ with $\phi_j(x_0)=1$ and Gram matrix $G$, then $K_V(x_0)=\mathbf 1^TG^{-1}\mathbf 1$. (d) $K_V(x_0)=\min\{\|h\|_2^2:\langle h,g\rangle=g(x_0)\ \forall g\in V\}$. (e) $K_V\le2^n$, with equality at $x_0$ iff $\delta_{x_0}\in V$. (f) If $\|P_{V_1}P_{V_2}\|\le\rho<1$ then $K_{V_1+V_2}\le(K_{V_1}+K_{V_2})/(1-\rho)$, with $K_{V_1\oplus V_2}=K_{V_1}+K_{V_2}$ when $\rho=0$. (g) For a nonconstant $\mathbb Z_4$-quadratic phase $p$ with $p(x_0)=1$ and mean $m$, $\kappa(p):=|1-m|^2/(1-|m|^2)\le3$, that is $K_{\mathrm{span}(1,p)}(x_0)=1+\kappa(p)\le4$.

## Description

The constant of Sinha-Lovitz (S2303(2)) on a fixed list is exactly $\sup_xK_V(x)$, and $2^{-n}K_V(x)$ is the leverage of row $x$. It depends on the span only, unlike $\lambda_{\min}(G)$. Clause (d) is the dual form: an upper bound on $K$ is a function $h$ that mimics point evaluation on $S$. Clause (e) with $f=\delta_0$, and $|f(x_0)|^2/\mathbb E|f|^2\le K_V(x_0)$ for any $f\in V$, are the links to rank lower bounds. Proof of (g): real $p$ has $\Pr[p=1]\ge\frac14$ by the minimum distance of $RM(2,n)$. For $p$ of order 4, split on the hyperplane where $p$ is real, $m=\frac12(m_0+im_1)$, $m_0\ge-\frac12$, and the claim is $m_0^2+m_1^2-m_0\le2$.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 1 (Lemmas 1.1, 1.2).

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T03.md`): Correct. Clauses (a)-(f) are standard reproducing-kernel facts, each rechecked. (g): real case by $RM(2,n)$ distance, order-4 case by the split $m=\frac12(m_0+im_1)$, reducing to $m_0^2+m_1^2-m_0\le\frac74$. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L02-report.md`.
