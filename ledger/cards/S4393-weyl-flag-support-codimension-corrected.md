---
id: S4393
aliases: [S4393]
kind: lemma
title: Weyl flag support codimension on full-support phases - support is a coset of (D rad)^perp, cap, and exact one-step healing
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2301, S2360, S4270]
assumes: []
concludes: []
related: [S3440, S2381, S3785, S0001]
proofs: [attacks/round38-prove/P08-note.md]
referees: [attacks/round38-prove/referee-Q15.md]
superseded_by:
tags: [quadratic-uncertainty-principle, full-support-stabilizer-rank, weyl-operator, support-codimension, round38, successor]
lean:
statement_sha: 8a3c7d4688435c4e
---

## Statement

Let $\phi_1,\phi_\ell$, $B_1,B_\ell$, $g_1(u)$, $\zeta_{\ell,u}$ be as in S4270, and $D=B_\ell-B_1$, a symmetric form on $\mathbb F_2^n$, not necessarily alternating. For a subspace $U$ of dimension $j$ put $\mathrm{Rad}(U)=\{u\in U:u^TDw=0\ \forall w\in U\}$, $K(U)=\ker D\cap U$, $T(U)=D\,\mathrm{Rad}(U)$ and
$$t(U)=\dim T(U)=\dim\mathrm{Rad}(U)-\dim K(U)=j-\mathrm{rk}(D|_{U\times U})-\dim K(U).$$
Let $\Pi=2^{-j}\sum_{u\in U}\varepsilon(u)g_1(u)$ for a $\pm1$ character $\varepsilon$ of $U$; these are exactly the projectors onto minimal joint eigenspaces of $H_U=\{g_1(u):u\in U\}$, and they include the branch projectors of S2360.

1. $\Pi|\phi_\ell\rangle\ne0$ iff $\varepsilon(u)\zeta_{\ell,u}=1$ for all $u\in K(U)$. In that case $\Pi|\phi_\ell\rangle$ is a scalar multiple of a stabilizer state, its computational support is a coset of $T(U)^\perp$, of codimension $t(U)$, and $\|\Pi|\phi_\ell\rangle\|^2=2^{\dim K(U)-j}$.
2. $0\le t(U)\le\min(j,\lfloor\frac12\mathrm{rk}\,D\rfloor,n-j)$.
3. (Healing.) (i) If $U=U'\oplus\langle y\rangle$ and $r^TDy=1$ for some $r\in\mathrm{Rad}(U')$, then $\mathrm{Rad}(U)=\{w\in\mathrm{Rad}(U'):w^TDy=0\}$, $K(U)=K(U')$ and $t(U)=t(U')-1$. (ii) If $U''\le U$, $u\in\mathrm{Rad}(U'')\setminus\ker D$, $y\in U$ and $u^TDy=1$, then $Du\notin T(U)$ while $Du\in T(U'')$: the functional $x\mapsto x\cdot Du$ is constant on the support for $U''$ and non-constant on the support for $U$. (iii) $\mathrm{span}(u,y)$ has Gram matrix $\begin{pmatrix}0&1\\1&a\end{pmatrix}$, $a=y^TDy$, so it is nondegenerate, and alternating iff $a=0$.

## Description

Successor of S3440. What was wrong with the root: (a) "coset of $(\ker(D|_{U})\cap U)^\perp$" fails under both readings: at $n=2$, $\phi_1=|{+}{+}\rangle$, $\phi_\ell=CZ|{+}{+}\rangle$, $U=\langle e_1\rangle$, the support is $\{x_2=0\}$, a coset of $(De_1)^\perp=\langle e_1\rangle$; (b) $D|_U$ need not be alternating, as $n=1$, $|+\rangle$, $|{+i}\rangle$ shows; (c) "symplectic hyperbolic plane" holds only for $a=0$. The codimension identity and the cap stand, for non-alternating $D$ too. "Restoring its support contribution" is now the precise clause 3(ii), and 3(i) is an exact one-step drop.

Proof idea. $|S(x)|^2$ for the Gauss sum $S(x)=\sum_{u\in U}\varepsilon(u)\zeta_{\ell,u}(-1)^{x\cdot Du}$ reduces to a character sum over $\mathrm{Rad}(U)$, because $\zeta_{u\oplus w}=\zeta_u\zeta_w(-1)^{u^TDw}$ and $\zeta_u^2=(-1)^{u^TDu}$. The cap: $T(U)\subseteq U^\perp$, and $T(U)$ is totally isotropic for the nondegenerate form on $\mathrm{im}\,D$. S3785 is the same support computation in Pauli form, for trivial $\varepsilon$.

## Evidence

`attacks/round38-prove/P08-note.md`, section S3440.

## History

- 2026-10-31 created in round 38 by agent P08 as the successor of S3440.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q15.md`): Correct. Gauss-sum reduction to $\mathrm{Rad}(U)$, nonvanishing criterion, coset of $T(U)^\perp$, norm, cap and all healing parts rederived; tested at $U=0$, $U=\mathbb F_2^n$, $D=0$, and non-alternating $D$. |
- 2026-10-31 Created in round 38 as the successor of S3440: support a coset of $T(U)^\perp$, norm, cap, exact one-step healing; see attacks/round38-prove/P08-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
