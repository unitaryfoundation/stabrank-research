---
id: S0986
aliases: [S0986]
kind: theorem
title: the division lemma gives an exchange rate - one level of depth per factor P(n) of dimension - and hence polynomial integral rank only at depth O(log/log P)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0741, S0820, S0821]
related: [S0985, S0832, S0828, S0834, S0165, S0663]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [integral-rank, relaxed, division, round29]
statement_sha: 31f55220eb46ac7e
---

## Statement

For $P:\mathbb N\to\mathbb R_{\ge1}$ let $\mathrm{DL}(P)$ be the statement (as in [[S0985]]): for all $n$, $K$, $r_l\in R$ and stabilizer states $s_l$ on $n$ qubits, if $f=\sum_{l\le K}r_ls_l\in\varpi R^{2^n}$ then $\chi_R(f/\varpi)\le P(n)K$; and $\mathrm{wDL}(C)$ the same with the bound $(nK)^C$. (i) $\mathrm{DL}(P)$ holds iff it holds for unit coefficients $r_l=1$, up to $P\mapsto P+1$. (ii) Assume $\mathrm{DL}(P)$. If $V$ is stabilizer-spanned of dimension $M$ and $t\in L_V$ has $e=e^{\min}(V,t)$, then $\chi_R(\varpi^{e-j}t)\le P(n)^jM$ for $0\le j\le e$; equivalently $e^{(P(n)^jM)}(t)\le e-j$ ([[S0741]]). In particular $\chi_R(t)\le P(n)^{e}M$. (iii) Under $\mathrm{wDL}(C)$ instead, $\chi_R(t)\le(nM)^{(e+1)C^{e}}$. (iv) If [[S0834]] has a positive answer with constant $c$, then no bound $\chi_R(f/\varpi)\le\chi_R(f)+Q(n)$ with $Q$ polynomial holds, and $\mathrm{DL}(P)$ forces $P(n)^2\ge cr/2$ on quadric products of half-rank $r$.

## Description

(i): $r_l=\alpha_l+\varpi\beta_l$ with $\alpha_l\in\{0,1\}$ splits $f/\varpi$ into $\varpi^{-1}\sum_{\alpha_l=1}s_l$ plus $K$ states. (ii): iterate from $\varpi^et\in L_S(V)$, an $R$-combination of a lattice-maximal basis ([[S0101]]); translate by [[S0821]](i). So the division lemma converts depth into dimension exponentially: it makes [[S0832]] true on vectors of bounded depth, but for [[S0828]] it removes only $O(\log(nM)/\log P)$ levels at polynomial cost, which S0828's $O(\log)$ allowance already absorbs. Linear lattice depth (sign chains, [[S0663]]) is not touched by division; it is removed by atoms ([[S0983]]). (iv): $\varpi^{2m}\mathbf 1_{Q_1\times\cdots\times Q_m}$ is, up to a unit, $\prod_j(1-(-1)^{q_j})$, a sum of $2^m$ states; $2m$ additive divisions would give $2^m+2mQ(n)$, and $2m$ multiplicative ones give $P^{2m}2^m$. Conversely tensoring ladders gives $\chi_R(\varpi^{2m-2j}\mathbf 1_{\prod Q})\le2^{m-j}(r+1)^j$ and $\chi_R(\varpi^{2m-2j-1}\mathbf 1_{\prod Q})\le2^{m-j-1}(r+1)^{j+1}$. So along this tower the known upper bounds grow by a factor of at most $(r+1)/2$ per division (upper bounds only; DL itself quantifies over all representations). (iii): $K_j=(nK_{j-1})^C$ from $K_0=M$ gives $K_e\le(nM)^{a_e}$ with $a_e=C^e+C+\cdots+C^e\le(e+1)C^e$.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Lemma 1.1, Propositions 1.2, 1.3.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct after fixes by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0986 section). The Statement was corrected before the first build, in two places.
  - DL($P$) and wDL($C$) are now defined in the Statement, so S0985 could move from `uses` to `related`. A theorem that assumes DL as a hypothesis should not show as conditional on the question.
  - (iii)'s bound changed from $(nM)^{C^{e}}$ to $(nM)^{(e+1)C^{e}}$. The old bound fails already at $e=2$: $K_2=n^C(nM)^{C^2}$.

  Old Statement start: "(i) $\mathrm{DL}(P)$ ([[S0985]]) holds iff ..."; old (iii): "Under $\mathrm{wDL}(C)$ instead, $\chi_R(t)\le(nM)^{C^{e}}$." The Description's "$P\le(r+3)/2$" sentence was reworded as upper bounds per division. (i), (ii) and (iv) were checked as stated. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Minor. Route's Prop 1.2(3) bound $(nM)^{C^e}$ is false, but the same iteration gives the sealed weaker bound; (i), (ii), (iv) are as proved. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
