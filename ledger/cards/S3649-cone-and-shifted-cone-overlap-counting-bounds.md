---
id: S3649
aliases: [S3649]
kind: proposition
title: Direct counting bounds on the cone and shifted-cone mu-overlaps of a flat family
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2560]
assumes: []
concludes: []
related: [S3300, S3304, S3305, S3182, S3184, S3187, S2721]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round37-referee/referee-R03.md]
superseded_by:
tags: [free-cone, shifted-cone, overlap, dicke-layer]
lean:
statement_sha: b5901f832d00c525
---

## Statement

Let $\{W_l\}_{l\in K}$ be a finite family of non-empty affine flats of $\mathbb F_2^m$, $m\ge k\ge2$, $\mu\ge1$. For $y\in\Lambda_k^m$ put $T(y)=\{l:y\in W_l\}$ and $W_y=\bigcap_{l\in T(y)}W_l$. Let $\mathcal C_\mu$ be the set of $y$ with $|T(y)|\ge\mu$ and $\mathrm{supp}(y)\subseteq C_0(W_y)$, and $\mathcal S_\mu$ the set of $y$ with $|T(y)|\ge\mu$ and $|\mathrm{supp}(y)\setminus C_0(W_y)|=1$. Then
$$\mu\,|\mathcal C_\mu|\le\sum_{l:\,0\in W_l}\binom{s_0(W_l)}k,\qquad |\mathcal S_\mu|\le\sum_{l:\,0\notin W_l}s_1(W_l)\binom{s_0(W_l)}{k-1},$$
where $s_0(W)=|C_0(W)|$ and $s_1(W)=|\{i:e_i\in W\}|$.

## Description

Successor of S3300(3) and of S3304(2), with a direct proof so that it does not rest on S3182, whose Regime III bound referee R18 found false. $\mathcal C_\mu$ and $\mathcal S_\mu$ are Regimes I and II of S3182.

If all $s_0(W_l)\le\alpha m$, all $s_1(W_l)\le S_*$ and $|K|\le M$, then $|\mathcal C_\mu|\le\frac M\mu\alpha^k\binom mk$ and $|\mathcal S_\mu|\le MS_*\binom{\lfloor\alpha m\rfloor}{k-1}$. What was wrong before:
- $\alpha$ was unspecified in S3300(3).
- The bound on Regime II there lacks a factor $\mu$ at $\alpha^k=\mu\delta_0/M$: a point of $\mathcal S_\mu$ may lie in a single origin-avoiding flat of $T(y)$, so the multiplicity claim fails.
- $S_*\le\mu c_*+k$ "by singleton pinning (S3163)" has no source: S3163 contains no such statement. So S3304(2) ("unconditionally bounded") is not proved, and $s_1$ must be a hypothesis, or be paid for: with $\alpha^{k-1}=\delta_0/M$ the trivial $s_1\le m$ gives $|\mathcal S_\mu|\le\delta_0\frac{km}{m-k+1}\binom mk$.

The stopping subcube of a cascade with caps $s_0\le\alpha n_R$ exists trivially, but its dimension depends on the number of steps, which nothing bounds. So this card reaches no rank bound by itself, and "$R\le2$" in S3304(2) stays a hypothesis. It reaches neither S3103 nor the goal.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 5, Proposition 5.3.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Successor of S3300(3) and S3304(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R03.md`): Correct. Both double counts rederived: $\mathcal C_\mu$ forces $0\in W_y$; $\mathcal S_\mu$ forces $0\notin W_y$ and gives an injection $y\mapsto(l,j,z)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
