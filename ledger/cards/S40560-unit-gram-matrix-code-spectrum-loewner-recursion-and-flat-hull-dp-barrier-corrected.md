---
id: S40560
aliases: [S40560]
kind: theorem
title: unit Gram matrix code spectrum, Loewner-order Pauli elimination recursion, and flat-hull DP barrier for RFSW and RDS (corrected S40483)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S3421, S4394, S4460, S40161]
assumes: []
concludes: []
related: [S40483, S40160, S40162, S40220, S40221, S39984]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md, attacks/round62-dicke-beyond-32-25/05-referee-03.md]
referees: []
superseded_by:
tags: [barrier, leverage, gram, unit-gram, full-support, W-state, NORM-BASED, correction, round62]
lean:
statement_sha: 6ffd05b6c0939493
---

## Statement

Let $m\ge1$. On $L^2(\mathbb F_2^m,\mathbb E)$, let $U=\mathrm{span}\{\hat e_1,\dots,\hat e_m\}$ with orthonormal basis $\hat e_i=2^{m/2}\delta_{e_i}$, $\hat w=m^{-1/2}\sum_{i=1}^m\hat e_i$, and for any subspace $V\subseteq L^2(\mathbb F_2^m,\mathbb E)$ let $M(V):=P_UP_VP_U$ (so $M(V)_{ii}=2^{-m}K_V(e_i)$, [[S4460]]). Denote by $\|A\|_{(k)}=\sum_{j=1}^k\lambda_j(A)$ the $k$-th Ky Fan norm ($1\le k\le m$).
- (a) **Exact code spectrum.** Let $\mathcal C$ be a stabilizer code of dimension $D=2^{m-h}$ ($0\le h\le m$) with abelian Hermitian signed Pauli group $H$ ($|H|=2^h$, $-I\notin H$), $Z$-type subgroup $H_Z=H\cap\{\pm Z^w\}$ of size $2^t$, and translation group $U_H\le\mathbb F_2^m$. Then $M(\mathcal C)_{ii}\in\{0,\,2^tD/2^m\}$ for every $i\in[m]$. If moreover $H_Z=\{I\}$ ($t=0$, $\dim U_H=h$), let $C_1,\dots,C_r$ be the equivalence classes on $[m]$ of $i\sim_H j\iff e_i+e_j\in U_H$. Then $\sum_{a=1}^r(|C_a|-1)\le h$; $M(\mathcal C)$ is block-diagonal across $C_1,\dots,C_r$ with rank-$1$ blocks, diagonal entries $M(\mathcal C)_{ii}=2^{-h}=D/2^m$, nonzero eigenvalues $|C_a|2^{-h}$, trace $mD/2^m$, Ky Fan norms $\|M(\mathcal C)\|_{(k)}\le\min(m,h+k)2^{-h}$ ($1\le k\le m$), and $\langle\hat w,M(\mathcal C)\hat w\rangle\le(1+\frac{h(h+1)}{m})2^{-h}$ for every $0\le h\le m-1$ (tight at every $0\le h\le m-1$, in particular at $h=m-1$, and at $h=1$ when $m\ge2$).
- (b) **Loewner-order elimination and near-orthogonal terminal bound.**
  1. If $V=V_1+V_2$ with $V_1\subseteq\mathcal C$ (any stabilizer code with group $H$, $Q_g=\frac{I-g}{2}$), then in Loewner PSD order,
     $$P_V\ \preceq\ P_{\mathcal C}+2\,\mathbb E_{g\in H}P_{Q_gV_2},\qquad\text{hence}\qquad M(V)\ \preceq\ M(\mathcal C)+2\,\mathbb E_{g\in H}M(Q_gV_2).$$
  2. If $V=\sum_{a=1}^h V_a$ with $V_a\subseteq\mathcal C_a$ ($1\le h\le s$) and $\|P_{\mathcal C_a}P_{\mathcal C_b}\|_{\mathrm{op}}<(2s)^{-1}$ for all $a\ne b$, then $P_V\preceq2\sum_{a=1}^h P_{\mathcal C_a}$, hence $M(V)\preceq2\sum_{a=1}^h M(\mathcal C_a)$.
- (c) **Flat-hull DP barrier for RFSW and RDS.** For every integer $s\ge1$, every $t_0\ge0$, and every subspace $V=\mathrm{span}\{\phi_1,\dots,\phi_s\}$ spanned by $s$ stabilizer states on $\mathbb F_2^m$ of support codimension $t(\phi_j)\le t_0$, running the [[S4394]](A) dynamic program $\mathcal B_{\mathrm{DP}}$ ([[S3421]]) through (b) yields
  $$M(V)_{ii}\ \le\ 2^{-m}2^{t_0}\mathcal B_{\mathrm{DP}}(s)\quad(\forall i\in[m]),\qquad\text{hence}\qquad \|M(V)\|_{(k)}\ \le\ \mathrm{Tr}(M(V))\ \le\ m2^{-m}2^{t_0}\mathcal B_{\mathrm{DP}}(s)\quad(1\le k\le m).$$
  In particular, for $m\ge2$ and a span $V$ of $s$ full-support $\mathbb Z_4$-quadratic phases ($t_0=0$) satisfying the RFSW/RDS condition $M(V)_{ii}\ge1/m$ ($\forall i\in[m]$), this certifies only $\mathcal B_{\mathrm{DP}}(s)\ge2^m/m$, i.e. $v(m)\ge(m-\log_2 m)^2/(32\log_2(2m))$ (zero direct-sum gain over $q(m)$, [[S40161]]).

## Description

NORM-BASED corrected replacement for [[S40483]], fixing three Statement/proof omissions caught in refereeing: (i) clause (c) of [[S40483]] left $s$ unbound and omitted the hypothesis that $V$ is spanned by $s$ stabilizer states of codimension $\le t_0$; (ii) running the [[S4394]](A) DP through (b) enters deeper nodes with $H_Z\ne\{I\}$ (Regime III codimension drops) and terminal near-orthogonal nodes, requiring the general $M(\mathcal C)_{ii}\in\{0,2^tD/2^m\}$ formula in (a) and the terminal Loewner inequality (b2); (iii) tightness at $h=1$ in (a) requires $m\ge2$ (and in fact holds for every $0\le h\le m-1$ via $H=\langle X^{e_1+e_2},\dots,X^{e_1+e_{h+1}}\rangle$).

Meaning: although $M(V)=P_UP_VP_U$ escapes the scalar point-extremality barrier [[S40160]], Pauli block elimination lifts directly to Loewner matrix order on $M(V)$, and every full-support cluster hull code $\mathcal C$ of dimension $D$ carries flat leverage $K_{\mathcal C}(e_i)=D$ across all $m$ units simultaneously (and can have operator norm and $\langle\hat w,M(\mathcal C)\hat w\rangle$ up to $\min(m,h+1)D/2^m=\Theta(mD/2^m)$ at $h\ge m/2$). Hence any hull-code elimination scheme on $M(V)$ is blind to the affine spread of the units and cannot prove RDS ([[S40162]]) or RFSW ([[S40221]]) without first breaking the $\sqrt s$ exponent of $\mathcal B_{\mathrm{DP}}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.3 (Theorem 4).
- `attacks/round62-dicke-beyond-32-25/05-referee-03.md` §1 (`S40483` verdict and full DP/Loewner re-derivation).

## History

- 2026-11-25 created in round 62 by referee 05 as corrected replacement for S40483.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
