---
id: S4211
aliases: [S4211]
kind: theorem
title: the exchange hypothesis E*: a depth bound f(|W|) for totally deep exchange-stable webs gives e_min(t) <= max(0, f(chi(t))); polynomial f gives the goal, log f gives (n/log n)^5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0302, S4234, S0100, S4235, S0150, S0151, S0152, S4170]
assumes: [S0156]
concludes: [S0112, S0045]
related: [S0155, S0057, S0157, S0045, S0056, S0359, S0381]
proofs: [attacks/round25-exchange/03-compression.md, attacks/round36-referee/referee-N61.md]
referees: [attacks/round36-referee/referee-N112.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction, successor, round36]
lean:
statement_sha: 5f67058cea9ea95c
---

## Statement

Let $f:\mathbb Z_{\ge1}\to\mathbb R$ be nondecreasing and suppose (E$^\ast_f$): every totally deep exchange-stable rank-attaining decomposition $t^\ast=\sum_{l\in W}b_ls_l$ of an integral $t^\ast$ ([[S0150]]) has depth $\le f(|W|)$. Then every integral $t\ne0$ satisfies $e^{\min}(t)\le\max(0,f(\chi(t)))$, and $e^{\min}(t)\le f(\chi(t))$ if $e^{\min}(t)>0$ or $f\ge0$. In particular (E$^\ast_f$) with $f(m)=Cm^\theta$, $C>0$, $0\le\theta<3/10$, implies [[S0112]], and hence, for some $\epsilon>0$ and all large $n$, $\chi(D^n_5)\ge n^{2+\epsilon}$ ([[S0045]]), and $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ ([[S0302]]); with $f(m)=C\log_2m+C'$, $C\ge0$, it implies $\chi(D^n_5)=\Omega((n/\log n)^5)$.

## Description

Successor of [[S0155]], refuted in round 36 (`attacks/round36-referee/referee-N61.md`).

What was wrong. The first sentence of S0155 needed $f\ge0$. With $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$, (E$^\ast_f$) holds by Cramer and Hadamard, yet $e^{\min}(\delta_0)=0>f(1)$. The failure is degenerate, and the round 26 referee had noted the same point.

What changed. The bound is $\max(0,f)$, which is $f$ when $e^{\min}(t)>0$ or $f\ge0$. The domain of $f$ and the exclusion $t\ne0$ are explicit: $\chi(0)=0$ and the log form has no value at $0$. The polynomial form is written with $C>0$, $\theta\ge0$, the case where $f$ is nondecreasing and nonnegative. The citation of deprecated S0043 is replaced by [[S0302]]. The quantifier on $\epsilon$ is explicit. The polynomial and log clauses stand in full, the log clause for every sign of $C'$.

Proof. If $e^{\min}(t)>0$, [[S0152]] gives a totally deep exchange-stable web $W$ with $|W|\le\chi(t)$ and depth $e^{\min}(t)$, so $e^{\min}(t)\le f(|W|)\le f(\chi(t))$. Polynomial clause: choose $\epsilon,\epsilon'$ with $\epsilon'>\epsilon/5$ and $(2+\epsilon)\theta<\frac35-\epsilon'$. If $M\le n^{2+\epsilon}$ and $T=\lfloor n^{3/5-\epsilon'}\rfloor$, route 10 Cor 10.2 gives $y$ with $\nu_T(y)>\frac25(T+1-a_N)-3\ge\frac15T$, while Lemma 10.0(b) gives $\nu_T(y)\le e\le CM^\theta<\frac15T$ for large $n$, a contradiction; so $M>n^{2+\epsilon}$. The transfer to $T$ uses [[S0302]] and monotonicity of $\chi(T^{\otimes m})$. Log clause: if $M\le N$, then $e\le\max(0,5C\log_2n+C')=O(\log n)$ for the depth $e$ of a rank-attaining decomposition with $e=e^{\min}(\mathbf 1_{\Lambda_5})$, and [[S4170]](4) at $T=a_N-1+\lceil\frac52(e+3)\rceil=O(\log n)$ gives $M\ge N/D_5(\lfloor T\rfloor)$.

Quantifiers, as in S0155: one exchange-stable decomposition of $\mathbf 1_{\Lambda_5}$, its single deep sub-web, one threshold. The hypothesis (E$^\ast_f$) has no card of its own; [[S0156]] stands in as `assumes`, as in S0155. S0156 is refuted, so at $f=Cm^\theta$ with $\theta<1$ and at log $f$ the two "in particular" clauses are true implications with a false hypothesis ($A(M)\ge M/2-1$, [[S0664]]). The route to the goal through $e^{\min}(\mathbf 1_{\Lambda_5})$ alone is [[S0112]] with [[S4235]].

`uses`: S0357 of S0155 is not listed, since its hypothesis is not what the log clause supplies; [[S4170]](4) is used directly (N61).

## Evidence

- `attacks/round25-exchange/03-compression.md`, Prop 4.1 and the quantifier discussion.
- `attacks/round36-referee/referee-N61.md`, note on S0155: counterexample, direct checks of both clauses.
- `attacks/round24-k5/10-exact.md`, Lemma 10.0(b), Cor 10.2.

## History

- 2026-10-31 created in round 36 by agent Y5 as the successor of S0155.
- 2026-10-31 Successor of S0155: first sentence with $\max(0,f)$, $t\ne0$; polynomial and log clauses kept; S0357 not listed; attacks/round36-referee/Y5-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N112.md`): Correct. First sentence is S0152. Polynomial clause: S4234(4) at $T=\lfloor n^{3/5-\epsilon'}\rfloor$ against $e\le CM^\theta$; parameters exist. Log clause: S4170(4) with $M\le N$. Transfer at $n=\lfloor m/4\rfloor+1$. |
- 2026-11-27 archived (ledger cleanup): [[S0156]] is refuted, so this reduction no longer bears on an open card.
