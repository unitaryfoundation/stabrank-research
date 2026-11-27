---
id: S40160
aliases: [S40160]
kind: theorem
title: point extremality - peak, fidelity and the full-support, Clifford and Walsh extent ratios lie in [1, 2^n] with the point at the top, so every certificate built on them, Gram and lambda_min certificates included, certifies at most Q(ceil(log2 R(g))) <= Q(n) for every target on n bits
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S2302, S2303, S4460, S4483, S39980, S39981]
assumes: []
concludes: []
related: [S4461, S4455, S39063, S39982, S39984, S40161, S40162]
proofs: [attacks/round61-gain/07-referee-03.md]
referees: [attacks/round61-gain/09-referee-referee-cards.md]
superseded_by:
tags: [barrier, full-support, NORM-BASED, uncertainty-principle, gram, conditioning, point-extremality, round61]
lean:
statement_sha: cd8bad6283ee52ed
---

## Statement

Notation of S39980 on $\mathbb F_2^n$; $Q(c)=\mathrm{fs}(\delta^{(c)}_0)$ with $Q(0)=1$; $\mathcal R=\{P,\ 1/F_{\rm fs},\ R_{\rm fs},\ R_C,\ R_{\rm W}\}$.
(a) For every $0\ne g$ on $\mathbb F_2^n$ and every $R\in\mathcal R$, $1\le R(g)\le2^n$; and $R(\delta^{(c)}_0\otimes\mathbf 1)=2^c$ for $0\le c\le n$.
(b) Let $R\in\mathcal R$ and let $\beta$ satisfy $R(h)\le\beta(\mathrm{fs}(h))$ for every $h$ in a class containing the functions $\delta^{(c)}_0\otimes\mathbf 1$, $0\le c\le n$. Then for every $0\ne g$ on $\mathbb F_2^n$: $\min\{s:\beta(s)\ge R(g)\}\le Q(\lceil\log_2R(g)\rceil)\le Q(n)$.
(c) If $\varphi_1,\dots,\varphi_s$ are linearly independent $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ with Gram matrix $G_{jk}=\mathbb E\,\bar\varphi_j\varphi_k$ and span $V$, then every $0\ne g\in V$ has $P(g)\le\max_xK_V(x)\le s/\lambda_{\min}(G)$ and $1/F_{\rm fs}(g)\le s/\lambda_{\min}(G)$.

## Description

NORM-BASED barrier, referee 07 of round 61. It is the reason behind S39981: the scalars that Sinha–Lovitz-type arguments use are maximized by point indicators, so no certificate built on them can show that any function on $n$ bits is harder than the point on $n$ bits. For $W_m$ the cap is $Q(m)\le2Q(m-1)$ for the extents, whatever $W_m$'s values are; S39980 sharpens it to $Q(\lceil m-\log_2m\rceil)\le Q(m-1)$ for peak and fidelity. A gain certificate must use a quantity on which $W_m$ beats every function of rank below the target, in particular one that point indicators do not maximize.

Proofs. (a) $\|g\|_\infty^2\le\sum_x|g(x)|^2=2^n\mathbb E|g|^2$. The characters $\chi_z$ are phases and orthonormal, so Parseval gives $\max_z|\mathbb E\bar\chi_zg|^2\ge2^{-n}\mathbb E|g|^2$, i.e. $1/F_{\rm fs}\le2^n$; $F_{\rm fs}\le1$ by Cauchy–Schwarz. $R_C\le R_{\rm fs}\le R_{\rm W}$ (S39980(c)), and $(\sum_z|\hat g(z)|)^2\le2^n\sum_z|\hat g(z)|^2=2^n\mathbb E|g|^2$. Lower bounds: $\Lambda_C(\mathrm{diag}\,g)\ge\|g\|_\infty$ (unitaries have norm 1), so $R_C\ge P\ge1$, and $R_{\rm W}\ge R_{\rm fs}\ge R_C$. Values at $\delta^{(c)}_0\otimes\mathbf 1=2^{-c}\sum_{z\in\mathbb F_2^c}\chi_z$: sup norm 1, mean square $2^{-c}$, every extent equal to 1, fidelity $2^{-c}$ (S39980(b),(d) on $c$ bits).
(b) $c=\lceil\log_2R(g)\rceil\in[0,n]$ by (a); $h=\delta^{(c)}_0\otimes\mathbf 1$ has $R(h)=2^c\ge R(g)$ and $\mathrm{fs}(h)=Q(c)$ (S4483); apply S39981(a). $Q$ is nondecreasing.
(c) Replace $\varphi_j$ by $\overline{\varphi_j(x)}\varphi_j$: still phases, Gram $D^*GD$ with $D$ diagonal unitary, same spectrum; S4460(c) gives $K_V(x)=\mathbf 1^T(D^*GD)^{-1}\mathbf 1\le s/\lambda_{\min}(G)$, and $P(g)\le\max_xK_V(x)$ by S4460(a). Frame bound: for $g=\sum_jc_j\varphi_j$, $\sum_j|\mathbb E\bar\varphi_jg|^2=c^*G^2c\ge\lambda_{\min}(G)\,c^*Gc=\lambda_{\min}(G)\,\mathbb E|g|^2$, and each term is at most $F_{\rm fs}(g)\,\mathbb E|g|^2$.

Consequences.
- Any certificate "$\lambda_{\min}\ge\Lambda(s)$" turns through (c) into a certificate on $P$ or $1/F_{\rm fs}$ with envelope $s/\Lambda(s)$ (or $\sigma(s)/\Lambda(s)$ if one decomposition of size $\sigma(s)$ per function is used), so (b) caps it. This holds whether the bound is over all lists (where S4461 forces $\Lambda(s)\le2^{-(s-1)}$, so only linear bounds), over optimal decompositions, or over well-chosen bases of the span. For $W_m$ the certified gain is at most 1.
- The location-free span scalar $\max_xK_V$ is capped the same way, by the span of an optimal decomposition of $\delta^{(c)}_0\otimes\mathbf 1$.
- Not covered: location-sensitive span quantities such as $(K_V(e_i))_{i\le m}$ (S39984, S40162), quantities that depend on the decomposition rather than on the target, and scalars that point indicators do not maximize. Being location-free is not enough for a cap: $\mathrm{fs}$ itself is location-free.

## Evidence

`attacks/round61-gain/07-referee-03.md` §2.1–2.3.

## History

- 2026-11-23 created in round 61 by referee 07 (refereeing line 03).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/09-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
