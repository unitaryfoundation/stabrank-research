---
id: S39690
aliases: [S39690]
kind: theorem
title: fixed elimination identities cost at least d/(R+1) already on single stabilizer residuals - the 2-design property of stabilizer states replaces the Haar average of S39481, so no identity determined by the cluster group beats 2(1-2^(-h))/(1+2^(1-N)) against a stabilizer residual
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S39481]
assumes: []
concludes: []
related: [S2301, S39482, S39483, S39692]
proofs: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [barrier, block-elimination, Pauli-postselection, sinha-lovitz, 2-design, NORM-BASED, round60]
lean:
statement_sha: 6ff3e4b887a72e32
---

## Statement

Let $H$, $P$, $Y$, $d$ be as in S39481 ($N$ qubits, $|H|=2^h\ge2$, $d=2^N(1-2^{-h})$), and suppose $I-P=\sum_\alpha\lambda_\alpha W_\alpha\Pi_\alpha$ (finite sum) with $\lambda_\alpha\in\mathbb C$, $\Pi_\alpha$ orthogonal projectors with $\Pi_\alpha P=0$ and $\mathrm{rank}\,\Pi_\alpha\le R$, and $W_\alpha$ isometric on $\mathrm{range}\,\Pi_\alpha$. Then some normalized stabilizer state $s$ with $(I-P)s\ne0$ satisfies
$$\Big(\sum_\alpha|\lambda_\alpha|\,\|W_\alpha\Pi_\alpha(I-P)s\|\Big)^2\ \ge\ \frac{d}{R+1}\,\|(I-P)s\|^2 .$$
If every $\Pi_\alpha$ is a stabilizer code projector, the right side is at least $2(1-2^{-h})(1+2^{1-N})^{-1}\|(I-P)s\|^2$.

## Description

Upgrades the Scope sentence of S39481 (which left stabilizer residuals as a SKETCH) to a theorem with the same constant. The block-elimination step of Sinha-Lovitz (S2301(1)) meets only residuals $(I-P)v$ of stabilizer combinations; this card shows that one single stabilizer state already forces the factor $2(1-2^{-h})$ (up to $1+2^{1-N}$) on every operator identity built from code projections followed by isometries, so S-L's identity (which attains $2(1-2^{-h})$ on every stabilizer state outside the code with no $\pm g$ in its group, S39481(b)) is optimal in this class.

Proof. $M=2^N$; stabilizer states form a 2-design, $\mathbb E_s|s\rangle\langle s|^{\otimes2}=(I+\mathrm{SWAP})/(M(M+1))$. As $\Pi_\alpha(I-P)=\Pi_\alpha$ and $W_\alpha$ is isometric on the range, $X_\alpha=\|\Pi_\alpha s\|$, $\mathbb EX_\alpha^2=R_\alpha/M$, $\mathbb EX_\alpha^4=R_\alpha(R_\alpha+1)/(M(M+1))$. Hölder ($(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$) gives $\mathbb EX_\alpha\ge R_\alpha/\sqrt{M(R+1)}$; the trace inequality $\sum|\lambda_\alpha|R_\alpha\ge d$ of S39481 gives $\mathbb ES\ge d/\sqrt{M(R+1)}$ for $S=\sum|\lambda_\alpha|X_\alpha$. With $Y=\|(I-P)s\|^2$, $\mathbb EY=d/M$, and $S=0$ where $Y=0$, Cauchy-Schwarz gives $\mathbb E[(S^2/Y)1_{Y>0}]\ge(\mathbb ES)^2/\mathbb EY\ge d/(R+1)$; take a maximizer.

Scope. The identity is an operator identity depending only on $H$ (and the pieces), and the bad $s$ depends on it. Not covered: identities chosen after the list of survivors is known and valid only on its span (for those see S39692 at sparse targets), splits $v=Av+\dots$ with $A\ne P$, and pieces that are sums of postselections. Any 2-design in place of the stabilizer states gives the same bound.

## Evidence

`attacks/round60-skeleton-uncertainty/09-referee-03.md` §3 F1 (referee 09 of line 03).

## History

- 2026-11-23 created in round 60 by referee 09 (refereeing line 03), as the PROVED form of the Scope SKETCH of S39481.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
