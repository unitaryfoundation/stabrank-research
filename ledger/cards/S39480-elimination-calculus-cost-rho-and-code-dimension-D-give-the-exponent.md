---
id: S39480
aliases: [S39480]
kind: lemma
title: elimination calculus - a block-elimination recurrence with step factor rho and code bound M gives b_k <= M sum rho^j; cheap steps rho = 1 + kappa r^(-beta) give exponent 1/(2+beta), rich clusters log M <= C r^a L give a/(1+a), and rho >= 2 with exponential codes pins 1/2
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S2301, S4391]
assumes: []
concludes: []
related: [S2300, S2302, S3421, S4394, S39481, S39483, S39487]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [block-elimination, dynamic-programming, exponent, quadratic-uncertainty-principle, round60]
lean:
statement_sha: b3eaaafae5c17af3
---

## Statement

Let $k\ge2$, $1\le r\le k$, $\rho\ge1$, $1\le D\le M$, $b_0=0$, and suppose that for $1\le t\le k$: $b_t\le M$ if $t<r$, and for $t\ge r$ there is $q\in[r,t]$ with $b_t\le\max\{M,\ D+\rho\,b_{t-q}\}$. Then
$$b_k\ \le\ M\sum_{j=0}^{\lfloor k/r\rfloor}\rho^j\ \le\ M\,(\lfloor k/r\rfloor+1)\,\rho^{\lfloor k/r\rfloor}.$$
Put $L=\log_2(2k)$.
(i) If $\rho\le1+\kappa r^{-\beta}$ with $\kappa,\beta>0$ and $\log_2M\le A\,rL$, then $\log_2b_k\le ArL+1.45\,\kappa kr^{-1-\beta}+\log_2(k+1)$; with $r=\lceil(\kappa k/(AL))^{1/(2+\beta)}\rceil$ this is $O_{A,\kappa,\beta}\big(k^{1/(2+\beta)}L^{(1+\beta)/(2+\beta)}\big)$.
(ii) If $\rho\le4$ and $\log_2M\le C\,r^aL$ with $0<a\le1$, then with $r=\lceil(k/L)^{1/(1+a)}\rceil$ (and $k\ge L$), $\log_2b_k\le(C2^a+2)\,k^{a/(1+a)}L^{1/(1+a)}+\log_2(k+1)$.
(iii) If $\rho\ge2$ and $M\ge2^{c(r-1)}$, then $M\sum_{j\le\lfloor k/r\rfloor}\rho^j\ge2^{\sqrt{ck}-c-1}$ for every $r$.

## Description

Bookkeeping for the Sinha-Lovitz recursion $b_t=D+2b_{t-r}$ (S2301) and its deficit form $D+4b$ (S2302, S3421, S4394), with the two levers separated: the factor $\rho$ paid per eliminated cluster and the code bound $M$ (stop code dimension and terminal bound). Proof: induction $b_t\le MS_{\lfloor t/r\rfloor}$ with $S_j=\sum_{i\le j}\rho^i$, using $\lfloor(t-q)/r\rfloor\le\lfloor t/r\rfloor-1$; (i) uses $\log_2(1+x)\le1.45x$; (ii) uses $r^a\le2^a(k/L)^{a/(1+a)}$ and $2k/r\le2k^{a/(1+a)}L^{1/(1+a)}$; (iii) is $\max(c(r-1),\lfloor k/r\rfloor)\ge\sqrt{ck}-c-1$.

Meaning for the quadratic uncertainty principle: an exponent $\gamma<\frac12$ needs a step cost $1+O(r^{-\beta})$ ($\gamma=\frac1{2+\beta}$; $\rho=1+O(1/r)$ gives $\frac13$) or clusters of size $r$ in codes of dimension $2^{O(r^aL)}$ ($\gamma=\frac a{1+a}$). With $\rho\ge2$ and codes exponential in the cluster size, (iii) shows the method stops at $\gamma=\frac12$ whatever the log factors. S4391 treats the case $D=(2t)^{2(q-1)}$ with adaptive $r$ and gets the constants; this card isolates the two exponents. S39481 and S39483 close the $\rho$ lever; S39486 is the open form of the $M$ lever.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.1 (Lemma A).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
