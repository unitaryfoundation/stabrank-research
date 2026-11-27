---
id: S38470
aliases: [S38470]
kind: theorem
title: additive product descent - chi(Psi tensor W_m) >= chi(Psi) + floor(m/4)(k+1) for every nonzero Psi, k as in S37700 (the additive form of its proof, case k = 0 patched); at a stagnating step the increment is at least m^2/(32 D)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S37700, S37384, S35821, S36660]
assumes: []
concludes: []
related: [S38296, S38471, S38294, S38299, S38190]
proofs: [attacks/round58-tower-growth/07-referee-02.md]
referees: []
superseded_by:
tags: [W-state, product, product-descent, increment-law, tower, NORM-BASED]
lean:
statement_sha: cb5b0533b27c9adb
---

## Statement

Let $\Psi\ne0$ be a vector on a finite set $R$ of qubits, $m\ge8$, $W_m$ the W state on a disjoint block $C$ of $m$ qubits, $g=\chi(\Psi)$, $K=\chi(\Psi\otimes W_m)$, $\Lambda$ the function of [[S36660]], $H^*_k=\lfloor\Lambda(K)+\log_2k\rfloor+1$, $\pi=\frac{mg}{2K}-1$, and $k\ge0$ the largest integer with $2kH^*_k(2+\ln k)+k+1\le\pi$ ($k=0$ if there is none). Then
$$K\ \ge\ g+\lfloor m/4\rfloor\,(k+1).$$
Moreover $k+1\ge\pi/D$ with $D=2(\Lambda(K)+\log_2(2m)+1)(2+\ln(2m))+2$; in particular, if $m\ge16$ and $K<2g$, then $K-g\ge m^2/(32D)$.

## Description

The card [[S37700]] states only $K\ge\lfloor m/4\rfloor(k+1)$; its proof (descent over $c=m,m-2,\dots>m/2$ with block reach, cheap clusters [[S37384]] and the R5 move, Lemma D0 of `attacks/round57-layer-three/02-increment-law.md`) telescopes to $K\ge\lfloor m/4\rfloor(k+1)+\chi(\Psi\otimes W_c)$, $c=m-2\lfloor m/4\rfloor\ge m/2$, and $\chi(\Psi\otimes W_c)\ge g$ (contract the $W_c$ block with $\langle e_1|$). This is the additive form, for $k\ge1$.

For $k=0$ the proof of S37700 argues differently ($K\ge\chi(W_m)$) and does not give the additive form. Patch: at each stage (current block $C'\subseteq C$ of size $c_i>\frac m2$, optimal decomposition $T_i$ of $\Psi\otimes W_{c_i}$), either some $u\in T_i$ has $v\in V_u$ with $|v\cap C'|\ge2$, and the stabilizer of $u$ with $X$-part $v$ is a Hermitian Pauli fixing $u$, so the R5 move removes at least one term; or every $\pi_{C'}(V_u)$ has only vectors of weight $\le1$, hence dimension $\le1$, every term serves at most one slice, and block reach gives $K\ge\chi(\Psi\otimes W_{c_i})\ge c_ig>\frac{mg}2\ge g+\frac m4$. When $\pi\ge2$ the first case holds at the slice-service term.

Asymptotic part: the bookkeeping of S37700 ($k=0$ forces $\pi<4H^*_1+2\le D$; otherwise maximality of $k$ and $k+1\le m$). If $K<2g$ then $\pi>\frac m4-1$ and $\lfloor\frac m4\rfloor(\frac m4-1)\ge\frac{m^2}{32}$ for $m\ge12$. Since $D=K^{1/2}2^{O(\sqrt{\log(mK)})}$, a stagnating step ($K<2g$) still adds $m^2K^{-1/2-o(1)}$ terms; summing over added blocks is [[S38296]], and the per-step form is the known part of the polynomial-gain law [[S38299]]. It is relation (P5) of the profile barrier [[S38471]]. NORM-BASED through S37384 (Lemma Q, [[S2303]](2)). Vacuous at computable sizes.

## Evidence

`attacks/round58-tower-growth/07-referee-02.md`, §1.1(a)-(c); source proof `attacks/round57-layer-three/02-increment-law.md`, §1.1.

## History

- 2026-11-23 created in round 58 by the referee of line 02 (file 07), from the additive form claimed in `02-tower-across-heights.md` §1.4 (P5) and §1.6, with the case $k=0$ patched.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
