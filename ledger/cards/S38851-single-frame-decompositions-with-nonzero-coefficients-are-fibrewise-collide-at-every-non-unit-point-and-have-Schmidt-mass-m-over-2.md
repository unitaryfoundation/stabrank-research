---
id: S38851
aliases: [S38851]
kind: proposition
title: Single-frame decompositions of W_m tensor Psi with nonzero coefficients - the identities decouple into decompositions of W_m, every non-unit evaluation fibre has zero or at least two terms, and sum_t 2^(r_t) >= ceil(m/2) chi(Psi) (corrects S38643)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S38643, S38253, S38330, S38332, S38252]
proofs: [attacks/round59-bk-star/08-referee-02.md, attacks/round59-bk-star/02-entangled-regime.md]
referees: []
superseded_by:
tags: [W-tower, single-frame, vanishing, collision]
lean:
statement_sha: c71420d989f89782
---

## Statement

Let $W_m\otimes\Psi=\sum_{t\in T}c_tt$ with $T$ a finite set of stabilizer states on $C\cup R$ ($|C|=m$) and $c_t\ne0$ for every $t\in T$. Suppose there is one Clifford $U$ on $R$ such that every nonzero slice $\langle x|_Ct$ is a multiple of some $U|\lambda\rangle$, $\lambda\in\mathbb F_2^R$. Write $\langle x|_Ct=\kappa_ti^{a_t(x)}U|\tau_t(x)\rangle$ for $x\in P_t$ (the $C$-projection of the support of $t$), $2^{r_t}=|\tau_t(P_t)|$, and $\Psi=\sum_\lambda\psi_\lambda U|\lambda\rangle$. Then:
(a) for every $\lambda$, $\sum_tc_t\kappa_ti^{a_t}\mathbf 1_{P_t\cap\tau_t^{-1}(\lambda)}=\psi_\lambda W_m$ as functions on $\mathbb F_2^C$;
(b) for every $x\in\mathbb F_2^C$ with $|x|\ne1$ and every $\lambda$, the set $\{t\in T:\ x\in P_t,\ \tau_t(x)=\lambda\}$ is empty or has at least two elements;
(c) $\sum_{t\in T}2^{r_t}\ge\lceil m/2\rceil\,\chi(\Psi)$.

## Description

S38643 with the hypothesis $c_t\ne0$ added. Without it, (b) is false. For example, $m=3$, $\Psi=|0\rangle$, $U=I$, $T=\{(|e_1\rangle+|e_2\rangle)|0\rangle,\ |e_3\rangle|0\rangle,\ |111\rangle|1\rangle\}$ with $c=(1,1,0)$ has the singleton fibre $\{|111\rangle|1\rangle\}$ at $x=111$, $\lambda=1$. Parts (a) and (c) hold with or without zero coefficients.

Proof.
- The single-frame hypothesis makes $\tau_t$ affine and $a_t$ a $\mathbb Z_4$-quadratic: the normal-form Clifford of $t$ differs from $U$ by a monomial Clifford (S38330).
- (a): take the inner product of $\sum_tc_t\langle x|_Ct=W_m(x)\Psi$ with $U|\lambda\rangle$. Each piece is a stabilizer function, since a $\mathbb Z_4$-quadratic restricts to the flat $P_t\cap\tau_t^{-1}(\lambda)$.
- (b): a singleton fibre leaves one nonzero summand equal to $\psi_\lambda W_m(x)=0$.
- (c): for $\lambda\in\mathrm{supp}\,\psi$ the nonzero pieces decompose $\psi_\lambda W_m$, so there are at least $\chi(W_m)=\lceil m/2\rceil$ of them ([[S0030]]). Term $t$ contributes to exactly $2^{r_t}$ values of $\lambda$ (its Schmidt rank across $C|R$). And $\chi(\Psi)\le|\mathrm{supp}\,\psi|$.

At a stall, the mean Schmidt rank across $C|R$ exceeds $\frac m{2(1+\delta)}$.

Applied to the kill-count families $t_\pi$ of S38253 (single frame, $U=I$): for a uniformly random multiset $\Pi\subseteq GL_m(\mathbb F_2)$ with $4\le|\Pi|\le2^{m/4}$, w.h.p. every non-unit point has a singleton fibre. So such families satisfy none of the vanishing identities. (Not all fibres are singletons: about $|\Pi|^2/4$ collisions are expected.)

## Evidence

`attacks/round59-bk-star/08-referee-02.md` §1.4; `attacks/round59-bk-star/02-entangled-regime.md` §1.4 (Proposition 4).

## History

- 2026-11-23 created in round 59 by referee 08 of line 02; supersedes S38643 (Statement (b) false when some $c_t=0$).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
