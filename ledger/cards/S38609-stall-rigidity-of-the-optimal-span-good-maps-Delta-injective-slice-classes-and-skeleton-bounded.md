---
id: S38609
aliases: [S38609]
kind: theorem
title: Stall rigidity of the optimal span - if chi(W_m tensor Psi) < (1 + delta) chi(Psi), every good admissible map loses at most Delta dimensions of an optimal span and maps it to a near-optimal span, slice-space grouping excess is at most Delta, and the code skeleton of the span has mass at most Delta + 40 chi(Psi)/m
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600, S38605, S38607]
assumes: []
concludes: []
related: [S38251, S38252, S38332, S38601, S38613]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [W-tower, stall, rigidity, kernel, skeleton]
lean:
statement_sha: fa4cfce2dea6b514
---

## Statement

Let $|C|=m\ge3$, $\Psi\ne0$ on $R$, $g=\chi(\Psi)$, $\Phi=W_m\otimes\Psi$, and suppose $K=\chi(\Phi)<(1+\delta)g$; put $\Delta=K-g$. Let $V$ be any optimal span of $\Phi$ (a $K$-dimensional space spanned by stabilizer states containing $\Phi$) and $T$ any basis of $V$ of stabilizer states. Then:
(a) every linear map $F$ sending stabilizer states to stabilizer states or $0$ with $\chi(F\Phi)\ge g$ has $\dim(V\cap\ker F)\le\Delta$ and $\dim F(V)<(1+\delta)\chi(F\Phi)$;
(b) for every partition $\mathcal G$ of $T$, $\sum_{G\in\mathcal G}(|G|-\dim\sum_{t\in G}Y_t)_+\le\Delta$, with $Y_t$ the span of the slices $(\langle x|_C\otimes I)t$;
(c) for all linearly independent $v_1,\dots,v_k\in V$, $\sum_l\Pr_\sigma[\sigma\perp X_{v_l}]\le\Delta+\frac{40}mg$ ($\sigma$ uniform stabilizer on $C$, $X_v$ as in S38607); in particular $V$ contains at most $\frac3{1-2^{-m}}(\Delta+\frac{40}mg)$ linearly independent vectors $u\otimes w$ with $u$ a stabilizer state on $C$;
(d) the vectors of $V$ whose slices $(\langle e_i|_C\otimes I)v$ all vanish form a subspace of dimension at most $\Delta$.

## Description

Proof. (a) S38600: $\dim F(V)\ge\chi(F\Phi)\ge g$, and $K<(1+\delta)g$. (b) S38605(a) at $f=e_1$ with (a) for $F=\langle e_1|$. (c) S38607 with $\dim V=g+\Delta$. (d) such vectors lie in $\ker\langle e_1|$.

Covered by (a): stabilizer bras on $C$ with $\langle\sigma|W_m\rangle\ne0$, two-point and twisted contractions (S38250), the maps $M_{jk}$ (S38254), Pauli projectors fixing $\Psi$ composed with these, and the sub-block restrictions $\Pi_I=\prod_{l\notin I}\frac{I+Z_l}2\cdot\frac{I-Z_I}2$ with $\Pi_I\Phi=W_I\otimes\Psi$ (these give nothing beyond $\langle e_i|$, $i\in I$, but are the good maps along which BK$^*_{\dim}$ would compare $\chi(W_m\otimes\Psi)$ with $\chi(W_{|I|}\otimes\Psi)$). For the tower $\Psi=W_m^{\otimes j}$, (a)-(d) hold with $C$ any of the $j+1$ blocks.

(c) is the new rigidity: RB2 (S38332) and S38252(ii) say the *terms* of a stall are entangled with the new block; (c) says that *every* basis of the optimal span is, i.e. the span is nearly free of low-dimensional code marginals ("skeleton") across every block cut. In the language of hyperplane sections: the W identities put $\Phi$ in every section by a stabilizer hyperplane through $W_m$, and (a) bounds every section by one not through $W_m$ by $\Delta$. The absorbing span of $T\otimes T$ (S38608) satisfies all of (a)-(d) with $\Delta=0$ (generalized to $\phi=T$, $q_\phi=1$), which is why a proof of TG$'$ must exclude skeleton-free tower spans (open SK$_\theta$, S38613).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.4.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
