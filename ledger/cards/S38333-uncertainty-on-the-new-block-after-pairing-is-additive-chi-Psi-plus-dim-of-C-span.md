---
id: S38333
aliases: [S38333]
kind: proposition
title: uncertainty on the new block after pairing is additive - sum_t 2^(c_t(b)) >= s_0(m) = Omega(m^2/log m) for every stabilizer pairing b; product decompositions have K >= chi(Psi) + dim span(C-factors) - 1
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S2303, S38330]
assumes: []
concludes: []
related: [S38332, S38334]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [uncertainty, sinha-lovitz, W-state, W-tower, product, NORM-BASED]
lean:
statement_sha: d33a883581abb40f
---

## Statement

Let $\Psi\ne0$ on $R$, $C$ a disjoint block of $m$ qubits, $\sum_{t\in T}c_tt=W_m\otimes\Psi$ with stabilizer states $t$, $K=|T|$, and $s_0(m)$ the least integer $s\ge1$ with $12\sqrt{s\log_2(2s)}\ge m-\log_2m$ (so $s_0(m)\ge\frac{(m-\log_2m)^2}{144\log_2(2m^2)}$). (a) For every stabilizer state $b$ on $R$ with $\langle b|\Psi\rangle\ne0$, $\sum_{t:\langle b|_Rt\ne0}2^{c_t(b)}\ge s_0(m)$, where $c_t(b)$ is the codimension in $\mathbb F_2^C$ of the support of $\langle b|_Rt$. (b) If every $t=s_t\otimes\psi_t$ is a product across $C|R$, then $K\ge\chi(\Psi)+d-1$ with $d=\dim\mathrm{span}\{s_t\}\ge\lceil m/2\rceil$; if moreover every $s_t$ has full support, $d\ge s_0(m)$.

## Description

The brief's Sinha-Lovitz step on the new block, done in general. (a) Pair with $\langle b|_R$: by [[S38330]](b) the right side is a combination of $\sum_t2^{c_t(b)}$ full-support $\mathbb Z_4$-quadratic phases equal to $\langle b|\Psi\rangle W_m$, support $m$; apply [[S2303]](2). (b) $\Psi$ lies in $V_R=\mathrm{span}\{\psi_t\}$, which has a basis of $D\ge\chi(\Psi)$ of the $\psi_t$; $f\mapsto(c_tf(\psi_t))_t$ is injective on $V_R^*$ and maps $\Psi^\perp$ into the relations of the $s_t$, so $K-d\ge D-1$; $W_m$ lies in the span of a basis of $d$ of the $s_t$. Reading: the number of distinct $C$-behaviours enters additively, and a single paired identity is a representation of $W_m$ by at most $K$ stabilizer functions on $C$, whose length bounds do not involve $\chi(\Psi)$. Functional-by-functional uncertainty on the new block therefore gives at most additive gains $\Omega(m^2/\log m)$, which is $\ge\delta\chi(\Psi)$ only for $\chi(\Psi)\le s_0(m)/\delta$ and only under full-support hypotheses that stagnation does not supply. Multiplicative gains need multiplicity over many functionals: [[S38332]], which supersedes (b).

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §1.4 (Proposition U).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
