---
id: S41241
aliases: [S41241]
kind: proposition
title: spread and box calibration of S41043 and near-optimal zero-junk spread barrier against directional multiplicity (corrects S41124 proof of 2-term exchange rigidity and statement quantifiers; pure algebra in (a)-(c), NORM-BASED via S37385 in (d))
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0314, S0318, S0319, S36780, S37385, S37700, S37883, S37940, S40721, S40727, S41042, S41043, S41123]
assumes: []
concludes: []
related: [S0339, S40803, S40841, S41040, S41124, S41125]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md, attacks/round62-dicke-beyond-32-25/22-referee-19.md]
referees: []
superseded_by:
tags: [W-state, second-layer, third-layer, directional, calibration, spread, box, barrier, NORM-BASED, round62]
lean:
statement_sha: f1dbe5d24f2e9df2
---

## Statement

Write $c_n := \prod_{j=1}^n (1 + 2^{-j})^{-1} > \frac{2}{5}$ ([[S41042]](a)), use $D_A^{(0),\mathrm{avg}}, \kappa_s, \bar T_A^{(0)}(L_0), T^{(0)}(L_0)$ from [[S41042]] and $D_A^{\mathrm{avg}}, D_A^*$ from [[S40727]], and for a stabilizer state $w$ with support $A_w = a_w + V_w$ ([[S36780]]) write $I_w^A := \{i \in A : e_i \in \pi_A(A_w)\}$, $\Delta_w^A := \dim \pi_A(V_w) - \max(|I_w^A| - 1, 0)$, and $C(\pi_A(V_w)) := \{i \in A : \exists v \in \pi_A(V_w),\, v_i = 1\}$ (and symmetrically on $B$).
- (a) *(Layer-2 spread [[S37940]](a): exact $\alpha = 0$ calibration and 2-term exchange rigidity; pure algebra.)* For every $m = 2^r$ ($r \ge 3$), the spread decomposition $T_{\mathrm{spread}}^{(2)}$ of $W_m \otimes W_m$ ([[S37940]](a), size $K = m^2 / 4$, pairwise disjoint supports, $\Delta_w^A = \Delta_w^B = 0$, $|C(\pi_A(V_w))| = |C(\pi_B(V_w))| = 2$) satisfies:
  1. $D_A^*(T_{\mathrm{spread}}^{(2)}) = D_A^{\mathrm{avg}}(T_{\mathrm{spread}}^{(2)}) = K$ and $D_A^{(0),\mathrm{avg}}(T_{\mathrm{spread}}^{(2)}) = c_m K > \frac{2}{5} K$ (and symmetrically on block $B$);
  2. $\delta(w_1, w_2) = 4$ for every distinct $w_1 \ne w_2 \in T_{\mathrm{spread}}^{(2)}$, and for all nonzero scalars $c_1, c_2 \in \mathbb C \setminus \{0\}$, the sum $c_1 w_1 + c_2 w_2$ admits no nontrivial 2-term stabilizer rewrite $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$ (with stabilizer states $w'_1, w'_2$ and $c'_1, c'_2 \in \mathbb C$, $\{c'_1 w'_1, c'_2 w'_2\} \ne \{c_1 w_1, c_2 w_2\}$);
  3. yet for every Lagrangian $L_0 \le \mathbb F_2^{2 m}$ and all $w_1, w_2 \in T^{(0)}(L_0)$, $d_A^{L_0}(w_1, w_2) = 2 \cdot \mathbf 1_{w_1 \ne w_2}$, so $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
  Consequently, if $\gamma(m, m) = m^2 / 4$ holds for infinitely many $m = 2^r$ ($r \ge 3$), then no universal bound $D_A^{(0),\mathrm{avg}}(T) \le C_D |T|^{1 - \alpha}$ (for any $C_D \ge 1, \alpha > 0$) or $D_A^*(T) \le |T|^{1 - \alpha}$ (for any $\alpha > 0$) holds over all optimal decompositions of $W_m \otimes W_m$: only the existential form of [[S41043]] can hold.
- (b) *(Calibration of pair products, [[S0319]], spread [[S37940]](b), and box [[S37883]]; pure algebra.)*
  1. On the pair-product decomposition $T_{\mathrm{pair}}$ of $W_m \otimes W_m$ (even $m \ge 2$, $K = m^2 / 4$), both $D_A^{(0),\mathrm{avg}}(T_{\mathrm{pair}}) \le \frac{m}{2} = \sqrt{K}$ and $D_A^*(T_{\mathrm{pair}}) \le \frac{m}{2} = \sqrt{K}$ ($\alpha = \frac{1}{2}$, witnessed by the $1$-good Lagrangian $L_0 = \bigotimes_{j=1}^{m/2} \langle Y_{2j-1}, X_{2j} \rangle$), and $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
  2. On [[S0319]] ($W_{3^j} \otimes W_{3^j}$, $j \ge 1$), $\kappa_4(\bar T_A^{(0)}(L_0)) \le 1$ for every $L_0$.
  3. On both the layer-3 spread decomposition [[S37940]](b) ($m = 2^r, r \ge 3$) and the box decomposition [[S37883]] ($m = 2n, n \ge 7, \gcd(n, 30) = 1$) of $W_m^{\otimes 3}$ (size $K = m^3 / 8$),
     $$\frac{2}{5} K^{2/3} \ < \ D_A^{(0),\mathrm{avg}}(T) \ \le \ K^{2/3} = \frac{m^2}{4}, \qquad D_A^*(T) \ \ge \ K^{2/3}$$
     ($\alpha = \frac{1}{3} < \frac{1}{2}$), while $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ identically.
