---
id: S0763
aliases: [S0763]
kind: lemma
title: the F2 kernel of the supports counts the nonzero invariant factors of L_V/L_B; real bases have all of them >= 2 and real targets even depth
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
related: [S0443, S0110, S0727, S0726]
proofs: [attacks/round29-depth/08-layer-followups.md]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [exact, 2-adic, F2-dependence, exchange]
lean:
statement_sha: 109bd47149b9a593
---

## Statement

Let $B=(s_1,\dots,s_M)$, $s_j=\tau_j\mathbf 1_{A_j}$, be linearly independent stabilizer states spanning $V$, and $K_B=\ker\big(\mathbb F_2^M\to\mathbb F_2^{\mathbb F_2^n},\ e_j\mapsto\mathbf 1_{A_j}\big)$. Then (a) $L_V/L_B$ has exactly $\dim_{\mathbb F_2}K_B$ nonzero invariant factors; (b) if every $\tau_j\in\{\pm1\}$, each nonzero invariant factor is $R/\varpi^a$ with $a\ge2$; (c) if moreover $t\in V$ is real-valued, the coefficients of $t$ in $B$ are rational, so the presented depth of $t$ in $B$ is even.

## Description

(a) The $\varpi$-torsion of $X=L_V/L_B$ consists of the classes of $\varpi^{-1}\sum u_js_j$, integral iff $\sum\bar u_j\mathbf 1_{A_j}=0$ over $\mathbb F_2$ (as $\mu_4\equiv1\bmod\varpi$), so $X[\varpi]\cong K_B$; this is the argument of [[S0443]] without its corank-one hypothesis. (b) For $J\in K_B$, $z_J=\frac12\sum_Js_j$ is integral (an even number of signs at each point) and $\varpi z_J=i\varpi^{-1}\sum_Js_j$, so $X[\varpi]\subseteq\varpi X$, which excludes summands $R/\varpi$. (c) Conjugation. Consequence: in a real span with $L_S(V)=L_B$ a real target has $e^{\min}(V,t)$ even, which is why the value $1$ never occurs in route 06's data (all 18 witnesses are real, and $\dim K_B$ equals the number of nonzero exponents in each; route 08 A.0b). Non-real spans can have factors $R/\varpi$ ([[S0110]](ii)).

## Evidence

Route file section A, Lemma A.1 and Computed A.0b (`uv run --with numpy python scripts/r29_08_real.py`).

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (c)): Correct. Alternative proofs: (a) the number of positive Smith exponents of the support-and-phase matrix over $R$ is $M-\mathrm{rank}_{\mathbb F_2}$ of its reduction mod $\varpi$, which is the support matrix; (b) for real pieces the matrix is integral and its Smith form over $\mathbb Z_{(2)}$ is one over $R$ with $2=-i\varpi^2$, so every exponent is even (stronger than $\ge2$). The lemma concerns the basis-dependent $L_V/L_B$; it describes $L_V/L_S(V)$ only when $L_S(V)=L_B$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
