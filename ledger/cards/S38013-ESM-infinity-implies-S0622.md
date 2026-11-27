---
id: S38013
aliases: [S38013]
kind: theorem
title: ESM-infinity implies S0622 - an absolute move-drop law c_0 r m^(1+eps) at a fixed layer k gives chi(D^n_k) >= n^(2+eps/2) for large n
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941, S37820, S38010]
assumes: [S38012]
concludes: [S0622]
related: [S37943, S37942, S38011, S38014]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, Dicke, reduction, layer-induction, third-layer]
lean:
statement_sha: 9ba03e0eca3ea566
---

## Statement

If [[S38012]] holds with constants $k\ge3$, $\epsilon>0$, $c_0>0$, then $\chi(D^n_k)\ge n^{2+\epsilon/2}$ for all large $n$; in particular [[S0622]] holds.

## Description

Proof. [[S38010]](c) (that is, [[S37941]] at $\Phi=W_m^{\otimes(k-1)}$, $a=m$, $g=c_0m^{1+\epsilon}$) gives $\chi(W_m^{\otimes k})\ge\frac{c_0}4m^{2+\epsilon}$ for $m\ge\max(m_0,8)$. Transfer ([[S37663]]): for $n\ge 2k$ put $m=\lfloor n/k\rfloor\ge n/(2k)$; restricting $n-km$ qubits to $|0\rangle$ maps $D^n_k$ to $D^{km}_k$, and $\prod_{b=1}^k\frac12(I-Z^{A_b})$ over the $k$ blocks keeps the strings of odd weight in every block, which at total weight $k$ is weight exactly one per block, i.e. $W_m^{\otimes k}$; both maps send stabilizer states to stabilizer states or $0$. Hence $\chi(D^n_k)\ge\frac{c_0}4(n/2k)^{2+\epsilon}\ge n^{2+\epsilon/2}$ for large $n$.

The case $k=3$ is [[S37943]] (ESM implies S0622).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.2.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
