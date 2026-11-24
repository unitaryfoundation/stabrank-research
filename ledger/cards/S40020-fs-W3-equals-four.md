---
id: S40020
aliases: [S40020]
kind: computation
title: fs(W_3) = 4, so the gain of W_3 over a point is G(3) = 2
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4481, S4485, S39601]
assumes: []
concludes: []
related: [S40021, S0030, S4484, S39600]
proofs: [attacks/round61-gain/04-constructions.md]
referees: []
superseded_by: S39907
tags: [full-support, W-state, gain, exact, small-cases, round61]
lean:
statement_sha: ffdc03a9cbe934b3
---

## Statement

$\mathrm{fs}(W_3)=4$, where $\mathrm{fs}$ counts $\mathbb Z_4$-quadratic phases on $\mathbb F_2^3$. Hence $G(3)=\mathrm{fs}(W_3)/Q(2)=2$ and $\mathrm{fs}(W_3)=2\,\mathrm{ph}_O(W_3|_O)$, with $O$ the odd-weight coset.

## Description

Upper bound: $W_3=\frac14(1+(-1)^{x_1x_2})(1-(-1)^{x_1+x_2+x_3})$, also [[S4481]](3).

Lower bound, by hand (report §1.2). Put $E=\{000,110,101,011\}$ and $Z=E\cup\{111\}$.
- **Lemma Z.** A phase equal to 1 on $Z$ is $\pm1$ at $e_1,e_2,e_3$, with an even number of $-1$.
- **Two terms.** The ratio of the phases would be constant exactly on $Z$, which needs three $-1$.
- **Three terms.** Normalise to $\rho_1+\alpha\rho_2=w_0$ on $Z$, $=w_0+\gamma\omega_i$ at $e_i$.
  - $(\rho_1,\rho_2)$ constant on $E$ would put a unit vector orthogonal to a character of $E$. Excluded mod $(1+i)$.
  - So $\alpha\in\{1,1+i\}$ up to units and swapping.
  - The products $\rho_1\rho_2$ (for $\alpha=1$) and $\rho_1\rho_2^2$ (for $\alpha=1+i$) are constant on $Z$. Lemma Z and a $\mu_4$-orbit enumeration leave one configuration in each case. There $\mathbf 1_{\{e_1,e_2,e_3\}}=x_1+x_2+x_3+x_1x_2x_3$ would have to be $\mathbb F_2$-quadratic. It is cubic.

Meaning. Here $Q(2)=2$ and $\mathrm{ph}(B_2)=2$, so the factor 2 of [[S39601]](b) is attained. $G$ is not monotone: $G(3)=2>G(4)=1$ ([[S4485]]). The value is consistent with [[S4484]] at $k=1$, which measures gain over $Q(3)=4$: that gain is $1\le\chi(W_3)=2$.

## Evidence

`attacks/round61-gain/04-constructions.md` §1.2 (complete case analysis).

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); deprecated in favour of S39907 (referee).
