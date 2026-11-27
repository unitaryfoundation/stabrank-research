---
id: S4565
aliases: [S4565]
kind: theorem
title: Span-level peeling - product families with dependent alphabets have peak at most (1 + (beta-1) m)^h with h about a log s
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4460]
assumes: []
concludes: []
related: [S4464, S4453, S4461, S4498]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U06.md]
superseded_by:
tags: [free-list, peak, tower, round40]
lean:
statement_sha: e9ad8ca2e14ff689
---

## Statement

(1) Let $p_1,\dots,p_a$ be functions on a finite probability space $Y$ with $p_1$ unimodular, $\mathcal E$ their span, $V_b$ spaces of functions on a finite probability space $\Omega'$, $U_1=\sum_{b\ge1}V_b$, $U_2=\sum_{b\ge2}V_b$, and $V=\sum_bp_b\otimes V_b$. Then for all $(x',y)$, with $K_0=0$ on the zero space,
$$K_V(x',y)\le K_{U_1}(x')+(K_{\mathcal E}(y)-1)K_{U_2}(x').$$
(2) Let $Y_1,\dots,Y_m$ be independent, $\mathcal P_i$ a list of at most $a$ unimodular functions on $Y_i$ with $\sup K_{\mathrm{span}\mathcal P_i}\le\beta$, no independence assumed, $S\subseteq\prod_i[|\mathcal P_i|]$ with $|S|=s\ge2$, and $\phi_t=\prod_ip_{i,t_i}$. Then $\sup_xK_{\mathrm{span}(\phi_t)}(x)\le(1+(\beta-1)m)^{h}$ with $h=\lceil\log_{a/(a-1)}s\rceil$. For alphabets $(1,p_i)$ of $\mathbb Z_4$-quadratic phases this is $(1+3m)^{\lfloor\log_2s\rfloor}$.

## Description

The peak recursion holds at the level of spans, so it survives the relations that break S4564. On S4461(2) it gives a quasi-polynomial bound where $\lambda_{\min}$ is exponentially small. It keeps a factor $m$, which S4564 removes only under conditioning. On the tower clause (1) is exact at each step: $K=4^m$. On a tree, peeling leaf edges costs $3$ each and recovers $3s-2$. Proof of (1): take an orthonormal basis $e_1=p_1,e_2,\dots$ of $\mathcal E$, expand $g=\sum e_{b'}h_{b'}$ with $h_1\in U_1$, $h_{b'}\in U_2$ for $b'\ge2$, $\|g\|^2=\sum\|h_{b'}\|^2$, and apply Cauchy-Schwarz with $|e_1|=1$. Clause (2) peels each coordinate with its most frequent letter first, so $f(s)\le1+(\beta-1)m\,f(\lfloor(1-\frac1a)s\rfloor)$. The value $\beta\le4$ for $(1,p)$ is S4460(g).

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 4, Lemma 4.5, Theorem 4.6.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U06.md`): Correct. Clause (1) is Cauchy-Schwarz on an orthonormal basis starting at $p_1$. Recursion depth is at most $h$, exactly $\lfloor\log_2s\rfloor$ at $a=2$. $\beta\le4$ is S4460(g) after rescaling $p$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
