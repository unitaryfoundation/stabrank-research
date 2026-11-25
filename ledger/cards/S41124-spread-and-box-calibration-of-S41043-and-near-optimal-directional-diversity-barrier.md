---
id: S41124
aliases: [S41124]
kind: proposition
title: spread and box calibration of S41043 and near-optimal zero-junk spread barrier against directional multiplicity (pure algebra in (a)-(c), NORM-BASED via S37385 in (d))
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0314, S0318, S0319, S36780, S37385, S37883, S37940, S40721, S40727, S41042, S41043, S41123]
assumes: []
concludes: []
related: [S0339, S40803, S40841, S41040, S41125]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: []
superseded_by: S41241
tags: [W-state, second-layer, third-layer, directional, calibration, spread, box, barrier, NORM-BASED, round62]
lean:
statement_sha: 6a79658c1e8b665b
---

## Statement

Write $c_n := \prod_{j=1}^n (1 + 2^{-j})^{-1} > \frac{2}{5}$ ([[S41042]](a)), and use $D_A^{(0),\mathrm{avg}}, \kappa_s, \bar T_A^{(0)}(L_0), T^{(0)}(L_0)$ from [[S41042]] and $D_A^{\mathrm{avg}}, D_A^*$ from [[S40727]].
- (a) *(Layer-2 spread [[S37940]](a): exact $\alpha = 0$ calibration and 2-term exchange rigidity; pure algebra.)* For every $m = 2^r$ ($r \ge 3$), the spread decomposition $T_{\mathrm{spread}}^{(2)}$ of $W_m \otimes W_m$ ([[S37940]](a), size $K = m^2 / 4$, pairwise disjoint supports, $\Delta_w^A = \Delta_w^B = 0$, $|C(\pi_A(V_w))| = |C(\pi_B(V_w))| = 2$) satisfies:
  1. $D_A^*(T_{\mathrm{spread}}^{(2)}) = D_A^{\mathrm{avg}}(T_{\mathrm{spread}}^{(2)}) = K$ and $D_A^{(0),\mathrm{avg}}(T_{\mathrm{spread}}^{(2)}) = c_m K > \frac{2}{5} K$ (and symmetrically on block $B$);
  2. $\delta(w_1, w_2) = 4$ for every distinct $w_1 \ne w_2 \in T_{\mathrm{spread}}^{(2)}$ (so no pair of terms admits a nontrivial 2-term stabilizer rewrite $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$);
  3. yet for every Lagrangian $L_0 \le \mathbb F_2^{2 m}$ and all $w_1, w_2 \in T^{(0)}(L_0)$, $d_A^{L_0}(w_1, w_2) = 2 \cdot \mathbf 1_{w_1 \ne w_2}$, so $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
  Consequently, if $\gamma(m, m) = m^2 / 4$ at $m = 2^r$, no universal bound $D_A^{(0),\mathrm{avg}}(T) \le C_D |T|^{1 - \alpha}$ or $D_A^*(T) \le |T|^{1 - \alpha}$ holds over all optimal decompositions of $W_m \otimes W_m$ for any $\alpha > 0$: only the existential form of [[S41043]] can hold.
