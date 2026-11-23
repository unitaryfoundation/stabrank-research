---
id: S38018
aliases: [S38018]
kind: theorem
title: height lemma - if chi(W_m^(x)J(m)) >= m^(2+eps) for all large m with J(m) <= m^eta, eta < eps/2, then the goal S0023 holds; the layer may grow
status: refereed
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0629, S37820]
assumes: []
concludes: []
related: [S0023, S0622, S0623, S0630, S38019, S38020, S38010]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, Dicke, tower, transfer, general-k, layer-induction]
lean:
statement_sha: b09ae3dc8dc4f382
---

## Statement

Let $\epsilon>0$, $0\le\eta<\frac\epsilon2$, and let $J:\mathbb N\to\mathbb N$ satisfy $1\le J(m)\le m^\eta$ and $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for all large $m$. Then [[S0023]] holds.

## Description

Proof. Put $\epsilon'=\frac12\big(\frac{2+\epsilon}{1+\eta}-2\big)>0$. For large $n$ let $m=\lfloor n^{1/(1+\eta)}\rfloor$ and $k=J(m)$, so $km\le m^{1+\eta}\le n$ and $k\le n$. Restricting $n-km$ qubits to $|0\rangle$ maps $D^n_k$ to $D^{km}_k$, and $\prod_{b=1}^k\frac12(I-Z^{A_b})$ over $k$ blocks of $m$ qubits maps $D^{km}_k$ onto $W_m^{\otimes k}$ (odd weight in each of $k$ blocks at total weight $k$ means weight one in each; valid for every $k$, as in [[S37663]]); both maps send stabilizer states to stabilizer states or $0$. So $\chi(D^n_k)\ge\chi(W_m^{\otimes k})\ge m^{2+\epsilon}\ge(n^{1/(1+\eta)}-1)^{2+\epsilon}\ge(4n)^{2+\epsilon'}$ for all large $n$. If [[S0023]] failed, [[S0629]] at $\epsilon'$ would give infinitely many $n$ with $\chi(D^n_k)<(4n)^{2+\epsilon'}$ for every $k\le n$, a contradiction.

Meaning. The layer induction does not need a fixed layer to reach the goal: superquadratic rank of the $W$ tower at height $m^{o(1)}$ (for instance $O(\log m)$) suffices, because [[S0629]] makes all layers cheap simultaneously when the goal fails. It does not give [[S0622]] (the layer grows). Uses only the refereed [[S0629]] and the block transfer; novelty against round-29 cards [[S0630]] and successors not checked (no Grep).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.3 (Lemma H).

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
