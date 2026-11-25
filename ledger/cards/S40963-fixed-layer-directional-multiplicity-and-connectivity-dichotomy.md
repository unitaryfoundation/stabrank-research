---
id: S40963
aliases: [S40963]
kind: theorem
title: fixed-layer directional multiplicity and connectivity dichotomy - non-NORM-BASED (mg)^(2/3) and (mg)^(1/(2-alpha)) gluing continuously at alpha = 1/2 to NORM-BASED (m^2 g)^(2/(5-alpha)) via Kruskal
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S35821, S36660, S36780, S37384, S37385, S37700, S3796, S40721, S40723, S40727, S40962]
assumes: []
concludes: []
related: [S0319, S37820, S37940, S40726, S40803, S40841]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md]
referees: []
superseded_by: S41043
tags: [W-state, Dicke, second-layer, third-layer, directional, Kruskal, connectivity, lower-bound, NORM-BASED, round62]
lean:
statement_sha: ce333e29c5fda576
---

## Statement

Let $\Phi \ne 0$ be a vector on a finite qubit set $R$ with $g = \chi(\Phi) \ge 1$, $A$ a disjoint block of $m$ qubits, and $K = \chi(W_m \otimes \Phi)$. Use $D_A^{(0),\mathrm{avg}}(T), \bar\kappa_A^{(0),\mathrm{avg}}(T; M), \bar T_A^{(0)}(L_0)$ from [[S40962]] and $D_A^*(T)$ from [[S40727]].
- (a) *(Purely algebraic / non-NORM-BASED fixed-layer rigidity and $m^{4/3}$ bounds.)* For every integer $m \ge 8$:
  1. if $K \le \frac{m g}{24}$, then at some stage $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ satisfies $\bar\kappa_A^{(0),\mathrm{avg}}(T; M_a) \ge \frac{m g}{768 K}$, where $M_a := \lfloor (\lceil \frac{a g}{2 |T|} \rceil - 3)/2 \rfloor \ge \frac{m g}{32 K} \ge 1$;
  2. *(directional multiplicity)* if for some $\alpha \in [0, 1]$ and $C_D \ge 1$, every $a \in [\lceil m/2 \rceil, m]$ admits an optimal decomposition $T$ of $W_a \otimes \Phi$ with $D_A^{(0),\mathrm{avg}}(T) \le C_D |T|^{1 - \alpha}$, then
     $$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\,\frac{m g}{24},\ \left(\frac{m g}{768\, C_D}\right)^{\frac{1}{2 - \alpha}}\,\right\};$$
     in particular, at layer 2 ($\Phi = W_m$) with $\alpha = \frac{1}{2}$ (calibrated on both pair products and [[S0319]]), $\gamma(m, m) = \Omega(m^{4/3})$ and $\chi(D^n_2) = \Omega(n^{4/3})$ with zero subexponential loss;
  3. *(bounded-distance connectivity)* if for some integer $\rho \ge 1$ and real $\kappa_* \ge 1$, every $a \in [\lceil m/2 \rceil, m]$ admits an optimal decomposition $T$ of $W_a \otimes \Phi$ with $\mathbb E_{L_0}[\kappa_\rho(\bar T_A^{(0)}(L_0))] \le \kappa_*$, then
     $$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\,\frac{m g}{24},\ \frac{m g}{1536\,\kappa_*},\ (49152\,\rho)^{-1/3}\,(m g)^{2/3}\,\right\};$$
     in particular, at layer 2 with $\rho = O(1)$ and $\kappa_* = O(m^{2/3})$, $\gamma(m, m) = \Omega(m^{4/3})$ and $\chi(D^n_2) = \Omega(n^{4/3})$.