- (c) *(Near-optimal zero-junk spread barrier at layer 2; pure algebra.)* For every integer $m \ge 16$, every $a \in [\lceil m/2 \rceil, m]$, and every $\epsilon \in (0, \frac{1}{4}]$ satisfying $\epsilon \gamma(a, m) \ge 2(a + 1)$ (which automatically forces $m \ge 31$ and $a \ge 16$), there exists a linearly independent decomposition $T^*$ of $W_a \otimes W_m$ of size $\gamma(a, m) \le |T^*| \le (1 + \epsilon) \gamma(a, m)$ such that
  $$D_A^*(T^*) \ > \ \frac{\epsilon}{6} |T^*| \qquad \text{and} \qquad D_A^{(0),\mathrm{avg}}(T^*) \ > \ \frac{\epsilon}{15} |T^*|.$$
- (d) *(Unconditional asymptotic barrier against non-exact proofs of [[S41043]]; NORM-BASED via [[S37385]].)* For every $\beta \in [0, \frac{1}{5})$, $\alpha \in (\beta, 1]$, and $C_D \ge 1$, there exists $m_1(\beta, \alpha, C_D)$ such that for all $m \ge m_1$ and every $a \in [\lceil m/2 \rceil, m]$, $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta}) \gamma(a, m)$ satisfying $D_A^*(T^*) > |T^*|^{1 - \alpha}$ and $D_A^{(0),\mathrm{avg}}(T^*) > C_D |T^*|^{1 - \alpha}$.

## Description

Corrected replacement for [[S41124]] (`22-referee-19.md` §2.5). All mathematical claims of [[S41124]] — the exact spread/box/pair/[[S0319]] calibrations of [[S41043]] and the near-optimal $(1 + m^{-\beta})\gamma$ zero-junk spread barrier in (c)–(d) — are true, and parts (a.1), (a.3), (b), (c), and (d) are independently verified.

Closes a genuine proof gap in (a.2) and repairs three minor statement issues:
1. **Repaired proof of 2-term exchange rigidity in (a.2):** Line 19's proof applied a nonexistent Clifford mapping two orthogonal stabilizer states $w_1, w_2$ ($\langle w_1 | w_2 \rangle = 0$) to non-orthogonal states $|0^{2m}\rangle, |+^4 0^{2m-4}\rangle$ ($\langle 0^4 | +^4 \rangle = 1/4$), and only checked $w'_1 \in \mathrm{span}\{w_1, w_2\}$ instead of arbitrary 2-term rewrites $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$ with $w'_1, w'_2$ outside $\mathrm{span}\{w_1, w_2\}$. Referee 22's complete proof (`22-referee-19.md` §2.5) puts orthogonal $\delta = 4$ pairs into the true Clifford normal form $(|0, 0^4, 0^{2m-5}\rangle, |1, +^4, 0^{2m-5}\rangle)$, slices at $\{x_1 = 0\}$ vs $\{x_1 = 1\}$ using the Boolean-degree-$\le 2$ bound on 4-qubit $\mathbb Z_4$-phases ($|\mathrm{supp}(h_1 + h_2)| \ne 1$ on any flat of dim $\ge 3$, forcing $\dim A(u_{j,0}) \le 2$ and hence $|\mathrm{supp}(u_{1,1} + u_{2,1})| \le 4 + 4 = 8 < 16$), and eliminates off-slice support on $\{6, \dots, 2m\}$ via $1 \ne 16$.
2. **Inline definitions & quantifiers:** Defines $\Delta_w^A, C(\cdot)$ inline (avoiding undefined symbols in (a)); specifies "for infinitely many $m = 2^r$ ($r \ge 3$)" in the "Consequently" clause of (a) so that $c_m K > C_D K^{1-\alpha}$ holds for every $C_D \ge 1$; aligns (b.3) with [[S37883]]'s $n \ge 7$; adds [[S37700]] to `uses` for slice monotonicity of $\gamma(a, m)$; and records in (c) why $\epsilon \le 1/4$ and $\epsilon \gamma(a, m) \ge 2(a + 1)$ automatically force $m \ge 31$ and $a \ge 16$.

Parts (a)–(c) are non-NORM-BASED; part (d) is NORM-BASED solely via [[S37385]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.5 (Proposition 1.5).
- `attacks/round62-dicke-beyond-32-25/22-referee-19.md`, Section 2.5 (complete repaired proof of (a.2) and audit of (a)–(d)).

## History

- 2026-11-25 created in round 62 by referee 22 as corrected replacement for [[S41124]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
