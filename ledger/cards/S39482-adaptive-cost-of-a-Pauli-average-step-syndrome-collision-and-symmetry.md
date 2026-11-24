---
id: S39482
aliases: [S39482]
kind: proposition
title: adaptive cost of one Pauli-average elimination step - rho(u) lies in [1,2], is at least 2(1 - coll/2)^2 and at most 1 + 4 sqrt(1 - p_max) in the syndrome distribution of the residual, equals 1 iff the residual is one syndrome, and symmetries of the vector inside the cluster group cut it to 2(1 - 2^(-h1))
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S2301]
assumes: []
concludes: []
related: [S2300, S39480, S39481, S39483, S39484]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [block-elimination, syndrome, adaptive-cost, Pauli-symmetry, round60]
lean:
statement_sha: b10a90251b0fa9b7
---

## Statement

Let $H$, $P$, $Q_g$ be as in S39481 and $\Pi_\chi=\mathbb E_{g\in H}\chi(g)g$ for characters $\chi$ of $H$. For $0\ne u\in\mathrm{range}(I-P)$ put $p_\chi=\|\Pi_\chi u\|^2/\|u\|^2$ for $\chi\ne1$, $p_{\max}=\max_\chi p_\chi$, $\mathrm{coll}=\sum_\chi p_\chi^2$, and $\rho(u)=(2\,\mathbb E_{g\in H}\|Q_gu\|)^2/\|u\|^2$. Then:
(a) $1\le\rho(u)\le2$, and $\rho(u)=1$ iff $u$ is a joint eigenvector of $H$;
(b) $\rho(u)\ge2(1-\mathrm{coll}/2)^2\ge2(1-p_{\max})$;
(c) $\rho(u)\le(\sqrt{p_{\max}}+\sqrt{2(1-p_{\max})})^2\le1+4\sqrt{1-p_{\max}}$;
(d) if $hu=u$ for all $h$ in a subgroup $H_0\le H$ of index $2^{h_1}$, then $\rho(u)\le2(1-2^{-h_1})$;
(e) if $hv=v$ for all $h\in H_0\le H$ and $g\in H$, then $hQ_gv=Q_gv$ for $h\in H_0$ and $gQ_gv=-Q_gv$.

## Description

The step $\Lambda(v)\le\sqrt D\|Pv\|+2\,\mathbb E_g\Lambda(Q_gv)$ of S2301(1) costs $\sqrt{\rho(u)}$ on the residual $u=(I-P)v$; S-L use $\rho\le2$. This card is the exact accounting when the step is charged per residual. A step cost $1+O(r^{-\beta})$, which S39480(i) needs for an exponent below $\frac12$, requires $1-\mathrm{coll}=O(r^{-\beta})$ by (b) and is guaranteed by $1-p_{\max}=O(r^{-2\beta})$ by (c): the residual must be nearly one syndrome of the cluster code. Symmetries of $v$ inside the cluster group help through (d) and are inherited by the children through (e), but only the ones commuting with later cluster groups survive. S39483 shows that sparse residuals are never nearly one syndrome.

Proof. $X_g=\|Q_gu\|^2/\|u\|^2=\sum_{\chi(g)=-1}p_\chi$; over uniform $g$, $\mathbb EX=\frac12$ and $\mathbb EX^2=\frac14+\frac14\mathrm{coll}$ (distinct nontrivial characters give independent signs), and $\rho=4(\mathbb E\sqrt X)^2$. (a) Jensen; $\sqrt X\ge X$ with equality iff $X\in\{0,1\}$. (b) $\sqrt y\ge1+\frac{y-1}2-\frac{(y-1)^2}2$ for $y\ge0$ (the difference is $\frac12(s-1)^2s(s+2)$ at $y=s^2$), applied to $y=2X$. (c) Split off the heaviest syndrome component $u_0$: $2\mathbb E\|Q_gu_0\|=\|u_0\|$ and $2\mathbb E\|Q_gu_1\|\le\sqrt2\|u_1\|$. (d) $Q_gu$ depends on $gH_0$ and vanishes on $H_0$; Cauchy-Schwarz over the $2^{h_1}-1$ nontrivial cosets with $\sum_{\bar g}\|Q_{\bar g}u\|^2=2^{h_1-1}\|u\|^2$. (e) $H$ is abelian.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.3 (Proposition C).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
