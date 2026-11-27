---
id: S41043
aliases: [S41043]
kind: theorem
title: fixed-layer directional multiplicity and connectivity dichotomy (corrects S40963) - non-NORM-BASED (mg)^(2/3) and (mg)^(1/(2-alpha)) gluing continuously at alpha = 1/2 to NORM-BASED (m^2 g)^(2/(5-alpha)) via Kruskal
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S0319, S35821, S36660, S36780, S37384, S37385, S37700, S3796, S40721, S40723, S40727, S41042]
assumes: []
concludes: []
related: [S37820, S37940, S40726, S40803, S40841, S40962, S40963]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md, attacks/round62-dicke-beyond-32-25/17-referee-15.md]
referees: []
superseded_by:
tags: [W-state, Dicke, second-layer, third-layer, directional, Kruskal, connectivity, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 2c13e3c725fd36e8
---

## Statement

Let $\Phi \ne 0$ be a vector on a finite qubit set $R$ with $g = \chi(\Phi) \ge 1$, $A$ a disjoint block of $m$ qubits, and $K = \chi(W_m \otimes \Phi)$. Use $D_A^{(0),\mathrm{avg}}(T), \bar\kappa_A^{(0),\mathrm{avg}}(T; M), \bar T_A^{(0)}(L_0)$ from [[S41042]] and $D_A^*(T)$ from [[S40727]].
- (a) *(Purely algebraic / non-NORM-BASED fixed-layer rigidity and $m^{4/3}$ bounds.)* For every integer $m \ge 8$:
  1. if $K \le \frac{m g}{24}$, then at some stage $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ satisfies $\bar\kappa_A^{(0),\mathrm{avg}}(T; M_a) \ge \frac{m g}{768 K}$, where $M_a := \lfloor (\lceil \frac{a g}{2 |T|} \rceil - 3)/2 \rfloor \ge \max(1,\, \frac{m g}{32 K})$;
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
     In particular, at layer 2 this yields $\gamma(m, m) \ge m^{\frac{6}{5 - \alpha} - o(1)}$ for $\alpha \in [0, \frac{1}{2}]$ (gluing continuously at $\alpha = \frac{1}{2}$, exponent $\frac{4}{3}$, to part (a.2)'s non-NORM-BASED exponent $\frac{2}{2 - \alpha}$ for $\alpha \in [\frac{1}{2}, 1]$), and at layer 3 yields $\chi(D^n_3) \ge n^{\frac{32}{5(5 - \alpha)} - o(1)}$ for $\alpha \in [0, \frac{7}{11}]$ from layer-3 multiplicity alone (reaching $n^{64/45 - o(1)} > n^{4/3}$ at $\alpha = \frac{1}{2}$, and $n^{40/27 - o(1)}$ when both layers 2 and 3 have $\alpha = \frac{1}{2}$).

## Description

Corrected replacement for [[S40963]] (`17-referee-15.md` §2.4). All core mathematics of [[S40963]] — both the completely non-NORM-BASED fixed-layer $\Omega(m^{4/3})$ theorems in (a) and the NORM-BASED Weighted Directional Kruskal pinning and continuous $\alpha = 1/2$ glue in (b) — is independently verified. Repairs two Statement precision issues:
1. In (a.1), [[S40963]] wrote $M_a \ge \frac{m g}{32 K} \ge 1$, whose second inequality is literally false whenever $\frac{m g}{32} < K \le \frac{m g}{24}$ (where $\frac{m g}{32 K} \in [\frac{3}{4}, 1)$). Corrected to $M_a \ge \max(1, \frac{m g}{32 K})$, which holds on the entire range $K \le \frac{m g}{24}$ and leaves (a.2)–(a.3) intact.
2. In (b.2), explicitly specifies $\alpha \in [0, \frac{7}{11}]$ on the layer-3 specialization $\chi(D^n_3) \ge n^{\frac{32}{5(5 - \alpha)} - o(1)}$ (for $\alpha > \frac{7}{11}$, the $(m g)^{2/3} = m^{22/15}$ branch is strictly smaller). Also points `uses` to [[S41042]] and adds [[S0319]].

Part (a) is non-NORM-BASED; part (b) is NORM-BASED via [[S37384]] and [[S40723]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.4 (Theorem 1.4).
- `attacks/round62-dicke-beyond-32-25/17-referee-15.md`, Section 2.4.

## History

- 2026-11-25 created in round 62 by referee 17 as corrected replacement for [[S40963]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
