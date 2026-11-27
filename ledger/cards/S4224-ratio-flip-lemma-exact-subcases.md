---
id: S4224
aliases: [S4224]
kind: lemma
title: ratio flip, second correction: a flip deficit is absorbed by the target or by third pieces of valuation m+1 to m+delta; a single third piece has valuation exactly m+delta when v(t) > m+delta, and v(t) when v(t) < m+delta
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0100]
assumes: []
concludes: []
related: [S0441, S0145, S0055, S0146, S0144]
proofs: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N96.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, 2-adic, exchange]
lean:
statement_sha: 3497ef96b5b86ebf
---

## Statement

In an exact decomposition $t=\sum_jb_js_j$, $s_j=\tau_j\mathbf 1_{A_j}$, $b_j\in\mathbb Q(i)$, $v=v_{1+i}$, let $l\ne l'$ and let $X_{ll'}$ be the set of points $x$ where $l,l'$ are the only pieces attaining $m(x)=\min\{v(b_j):x\in A_j\}$ and $m(x)<v(t(x))$. Put $\rho(x)=\overline{\tau_l(x)}\tau_{l'}(x)$, $c=b_{l'}/b_l$, $r(x)=\sum_{j\ne l,l'}b_j\tau_j(x)$ and $\delta(x)=v(t(x)-r(x))-m(x)$. Then $\delta(x)>0$ and $v(1+c\rho(x))=\delta(x)$ on $X_{ll'}$. If $\delta(x_0)\ge3$ at some $x_0\in X_{ll'}$, then every $x\in X_{ll'}$ with $\rho(x)\ne\rho(x_0)$ has $\delta(x)=v(1-\rho(x)/\rho(x_0))\in\{1,2\}$, and either $v(t(x))=m(x)+\delta(x)$ or some piece $j\ne l,l'$ through $x$ has $m(x)<v(b_j)\le m(x)+\delta(x)$. Suppose moreover that at most one piece other than $l,l'$ contains $x$. If $v(t(x))>m(x)+\delta(x)$, that piece exists and has valuation exactly $m(x)+\delta(x)$. If $v(t(x))<m(x)+\delta(x)$, then $\delta(x)=2$, and that piece exists and has valuation $v(t(x))=m(x)+1$. Without the restriction to at most one piece, "exactly" can fail.

## Description

Corrected form of [[S0441]], itself the successor of [[S0145]]. The mechanism is that of the deep chain ([[S0055]]): two elements of $\mu_4$ congruent modulo $\varpi^3$ are equal, so a pair cancelling to order $\ge3$ at one point cancels only to order $1$ or $2$ where its phase ratio differs.

What was wrong. S0441 said a single third piece has valuation exactly $m(x)+\delta(x)$ whenever $v(t(x))\ne m(x)+\delta(x)$. The subcase $v(t(x))=v(r(x))=m(x)+1$, $\delta(x)=2$ is allowed, because two elements of equal valuation always differ at a higher valuation. In `attacks/round36-referee/referee-N96.md`: on $\mathbb F_2$, $t=\mathbf 1-(-1)^x+\varpi\delta_1$ has $\delta(1)=2$, $v(t(1))=1$, and the third piece has valuation $1$, not $2$. What changed: that sentence is split by the sign of $v(t(x))-m(x)-\delta(x)$. The other clauses are S0441's. "Under multiplicity $\le3$ exactly holds", in S0441's Description, is false without $v(t(x))>m(x)+\delta(x)$; [[S0442]](3) has $v(t)\ge0>m+\delta$, so it is in the true subcase.

Proof. On $X_{ll'}$, $b_l\tau_l(x)(1+c\rho(x))=t(x)-r(x)$, and all terms of $r(x)$ have $v(b_j)>m(x)$, so $v(1+c\rho(x))=\delta(x)$, and $\delta(x)>0$ since $v(t(x)-r(x))\ge\min(v(t(x)),v(r(x)))>m(x)$. With $\zeta=\rho(x)/\rho(x_0)\in\{-1,\pm i\}$, $\tau_j$ being $\mu_4$-valued ([[S0100]]): $1+c\rho(x)=(1-\zeta)+\zeta(1+c\rho(x_0))$, where $v(1-\zeta)\in\{1,2\}<3\le\delta(x_0)$, so $\delta(x)=v(1-\zeta)$. If $v(t(x))\ne m(x)+\delta(x)$, then $v(r(x))\le m(x)+\delta(x)$, so $r(x)\ne0$ and some third piece has valuation in the stated range. With one third piece, $v(b_j)=v(r(x))$. If $v(t(x))>m(x)+\delta(x)$ then $v(r(x))=m(x)+\delta(x)$. If $v(t(x))<m(x)+\delta(x)$ then $v(r(x))=v(t(x))$, and $m(x)<v(t(x))<m(x)+\delta(x)$ with $\delta(x)\le2$ forces $\delta(x)=2$, $v(t(x))=m(x)+1$.

The referee's example scales to integral targets with a deep pair: $b=(\varpi^{-1},-\varpi^{-1},1)$ gives $t(1)=2-i$, $m=-1$, $\delta=2$, $v(t(1))=0$, third piece at $0\ne1$; on $\mathbb F_2^2$ the family $\mathbf 1,(-1)^{x_1},\delta_{(1,0)}$ gives the same failure with independent pieces.

## Evidence

- `attacks/round26-towers/05-referee-r25-03.md` section 8. Its "exactly" for one third piece is the false claim; read it with this card.
- `attacks/round36-referee/referee-N96.md`: "Clauses that stand" and the S0441 note.
- `scripts/r26_05_counterexamples.py` Parts B and B2: the last sentence of the Statement.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0441 (`attacks/round36-referee/Y6-report.md`). `uses` as N96 asks: gains S0100, loses S0144.
- 2026-10-31 Created as the corrected form of S0441: the single-third-piece sentence is split by the sign of $v(t)-m-\delta$; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Each clause re-derived. Subcase split by the sign of $v(t)-m-\delta$ is exact; integer valuations force $\delta=2$. Last sentence checked by hand on Part B: $v(t)=\infty$, third pieces at $m+1$ only. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
