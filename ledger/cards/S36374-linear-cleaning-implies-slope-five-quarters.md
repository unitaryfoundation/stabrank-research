---
id: S36374
aliases: [S36374]
kind: theorem
title: reduction - linear cleaning of top terms (S36373) implies gamma(a,b) >= a + b + min(a,b)/2 - O(sqrt(m log m)), hence chi(D^n_2) >= 5n/4 - o(n) (S36375)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S0301, S0320, S35821, S36170, S36240]
assumes: [S36373]
concludes: [S36375]
related: [S36171, S36173, S36371, S36372, S36095]
proofs: [attacks/round54-second-layer/18-rate-one-adversary.md]
referees: [attacks/round54-second-layer/20-referee-18.md]
superseded_by:
tags: [reduction, W-state, product, move, rate, second-layer]
lean:
statement_sha: 8e4275a564e05960
---

## Statement

If S36373 holds with constants $\kappa>25$ and $p_0$, then for every $m$ and all integers $1\le a,b\le m$ with $\min(a,b)>E_3:=\max\big(5(D_1(\frac52m)+1),\,10p_0+6,\,\frac{6\kappa}{\kappa-25}+1\big)$, where $D_1(K)=2+12\sqrt{16K\log_2(32K)}$,
$$\gamma(a,b)\ \ge\ a+b+\tfrac12\min(a,b)-\tfrac52E_3-8 .$$
Consequently $\liminf\gamma(m,m)/m\ge\frac52$ and $\liminf\chi(D^n_2)/n\ge\frac54$ (S36375).

## Description

Minimal-counterexample induction with potential $\Phi=a+b+\frac12\min(a,b)-C$ and a fresh optimal decomposition at each cell ($K<\Phi\le\frac52\max$). Unbalanced cells ($a\ge b+2$): block reach plus [[S36170]] give a partner in the larger block (the existence step needs $b\ge5(D_1(\frac52a)+1)$), and the rate-one move [[S35821]] lowers $a+b$ by $2$ without changing $\min$. Balanced cells ($|a-b|\le1$): block reach gives a top term with block projection $p\ge(a-6)/10$; S36373 applied to it and its cleaners (all terms meeting its faces in that block, which have dimension $\le d_t$ and cancel it there because $W_a\otimes W_b$ vanishes) gives either $K>\frac52a$ or a Pauli with two ones in the block fixing three terms, i.e. a rate-$\frac32$ group move ([[S36172]]) in either block, and $\Phi$ drops by at most $3$ in all four cases. Bookkeeping point: rate above one is needed only at near-balanced cells and the move may lie in either block, which is why a block-undirected statement such as [[S36371]] can feed the induction; S36173(a) is passed only through these rate-$\frac32$ moves. Transfer to $D^n_2$ by [[S0320]].

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Section 1.4 (Proposition 4, bookkeeping remark, restatement check).

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
