---
id: S1683
aliases: [S1683]
kind: lemma
title: twist lifts - a 0/1 lift in V whose Walsh slices are one common Pauli twist of the rays forces c to be 0/1 (phi = 1, any k) or a scalar times a unit-valued vector (diagonal twists, any phi)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S0662, S0921, S1680]
assumes: []
concludes: []
related: [S1546, S1542, S1544, S1682, S1330]
proofs: [attacks/round30-structure/04-mixed-lifts.md]
referees: [attacks/round30-structure/19-referee-04.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [contraction, lift, 0/1-target, chain, round30]
statement_sha: f01fbe4d8ab1c2dc
---

## Statement

In the setting of [[S1680]], suppose the lift is a *twist lift*: for every $z\in\mathbb F_2^k$ there are $\mu_z\in\mu_4$ and a Pauli operator $Q_z=X^{\alpha_z}Z^{\beta_z}$ with $s'_l(\cdot,z)=\mu_zQ_zr_l$ for all $l$. (a) If $\varphi=\mathbf 1$, then $c\in\{0,1\}^{2^n}$. (b) If every $Q_z$ is diagonal ($\alpha_z=0$) and the supports of the $r_l$ form a connected overlap graph, then $c=\lambda u$ with $u\in(\{0\}\cup\mu_4)^{2^n}$ and $|\lambda|^2=2^r$ for a single $r\ge0$. In particular, if $V$ is a two-strand chain span ([[S0662]]) with $L$ levels, then in both cases $\chi(c)\le2L+3<M$ ([[S0921]]), so no twist lift contracts onto a vector with $\chi(c)=M$.

## Description

A lift-type-independent statement for one natural family: the Clifford images $\tilde t=U(|0^k\rangle\otimes c)$ in which the Walsh slices of the lift are common twists of $c$. Proof: $b_z=\mu_zQ_zc$ has $|b_z(x)|=|c(x+\alpha_z)|$, and since $|\varphi|=1$, Parseval on the ancillas gives $\sum_z|b_z(x)|^2=2^k\sum_y\tilde t(x,y)$. (a) For $\varphi=\mathbf 1$ the right side is $2^kc(x)$; summing over $x$, $\sum_xc(x)^2=\sum_xc(x)$ with $c(x)\in\mathbb Z_{\ge0}$. (b) $b_z(x)=g_x(z)c(x)$ with $g_x(z)=\mu_z(-1)^{\beta_z\cdot x}$, a full-support stabilizer phase in $z$ (the restriction of $s'_l$ to $\{x\}\times\mathbb F_2^k$); inverting $W$, $\varphi(y)\tilde t(x,y)=c(x)\hat g_x(y)$ where $\hat g_x$ (the normalised Walsh transform) has modulus $2^{-r_x/2}$ on a flat of size $2^{r_x}$, so a $0/1$ column forces $|c(x)|^2=2^{r_x}$; parallel slices of $s'_l$ differ by a Pauli factor, so $\hat g_x,\hat g_{x'}$ are translates and $r_x$ is constant along each support and, by connectivity, on $\mathrm{supp}\,c$. The supports of a two-strand chain's pieces are connected ($G_0\supset F^0_a$, $F^0_a\cup T^1_a\supset T^1_a$, and so on). Scope: it does not cover block twists, which do occur among the per-$z$ solutions ([[S1682]]), nor non-diagonal twists through a complex $\varphi$; so it does not settle [[S1546]]. Twist lifts do exist (for $0/1$ $c$, e.g. $c\otimes\delta_0$, which is lossless in the sense of [[S1321]] but has $\chi(c)\le2L+2$); the lemma says they never reach rank $M$. Part (a) needs neither diagonal twists nor connectivity.

## Evidence

- `attacks/round30-structure/04-mixed-lifts.md` Lemma 3.1.

## History

- 2026-10-10 created in round 30 by route 04.
- 2026-10-10 refereed Correct after fix by round 30 route 19 (`attacks/round30-structure/19-referee-04.md` Section 5: (a), (b), the Gaussian-integer step and the chain connectivity re-derived). Statement fixed before first build: old "so no twist lift is lossless", new "so no twist lift contracts onto a vector with $\chi(c)=M$" (twist lifts of $0/1$ vectors such as $c\otimes\delta_0$ are lossless in the sense of [[S1321]]). `uses` + S0373, S0662. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Correct. Parseval gives (a); Walsh inversion and Pauli-related slices give (b) with $c(x)\in\varpi^r\mu_4$ in $\mathbb Z[i]$; S0921 closes; $\dim V=4L+2$ for every two-strand chain. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