- (b) *(Calibration of pair products, [[S0319]], spread [[S37940]](b), and box [[S37883]]; pure algebra.)*
  1. On the pair-product decomposition $T_{\mathrm{pair}}$ of $W_m \otimes W_m$ (even $m \ge 2$, $K = m^2 / 4$), both $D_A^{(0),\mathrm{avg}}(T_{\mathrm{pair}}) \le \frac{m}{2} = \sqrt{K}$ and $D_A^*(T_{\mathrm{pair}}) \le \frac{m}{2} = \sqrt{K}$ ($\alpha = \frac{1}{2}$, witnessed by the $1$-good Lagrangian $L_0 = \bigotimes_{j=1}^{m/2} \langle Y_{2j-1}, X_{2j} \rangle$), and $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
  2. On [[S0319]] ($W_{3^j} \otimes W_{3^j}$, $j \ge 1$), $\kappa_4(\bar T_A^{(0)}(L_0)) \le 1$ for every $L_0$.
  3. On both the layer-3 spread decomposition [[S37940]](b) ($m = 2^r, r \ge 3$) and the box decomposition [[S37883]] ($m = 2n, \gcd(n, 30) = 1$) of $W_m^{\otimes 3}$ (size $K = m^3 / 8$),
     $$\frac{2}{5} K^{2/3} \ < \ D_A^{(0),\mathrm{avg}}(T) \ \le \ K^{2/3} = \frac{m^2}{4}, \qquad D_A^*(T) \ \ge \ K^{2/3}$$
     ($\alpha = \frac{1}{3} < \frac{1}{2}$), while $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
- (c) *(Near-optimal zero-junk spread barrier at layer 2; pure algebra.)* For every integer $m \ge 16$, every $a \in [\lceil m/2 \rceil, m]$, and every $\epsilon \in (0, \frac{1}{4}]$ satisfying $\epsilon \gamma(a, m) \ge 2(a + 1)$, there exists a linearly independent decomposition $T^*$ of $W_a \otimes W_m$ of size $\gamma(a, m) \le |T^*| \le (1 + \epsilon) \gamma(a, m)$ such that
  $$D_A^*(T^*) \ > \ \frac{\epsilon}{6} |T^*| \qquad \text{and} \qquad D_A^{(0),\mathrm{avg}}(T^*) \ > \ \frac{\epsilon}{15} |T^*|.$$
- (d) *(Unconditional asymptotic barrier against non-exact proofs of [[S41043]]; NORM-BASED via [[S37385]].)* For every $\beta \in [0, \frac{1}{5})$, $\alpha \in (\beta, 1]$, and $C_D \ge 1$, there exists $m_1(\beta, \alpha, C_D)$ such that for all $m \ge m_1$ and every $a \in [\lceil m/2 \rceil, m]$, $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta}) \gamma(a, m)$ satisfying $D_A^*(T^*) > |T^*|^{1 - \alpha}$ and $D_A^{(0),\mathrm{avg}}(T^*) > C_D |T^*|^{1 - \alpha}$.

## Description

Complete calibration of [[S41043]] across all known fixed-layer constructions and the exact directional-diversity counterpart of [[S41040]]'s staircase barrier. Shows a sharp dichotomy between directional multiplicity $D_A^{(0),\mathrm{avg}}$ and bounded-distance connectivity $\kappa_\rho$: on spread [[S37940]](a) at exact size $m^2/4$, pairwise distinct block-$A$ pairs force $D_A^* = K$ and $D_A^{(0),\mathrm{avg}} > \frac{2}{5} K$ ($\alpha = 0$, killing universal directional multiplicity under [[S0339]]), and pairwise $\delta = 4$ blocks all 2-term local exchanges, whereas $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ (and $\kappa_4 \le 1$ on [[S0319]]) holds universally across pair, spread, box, and [[S0319]] via [[S41123]](a.1). At layer 3, spread [[S37940]](b) and box [[S37883]] calibrate at $\alpha = \frac{1}{3}$ (strictly below the $\alpha = \frac{1}{2}$ benchmark of [[S41043]](b.2)). Parts (c)–(d) tile $W_A \otimes W_{B_1}$ with $q = \lfloor a / b_1 \rfloor \ge 2$ disjoint copies of [[S37940]](a) ($b_1 = 2^r \ge 8$) to show that no non-exact $(1 + m^{-\beta})\gamma$ proof ($\beta < \frac{1}{5}$) can establish [[S41043]]'s directional multiplicity hypothesis for any $\alpha > \beta$. Parts (a)–(c) are non-NORM-BASED; part (d) is NORM-BASED solely via [[S37385]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.5 (Proposition 1.5).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
