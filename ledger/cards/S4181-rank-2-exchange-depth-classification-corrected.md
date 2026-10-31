---
id: S4181
aliases: [S4181]
kind: proposition
title: rank 2 (corrected S0110): depth <= 2 in the pair; distinct flats 0; lambda non-constant R/varpi; constant times (-1)^q with q non-affine R/varpi^2, level set q=c flat iff q+c+1 is a product of two affine functions; affine q gives e_min 0
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S0101, S0120]
assumes: []
concludes: []
related: [S0110, S0105, S0109, S0481]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N35.md]
referees: [attacks/round36-referee/referee-N42.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, ground-truth]
lean:
statement_sha: dab773cfbefa84d6
---

## Statement

Let $V=\mathrm{span}(\tau_1\mathbf 1_{A_1},\tau_2\mathbf 1_{A_2})$ be spanned by two independent stabilizer states and $B$ the pair; if $A_1=A_2=A$, write the ratio on $A$ as $\bar\tau_1\tau_2=i^{\lambda}(-1)^q$ with $\lambda$ affine and $q$ quadratic. Every integral vector of $V$ has depth $\le2$ in $B$, so $e^{\min}(V,t)\le2$ for all $t\in L_V$. Exactly one of the following cases holds. (i) If $A_1\ne A_2$ then $L_B=L_V$ and every integral vector has depth $0$. (ii) If $A_1=A_2$ and $\lambda$ is non-constant on $A$, then $L_V/L_B\cong R/\varpi$, every integral vector has depth $\le1$ in $B$, and $e^{\min}(V,\cdot)\equiv0$ iff some stabilizer state of $V$ lies outside $L_B$ (true for $q=0$; false for $i^{x_1}(-1)^{x_2}$ on $\mathbb F_2^2$, which is rigid). (iii) If $A_1=A_2$ and the ratio is $\gamma(-1)^q$ with $\gamma\in\mu_4$ and $q$ non-affine on $A$, then $L_V/L_B\cong R/\varpi^2$, $\Sigma(V)=B\cup\{\tau_1\mathbf 1_{\{q=c\}}:\{q=c\}\text{ a flat}\}$, and a level set $\{q=c\}$ is a flat iff $q+c+1$ is a product of two affine functions on $A$. If neither $q$ nor $q+1$ is such a product, then $V$ is rigid and $e^{\min}(V,\tau_1\mathbf 1_{\{q=1\}})=a_{\max}(V)=2$; otherwise $L_S(V)=L_V$. (iv) If $A_1=A_2$ and the ratio is $\gamma(-1)^{\ell}$ with $\gamma\in\mu_4$ and $\ell$ affine and non-constant on $A$, then $L_V/L_B\cong R/\varpi^2$ and $L_S(V)=L_V$, so $e^{\min}(V,\cdot)\equiv0$.

## Description

Corrected form of [[S0110]], the complete lattice picture at $M=2$. Two sealed clauses of S0110 were false (`attacks/round36-referee/referee-N35.md` Section 4).

- "$\{q=c\}$ is a flat iff $q+c$ is a product": $q=x_1x_2$ on $\mathbb F_2^2$ fails both ways, since $\{q=1\}$ is a point but $q+1$ has three ones, and $\{q=0\}$ has three points but $q$ is a product. The indicator of $\{q=c\}$ is $q+c+1$. The conclusion quantifies over both $c$, so it never depended on this.
- (ii) at constant $\lambda$: for $\tau_1=1$, $\tau_2=i(-1)^{x_1x_2}$ one has $\lambda\equiv1$, $\mathbf 1_{\{q=0\}}=\frac12(s_1-is_2)$ and $L_V/L_B\cong R/\varpi^2$, not $R/\varpi$.

What changed. (ii) now needs $\lambda$ non-constant. Multiplying $s_2$ by $\gamma^{-1}$ changes neither $L_B$ nor $L_V$ nor $\Sigma(V)$, so a constant ratio factor in $\mu_4$ is harmless and (iii) takes $\gamma\in\mu_4$ instead of $\pm1$. (iv) is the case S0110 omitted (fix F1 of round 25), which [[S0823]] needs; the case list is now exhaustive, since constant $\lambda$ with constant $q$ makes the states dependent. The clause "depth $\le2$ in $B$" makes explicit what [[S0183]] cites.

Proof. (i) A point in exactly one flat forces one coefficient into $R$, and then the other. Same flat: normalise $\bar\tau_1\tau_2(x_0)=1$, with $\lambda(x_0)=0$ in (ii). Then $c_1s_1+c_2s_2$ is integral iff $c_1+c_2\in R$ and $c_2(\rho(x)-1)\in R$ for all $x$, where $\rho=\bar\tau_1\tau_2$ and $\rho-1\in\{0,\pm i-1,-2\}$. In (ii) a value $\pm i$ occurs, so $L_V=L_B+R\varpi^{-1}(s_2-s_1)$. In (iii) and (iv), after rescaling, $\rho=(-1)^q$, $s_2=s_1-2\tau_1\mathbf 1_{\{q=1\}}$, so $L_V=Rs_1\oplus R\tau_1\mathbf 1_{\{q=1\}}$ and $L_B=Rs_1\oplus2R\tau_1\mathbf 1_{\{q=1\}}$. Third rays in (iii): a combination $a+b(-1)^q$, $ab\ne0$, either has support a level set, or has full support with $(a-b)/(a+b)\in\mu_4\setminus\{\pm1\}$, and then it is proportional to $\tau_1i^{\pm q}$, not Clifford for non-affine $q$. A flat $F=\{q=c\}$ has $\mathbf 1_F=q+c+1$ of degree $2$, so it has codimension $2$ and $\mathbf 1_F=\ell_1\ell_2$. In (iv) the states $\tau_1\mathbf 1_{\{\ell=c\}}$ generate $L_V$.

## Evidence

- `attacks/round25-exchange/01-basis-exchange.md` Prop 5.1, Cor 5.2. Its Prop 5.1 repeats the $q+c$ slip and the unqualified $\lambda\ne0$; read it with this card.
- `attacks/round25-exchange/08-referee-01.md` Section 9 (fixes F1, F2, F3).
- `attacks/round36-referee/referee-N35.md` Sections 2 and 4 (clauses that stand, the constant-$\lambda$ counterexample, the repairs).
- [[S0481]] carries the corrected level-set rule for same-flat real pairs, with a machine check (`scripts/r28_05_checks.py` check B).

## History

- 2026-10-30 created in round 36 by agent Y2 as the corrected form of S0110 (`attacks/round36-referee/Y2-report.md`). `uses` gains S0120 (the definition of rigid), as referee N35 asked.
- 2026-10-30 Created as the corrected form of S0110: level-set rule $q+c+1$, clause (ii) for non-constant $\lambda$, case list completed; see attacks/round36-referee/Y2-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N42.md`): Correct. Case split on the $\mathbb F_2$-valued $\lambda$ is exhaustive and exclusive; all four lattice computations, third-ray analysis and rule $q+c+1$ re-derived. Reading note on $\lambda$ below. |