- (b) *(NORM-BASED Weighted Directional Kruskal pinning and continuous glue at $\alpha = \frac{1}{2}$.)* There exist absolute constants $C_0, C, C' > 0$ such that for every integer $m \ge 1$ and every nonzero $\Phi$ ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$):
  1. if $K \le (m g)^{2/3} 2^{-C_0\sqrt{\log_2(2 m g)}}$, then for at least $\lceil \frac{1}{2}\lfloor m/4 \rfloor \rceil \ge 1$ stages $a_i = m - 2i$ ($0 \le i < \lfloor m/4 \rfloor$), every optimal decomposition $T$ of $W_{a_i} \otimes \Phi$ satisfies
     $$D_A^*(T) \ \ge \ \frac{m^4 g^2}{K^4}\, 2^{-C\sqrt{\log_2(2 m g)}}$$
     (at layer 2 and $K \le m^{6/5 + \epsilon}$, forcing $D_A^*(T) \ge m^{6/5 - 4\epsilon - o(1)}$ at half of all stages);
  2. if $\alpha \in [0, 1]$ and every $a \in [\lceil m/2 \rceil, m]$ admits an optimal decomposition $T_a$ of $W_a \otimes \Phi$ with $D_A^*(T_a) \le |T_a|^{1 - \alpha}$, then
     $$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\,(m g)^{2/3},\ (m^2 g)^{\frac{2}{5 - \alpha}}\,\right\}\, 2^{-C'\sqrt{\log_2(2 m g)}}.$$
     In particular, at layer 2 this yields $\gamma(m, m) \ge m^{\frac{6}{5 - \alpha} - o(1)}$ for $\alpha \in [0, \frac{1}{2}]$ (gluing continuously at $\alpha = \frac{1}{2}$, exponent $\frac{4}{3}$, to part (a.2)'s non-NORM-BASED exponent $\frac{2}{2 - \alpha}$ for $\alpha \in [\frac{1}{2}, 1]$), and at layer 3 yields $\chi(D^n_3) \ge n^{\frac{32}{5(5 - \alpha)} - o(1)}$ from layer-3 multiplicity alone (reaching $n^{64/45 - o(1)} > n^{4/3}$ at $\alpha = \frac{1}{2}$, and $n^{40/27 - o(1)}$ when both layers 2 and 3 have $\alpha = \frac{1}{2}$).

## Description

Extends the directional-diversity machinery of [[S40727]] and [[S40962]] from the $W$-tower stall regime ($K < 2 g$) to the fixed-layer non-stall regime ($K \gg g$) of $W_m \otimes \Phi$ (layers 2, 3, and general $k$). In part (a) (completely non-NORM-BASED), slice service forces the high-incidence subset $T_{\mathrm{high}} = \{w : s_w^A \ge a_i g / (2 K_i)\}$ to have $|T_{\mathrm{high}}| \ge g / 2$ and $\pi_w^A \ge 2 M_i + 2$ with $M_i \ge m g / (32 K)$, so [[S40962]](d.1) + R5 telescopes over $\lfloor m/4 \rfloor$ stages to $K \cdot \max_i \bar\kappa_A^{(0),\mathrm{avg}}(T_i; M_i) \ge m g / 768$. In part (b) (NORM-BASED), at small-drop stages $G_i \le 16 K/m$, [[S37384]] caps every term at $s_w^A \le \pi_w^A + 1 \le K^{3/2} m^{-1} 2^{O(\sqrt{\log})}$, boosting $|T_{\mathrm{high}}| \ge m^2 g K^{-3/2} 2^{-O(\sqrt{\log})}$; Weighted Directional Kruskal ([[S40723]](b)) then forces $D_A^*(T) \ge m^4 g^2 K^{-4} 2^{-O(\sqrt{\log})}$ up to $(m g)^{2/3}$. At layer 2, the NORM-BASED exponent $\frac{6}{5 - \alpha}$ ($\alpha \in [0, 1/2]$) and the non-NORM-BASED exponent $\frac{2}{2 - \alpha}$ ($\alpha \in [1/2, 1]$) meet seamlessly at $\alpha = \frac{1}{2}$ (exponent $\frac{4}{3}$), the exact directional-multiplicity scale of [[S0319]] and pair products under $D_A^{(0),\mathrm{avg}}$. Part (a) is non-NORM-BASED; part (b) is NORM-BASED via [[S37384]] and [[S40723]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.4 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 (wave 3) by line 15.
