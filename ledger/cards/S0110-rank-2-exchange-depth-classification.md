---
id: S0110
aliases: [S0110]
kind: proposition
title: rank 2: exchange depth <= 2; depth 2 iff same flat and real ratio (-1)^q with q, q+1 neither affine nor a product of two affine functions (then rigid)
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0120]
related: [S0105, S0109, S4181]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S4181
tags: [exact, 2-adic, exchange, rank-2, ground-truth]
statement_sha: 32932c1a2b1861b5
---

## Statement

Let $V=\mathrm{span}(\tau_1\mathbf 1_{A_1},\tau_2\mathbf 1_{A_2})$ be spanned by two independent stabilizer states, $B$ the pair. (i) If $A_1\ne A_2$ then $L_B=L_V$ and every integral vector has depth $0$. (ii) If $A_1=A_2$ and the ratio $\bar\tau_1\tau_2=i^{\lambda}(-1)^q$ has $\lambda\ne0$, then $L_V/L_B\cong R/\varpi$, presented depths are $\le1$, and $e^{\min}(V,\cdot)\equiv0$ iff some stabilizer state of $V$ lies outside $L_B$ (true for $q=0$; false for $i^{x_1}(-1)^{x_2}$ on $\mathbb F_2^2$, which is rigid). (iii) If $A_1=A_2$ and the ratio is $\pm(-1)^q$ with $q$ non-affine, then $L_V/L_B\cong R/\varpi^2$, $\Sigma(V)=B\cup\{\tau_1\mathbf 1_{\{q=c\}}:\{q=c\}\text{ a flat}\}$, a level set is a flat iff $q+c$ is a product of two affine functions, and so $e^{\min}(V,\tau_1\mathbf 1_{\{q=1\}})=2$ with $V$ rigid unless $q$ or $q+1$ is such a product, in which case $L_S=L_V$. In all cases $e^{\min}(V,t)\le2$.

## Description

Complete lattice picture at $M=2$, the ground truth for route 05 and the mechanism behind the mod-4 sieve ([[S0109]]). Also shows $e^{\min}(t)<e^{\min}(V,t)$ for a rank-attaining rigid $V$ already at $M=2$ ([[S0105]]).

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 5.1, Cor 5.2.

Referee fixes (08, §9), none changing the title claim:
- F1 (missing case): $A_1=A_2$ with ratio $\pm(-1)^\ell$, $\ell$ affine non-constant, is not covered by (i)--(iii); there $L_V=Rs_1\oplus R\tau_1\mathbf 1_{\{\ell=1\}}$ and $\tau_1\mathbf 1_{\{\ell=1\}}$ is a hyperplane stabilizer state, so $L_S=L_V$ and $e^{\min}\equiv0$.
- F2 (erratum in (iii)): "$\{q=c\}$ is a flat iff $q+c$ is a product of two affine functions" should read "iff $\mathbf 1_{\{q=c\}}=q+c+1$ is a product of two affine functions" (example $q=x_1x_2$: $\{q=1\}=\{11\}$ is a flat, $\mathbf 1_{\{11\}}=q$). The conclusion "rigid unless $q$ or $q+1$ is such a product" is unaffected since it ranges over both $c$.
- F3 (proof of (iii), third rays with full support): from $|a+b|=|a-b|$ one gets $a=irb$, $r\in\mathbb R^\times$; the step to $r=\pm1$ needs that the entries of a stabilizer state lie in $\mu_4$ up to a global scalar, so $(ir-1)/(ir+1)\in\mu_4$.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N35.md`, under this card.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §9): Correct after fixes F1--F3 recorded in Evidence (a missing trivial case, a complement typo in a parenthetical clause, a skipped $\mu_4$ step). Status set to refereed.
- 2026-10-07 note from the round 28 referee of round 25 route 04 (`attacks/round28-amax/05-referee-r25-04.md`): the gloss in (iii) "a level set $\{q=c\}$ is a flat iff $q+c$ is a product of two affine functions" is off by one; the correct condition is that $q+c+1$ is such a product (counterexample $q=x_1x_2$). The conclusions of (iii) are symmetric in $c$ and unaffected; S0167 had the same gloss and was deprecated in favour of S0481. Statement unchanged.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Wrong. Clause "$\{q=c\}$ flat iff $q+c$ is a product" is false: $q=x_1x_2$ on $\mathbb F_2^2$ fails both ways; the indicator is $q+c+1$. Clause (ii) also fails at constant $\lambda=1$. |
- 2026-10-30 Refuted: the $q+c$ rule and clause (ii) at constant $\lambda$ fail (attacks/round36-referee/referee-N35.md Section 4); corrected in S4181, with S0120 added to uses per N35, see attacks/round36-referee/Y2-report.md.
