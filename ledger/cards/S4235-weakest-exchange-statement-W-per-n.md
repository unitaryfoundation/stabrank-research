---
id: S4235
aliases: [S4235]
kind: theorem
title: weakest exchange statement (W), per n: one threshold, one rank-attaining decomposition with off-U depth <= (2/5)(T+1-a_N)-3 gives chi(D^n_5) > n^(2+eps); e_min or a_max <= C M^theta, theta < 3/10, give the goal, and give (W) itself for theta < 3/25
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0041, S0100, S0101, S0302, S4180, S4234]
assumes: [S0112]
concludes: [S0045]
related: [S0111, S0045, S0056, S0057, S0112]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round36-referee/referee-N85.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction, successor, round36]
lean:
statement_sha: bad0a382fb4b6661
---

## Statement

Fix $0<\epsilon'<\frac35$. Write $t=\mathbf 1_{\Lambda_5}$, and let (W) at $n$ be: there are $T\le n^{3/5-\epsilon'}$ and a rank-attaining decomposition $(V,B)$ of $t$, with low supports of union $U_B$, whose off-$U_B$ system ([[S4234]]) has a solution of depth $e^*_T(B)\le\frac25(T+1-a_N)-3$.

1. For every $\epsilon<5\epsilon'$ there is $n_0(\epsilon,\epsilon')$ such that (W) at any $n\ge n_0$ implies $\chi(D^n_5)>n^{2+\epsilon}$. So if (W) holds for all large $n$, then $\chi(D^n_5)\ge n^{2+\epsilon}$ for every $\epsilon<5\epsilon'$ and all large $n$, hence $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ by [[S0302]].

2. For every rank-attaining $V\ni t$, every lattice-maximal basis $B$ of $V$ and every $T$: $e^*_T(B)\le e_H(B,T)\le e(B,t)=e^{\min}(V,t)\le a_{\max}(V)$.

3. For $n\ge n_1(\epsilon')$, $e^{\min}(t)\le\frac15n^{3/5-\epsilon'}$ implies (W) at $n$.

4. Let $\theta<\frac3{10}$ and $C>0$, and suppose that for all large $n$ either (a) $e^{\min}(t)\le CM^\theta$ with $M=\chi(D^n_5)$, or (b) $a_{\max}(V)\le CM^\theta$ for some rank-attaining span $V$ of $t$, $M=\dim V$. Then there is $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$. If moreover $0\le\theta<\frac3{25}$ and $\epsilon'<\frac35-5\theta$, then (a) or (b) at all large $n$ implies (W) at all large $n$.

## Description

Corrected form of [[S0111]], which is Overclaimed in `attacks/round36-referee/referee-N85.md`. Prop 10.7b in its weakest form: one threshold, one decomposition, depth measured on the kernel coset of the off-$U$ system.

What was wrong. S0111 sealed $e^{\min}\le CM^\theta$ and $a_{\max}\le CM^\theta$ with $\theta<3/10$ as sufficient for (W). Route Cor 6.3 (S2) proves only "(W) at $n$, or $M\ge n^{2+\epsilon}$": it writes "if $M\ge n^{2+\epsilon}$ there is nothing to prove", true of the goal, not of (W). If $M=n^3$ then $CM^\theta$ can exceed $n^{3/5}$, and (W) needs depth below $\frac25n^{3/5-\epsilon'}$. The route says so itself in Reading (b): unconditional (W) is formally stronger than the goal. No counterexample exists, since all of this concerns the unknown $M$ and $e^{\min}$.

What changed. (W) is stated at one $n$, and clause 1 per $n$, because that dichotomy is what the proof needs. In clause 4 those two forms now imply the goal directly. They imply (W) itself only in the range that follows from $M\le N$. The unproved range is $3/25\le\theta<3/10$. The reduction fields stay: clause 4(a) is [[S0112]], and its conclusion is [[S0045]]. $\epsilon'<\frac35$ is explicit: for $\epsilon'\ge\frac35$, (W) is unsatisfiable at large $n$, as $T\le1$ makes the bound negative. $e_H$, $a_N$ and $M$ are now defined. [[S0043]] is replaced by S0302, and [[S4180]] is added for $e^{\min}(V,t)\le a_{\max}(V)$.

Proof. Clause 1: if $\chi(D^n_5)\le n^{2+\epsilon}$, then S4234(4) at the $(V,B)$ and $T$ of (W), with $0\le\epsilon<5\epsilon'<3$, gives $e^*_T(B)>\frac25(T+1-a_N)-3$ for $n\ge n_0$, a contradiction. $n_0$ does not depend on $T$. The transfer is S0302 with $m=4n-4$ and monotonicity in $m$.

Clause 2 (route Prop 6.1): $e_H\le e$ as fewer coefficients count; restricting $\varpi^et=\sum_Bg_ss$ off $U_B$ kills the low pieces and solves the off-$U_B$ system; $e(B,t)=e^{\min}(V,t)$ is [[S0101]]; the last step is S4180.

Clause 3: take $V$ rank-attaining with $e^{\min}(V,t)=e^{\min}(t)$, $B$ a lattice-maximal basis, $T=\lfloor n^{3/5-\epsilon'}\rfloor$. Then clause 2, and $\frac15n^{3/5-\epsilon'}\le\frac25(T+1-a_N)-3$ for large $n$, as $\epsilon'<\frac35$.

Clause 4: let $\theta_+=\max(\theta,0)$ and choose $\epsilon>0$ and $\epsilon'_0\in(\epsilon/5,\frac35)$ with $(2+\epsilon)\theta_+<\frac35-\epsilon'_0$, possible as $2\theta_+<\frac35$. Under (b), $e^{\min}(t)\le e^{\min}(V,t)\le a_{\max}(V)\le CM^\theta$, which is (a). If $M<n^{2+\epsilon}$ at a large $n$, then $CM^\theta\le\frac15n^{3/5-\epsilon'_0}$, so (W) holds at that $n$ with $\epsilon'_0$ by clause 3, and clause 1 gives $M>n^{2+\epsilon}$, a contradiction. Second sentence: $M\le N\le n^5$ gives $CM^\theta\le Cn^{5\theta}\le\frac15n^{3/5-\epsilon'}$ for large $n$, then clause 3.

The conditional form "if $\chi\le n^{2+\epsilon}$ then (W)" is equivalent to the goal.

## Evidence

- `attacks/round25-exchange/01-basis-exchange.md`, Def 6.0, Prop 6.1, Thm 6.2, Cor 6.3 and Reading (b). Read Cor 6.3 (S2), (S3) with this card.
- `attacks/round36-referee/referee-N85.md`, clauses (a) to (f) and the note on S0111.

## History

- 2026-10-31 created in round 36 by agent Y7 as the corrected form of [[S0111]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 Corrected S0111: (W) per $n$; depth forms give the goal for $\theta<3/10$, and (W) itself only for $\theta<3/25$; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. Clause 1 is S4234(4) by contradiction; clause 2 is S0101 with S4180; clause 3 by $\beta>0$; clause 4 is the per-$n$ dichotomy and needs no statement about (W) above $\theta=3/25$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
