---
id: S37142
aliases: [S37142]
kind: lemma
title: flat-indicator band skipping costs exponentially - writing 1 minus delta_0 on F_2^Delta with flats of dimension below r avoiding 0 and flats of dimension above r' needs (1+|S| 2^(r-1))(1+|L|) at least 2^min(Delta, r'+1); distance from the point state is dimension
status: proved
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S37024, S37140, S37141, S36660, S2303]
proofs: [attacks/round55-beyond-linear/20-referee-17.md]
referees: []
superseded_by:
tags: [uncertainty-principle, Fourier, flats, Lagrangian-distance, test-case, NORM-BASED]
lean:
statement_sha: 57cb11d0a1f01d56
---

## Statement

Let $\Delta\ge1$ and let $\delta(u,w)=\Delta-\dim(L_u\cap L_w)$ be the Lagrangian distance of stabilizer states on $\Delta$ qubits.
(a) If $h:\mathbb F_2^\Delta\to\mathbb C$ is nonzero and $h=\sum_{F\in\mathcal L}c_F\mathbf 1_F$ for a finite family $\mathcal L$ of affine subspaces, each of dimension at least $g$, then $|\mathrm{supp}\,h|\cdot|\mathcal L|\ge2^g$.
(b) Let $1\le r\le r'$ be integers and $\mathbf 1_{\mathbb F_2^\Delta\setminus\{0\}}=\sum_{F\in\mathcal S}c_F\mathbf 1_F+\sum_{F\in\mathcal L}c_F\mathbf 1_F$, where every $F\in\mathcal S$ is an affine subspace with $\dim F<r$ and $0\notin F$, and every $F\in\mathcal L$ is an affine subspace with $\dim F>r'$. Then $(1+|\mathcal S|\,2^{r-1})(1+|\mathcal L|)\ge2^{\min(\Delta,r'+1)}$.
(c) For every stabilizer state $v$ on $\Delta$ qubits, $\delta(\mathbf 1_{\{0\}},v)=\dim A_v$.

## Description

Proof (NORM-BASED, uncertainty principle on $\mathbb F_2^\Delta$). (a) The Walsh transform of $\mathbf 1_{a+V}$ is $(-1)^{\xi\cdot a}|V|\mathbf 1_{V^\perp}(\xi)$, so $\mathrm{supp}\,\hat h\subseteq\bigcup_{\mathcal L}V_F^\perp$ has at most $|\mathcal L|2^{\Delta-g}$ points; for $h\ne0$, $\|\hat h\|_\infty\le\|h\|_1\le|\mathrm{supp}\,h|^{1/2}\|h\|_2$ and Parseval $2^\Delta\|h\|_2^2=\|\hat h\|_2^2\le|\mathrm{supp}\,\hat h|\,\|\hat h\|_\infty^2$ give $|\mathrm{supp}\,h|\,|\mathrm{supp}\,\hat h|\ge2^\Delta$. (b) $h=\mathbf 1-\sum_{\mathcal L}c_F\mathbf 1_F=\mathbf 1_{\{0\}}+\sum_{\mathcal S}c_F\mathbf 1_F$ has $h(0)=1$ and $|\mathrm{supp}\,h|\le1+|\mathcal S|2^{r-1}$; apply (a) to $\mathcal L\cup\{\mathbb F_2^\Delta\}$ with $g=\min(\Delta,r'+1)$. (c) $L_{\mathbf 1_{\{0\}}}$ consists of the classes of $Z^z$, and $Z^zv=(-1)^{z\cdot y}v$ is proportional to $v$ iff $z\perp V_v$; so the intersection has dimension $\Delta-\dim V_v$.

Meaning for ULL (S37024), test T2 of line 17: around the point state, distance is dimension for every phase, so an identity for $\mathbf 1_{y\ne0}$ by $K$ flat pieces that skips the distance band $[r,Cr]$ (with $\Delta>Cr$) needs $(K+1)^22^{r-1}\ge2^{Cr+1}$, i.e. $r\le\frac{2\log_2(K+1)-2}{C-1}$: cut pieces close the band at logarithmic scales, far below ULL's threshold $A\Lambda(K)$. Phase pieces are Fourier-spread and escape (a); for them the dual form of UC (S36660, through S2303(2)) is the relevant bound, which is why ULL carries the threshold $\Lambda(K)$. Scope: in $\mathbb F_2^B\times\mathbb F_2^\Delta$ only near terms are forced to have thin $y$-fibres; far terms can be thin in $y$ and far through their $x$-part, so this lemma settles T2's model, not ULL at steep centres.

## Evidence

`attacks/round55-beyond-linear/20-referee-17.md`, Section 1.6, test (U2).

## History

- 2026-11-23 created in round 55 by referee 20 (of line 17).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
