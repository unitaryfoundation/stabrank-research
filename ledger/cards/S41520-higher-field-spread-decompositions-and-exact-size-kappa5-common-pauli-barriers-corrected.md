---
id: S41520
aliases: [S41520]
kind: theorem
title: higher-field F_q-spread decompositions at exact size m^2/4 and m^3/8 refuting universal bounded-distance connectivity kappa_5 <= o(m^2) and common-Pauli covering C_bar_cp(.; 7) <= o(m^2) (corrects S41360 proof of D_A^* upper bound; non-NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0318, S0319, S36780, S40721, S40727, S41042, S41043, S41123, S41125]
assumes: []
concludes: []
related: [S0339, S37883, S37940, S40803, S40841, S41241, S41360, S41361]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md, attacks/round62-dicke-beyond-32-25/29-referee-25.md]
referees: []
superseded_by:
tags: [W-state, second-layer, third-layer, spread, connectivity, common-Pauli, calibration, barrier, construction, non-NORM-BASED, round62]
lean:
statement_sha: b2b577e8940b6f5b
---

## Statement

All parts of this theorem are completely **non-NORM-BASED** (pure algebra and finite-field combinatorics). Write $c_n := \prod_{j=1}^n (1 + 2^{-j})^{-1} > \frac{2}{5}$ ([[S41042]](a)), use $T^{(0)}(L_0), \bar T_A^{(0)}(L_0), M_w^{L_0}, W_w^{(Z)}, d_A^{L_0}, \kappa_s, D_A^{(0),\mathrm{avg}}$ from [[S40721]] and [[S41042]], $D_A^*$ from [[S40727]], $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}$ from [[S41123]], and for a stabilizer state $w$ with support $A_w = a_w + V_w$ ([[S36780]]) write $I_w^A := \{i \in A : e_i \in \pi_A(A_w)\}$, $\pi_w^A := \dim \pi_A(V_w)$, $\Delta_w^A := \pi_w^A - \max(|I_w^A| - 1, 0)$, and $C(\pi_A(V_w)) := \{i \in A : \exists v \in \pi_A(V_w),\, v_i = 1\}$ (and symmetrically on $B$).
- (a) *(Symplectic support-intersection distance lower bound.)* Let $A, R$ be disjoint finite qubit sets, $L_0 \le \mathbb F_2^{2|R|}$ a Lagrangian, $u = \alpha \otimes \beta$ a product stabilizer state across $A | R$, and $w$ an arbitrary (possibly entangled) stabilizer state on $A \sqcup R$. If $L_\beta \cap L_0 = \{0\}$ and $W_w^{(Z)} \cap L_0 = \{0\}$ (i.e. $u, w \in T^{(0)}(L_0)$ for $T \supseteq \{u, w\}$), then
  $$d_A^{L_0}(u, w) \ \ge \ \dim\big(V_\alpha + \pi_A(V_w)\big) - \dim\big(V_\alpha \cap \pi_A(V_w)\big) \ = \ \dim V_\alpha + \pi_w^A - 2\dim\big(V_\alpha \cap \pi_A(V_w)\big).$$
  In particular, for any two stabilizer states $\alpha, \alpha'$ on $A$ ($R = \emptyset$), $\delta(\alpha, \alpha') \ge \dim V_\alpha + \dim V_{\alpha'} - 2\dim(V_\alpha \cap V_{\alpha'})$.
- (b) *(General $\mathbb F_q$-spread rectangle and box partitions.)* For every prime power $q = 2^s \ge 2$ and every integer $t \ge 3$, setting $m := q^t$ and $G := \mathbb F_{q^{t-1}} \times \mathbb F_q$ ($|G| = m$):
  1. $G \times G$ partitions into $m^2 / q^2$ Cartesian rectangles $X \times Y$ ($|X| = |Y| = q$) such that every two distinct rectangles $X \times Y \ne X' \times Y'$ satisfy $|X \cap X'| \le 1$ and $|Y \cap Y'| \le 1$;
  2. $G \times G \times G$ partitions into $m^3 / q^3$ Cartesian boxes $X \times Y \times Z$ ($|X| = |Y| = |Z| = q$) whose distinct first-block sets $X$ number $m^2 / q^2$ (each occurring $m/q$ times) and satisfy $|X \cap X'| \le 1$ for all distinct $X \ne X'$.
- (c) *($q = 4$ zero-junk spread $T_{\mathrm{spread}}^{(4)}$ at exact size $m^2/4$ and $m^3/8$ — sharp $\kappa_5 = \Omega(m^2)$ vs $\kappa_6 \le 1$.)* For every integer $t \ge 3$ and $m = 4^t$:
  1. $W_m \otimes W_m$ admits a pairwise orthogonal (hence linearly independent) product decomposition $T_{\mathrm{spread}}^{(4)}$ of exact size $K = m^2 / 4$ in which every term satisfies $\pi_w^A = \pi_w^B = 3$, $|I_w^A| = |I_w^B| = 4$, $\Delta_w^A = \Delta_w^B = 0$, and $|C(\pi_A(V_w))| = |C(\pi_B(V_w))| = 4$, yet on block $A$ (and symmetrically on block $B$),
     $$D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K, \qquad D_A^{(0),\mathrm{avg}}(T_{\mathrm{spread}}^{(4)}) > \frac{1}{5} K,$$
     $$\mathbb E_{L_0}\!\left[\kappa_5\big(\bar T_A^{(0)}(L_0)\big)\right] \ > \ \frac{1}{10} K \ = \ \frac{1}{40} m^2, \qquad \overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}\big(T_{\mathrm{spread}}^{(4)};\, 5\big) \ > \ \frac{1}{10} K \ = \ \frac{1}{40} m^2,$$
     while $\kappa_6(\bar T_A^{(0)}(L_0)) \le 1$ identically for every $L_0$;
  2. $W_m^{\otimes 3}$ admits a pairwise orthogonal product decomposition $T_{\mathrm{spread}}^{(4,3)}$ of exact size $K = m^3 / 8$ (zero junk, $|C| = 4$, $\pi_w^A = 3$) satisfying $\mathbb E_{L_0}[\kappa_5(\bar T_A^{(0)}(L_0))] > \frac{1}{10} K^{2/3} = \frac{1}{40} m^2$ and $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T_{\mathrm{spread}}^{(4,3)}; 5) > \frac{1}{10} K^{2/3}$, while $\kappa_6 \le 1$ identically.
- (d) *($q = 8$ spread $T_{\mathrm{spread}}^{(8)}$ at exact size $m^2/4$ — $\overline{\mathcal C}_{\mathrm{cp}}(\cdot; 7) = \Omega(m^2)$ — and [[S0319]] pure-junk hybrids.)*
  1. For every integer $t \ge 3$ and $m = 8^t$, $W_m \otimes W_m$ admits a linearly independent product decomposition $T_{\mathrm{spread}}^{(8)}$ of exact size $K = m^2 / 4$ satisfying $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T_{\mathrm{spread}}^{(8)}; 7) > \frac{1}{40} K = \frac{1}{160} m^2$, $\mathbb E_{L_0}[\kappa_4(\bar T_A^{(0)}(L_0))] > \frac{1}{40} K$, and $\mathbb E_{L_0}[\kappa_3(\bar T_A^{(0)}(L_0))] > \frac{1}{20} K$.
  2. On [[S41125]](c.2)'s exact-size $m^2/4$ decomposition of $W_{18r} \otimes W_{18r}$ ($r \ge 1$), $\mathbb E_{L_0}[\kappa_4(\bar T_A^{(0)}(L_0))] > \frac{m}{45}$ (and $\mathbb E_{L_0}[\kappa_3] > \frac{2 m}{45}$); plugging $T_{\mathrm{opt}}(W_4)^{\otimes 2}$ into one [[S0319]] step on $W_{12r} \otimes W_{12r}$ ($r \ge 1$, exact size $K = m^2/4$) gives $\frac{1}{9} K$ terms with $I_w^A = I_w^B = \emptyset, \Delta_w^A = \Delta_w^B = 3$ and $\mathbb E_{L_0}[\kappa_4] > \frac{m}{30}$; and plugging $T_{\mathrm{spread}}^{(4)}$ (resp. $T_{\mathrm{spread}}^{(8)}$) into one [[S0319]] step on $W_{3 \cdot 4^t}^{\otimes 2}$ (resp. $W_{3 \cdot 8^t}^{\otimes 2}$, $t \ge 3$) gives exact size $K = m^2/4$ with $\frac{1}{9} K$ pure-junk $\Delta_w^A = \Delta_w^B = 3$ terms, $\mathbb E_{L_0}[\kappa_4] > \frac{1}{90} K$, and $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(\cdot; 5) > \frac{1}{90} K$ (resp. $\frac{1}{36} K$ pure-junk $\Delta_w^A = \Delta_w^B = 4$ terms, $\mathbb E_{L_0}[\kappa_4] > \frac{1}{360} K$, and $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(\cdot; 7) > \frac{1}{360} K$).

  Consequently, if $\gamma(m, m) = m^2/4$ holds for infinitely many $m = 4^t$ (resp. $m = 8^t$), then no universal bound $\mathbb E_{L_0}[\kappa_\rho(\bar T_A^{(0)}(L_0))] \le o(m^2)$ ($\rho \le 5$) or $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P) \le o(m^2)$ ($P \le 7$) holds over all optimal decompositions of $W_m \otimes W_m$: only existential forms of [[S41043]](a.3) and [[S41123]](b.4) can hold.

## Description

Corrected replacement for [[S41360]] (`29-referee-25.md` §2.1). All mathematical claims and constants of [[S41360]] — the symplectic support-intersection distance lower bound (a), the general $\mathbb F_q$-spread rectangle/box partitions (b), the exact-size $m^2/4$ and $m^3/8$ zero-junk $T_{\mathrm{spread}}^{(4)}$ refutation of universal $\kappa_5 \le o(m^2)$ and $\overline{\mathcal C}_{\mathrm{cp}}(\cdot; 5) \le o(m^2)$ (c), and the $T_{\mathrm{spread}}^{(8)}$ / [[S0319]] pure-junk hybrid barriers (d) — are true and independently verified.

Closes a genuine proof gap in (c.1) and makes two minor Statement/frontmatter repairs:
1. **Repaired proof of $D_A^*(T_{\mathrm{spread}}^{(4)}) \le \frac{1}{2} K$ in (c.1):** Line 25 deduced $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$ directly from $|\{L_{\alpha_w}\}| = \frac{1}{2} K$, which only proves the lower bound $D_A^* \ge \frac{1}{2} K$ because $M_{u_X \otimes u_Y}^{L_0} = L_{u_X} \times (L_{u_Y} \cap L_0)$ and $M_{u_X \otimes v_Y}^{L_0} = L_{u_X} \times (L_{v_Y} \cap L_0)$ can differ on $t_K$-good Lagrangians (e.g. $L_0 = \mathcal X_m$ or $\mathcal Y_m$ gives $|\{M_w^{L_0}\}| = K$). Referee 29 (`29-referee-25.md` §2.1) supplies the explicit $0$-good Lagrangian $L_0 = \{(v, M v) : v \in \mathbb F_2^G\}$ with symmetric $M_{(x, \mu), (x', \mu')} = A_{\mu, \mu'}$ ($A = \mathrm{diag}(1,1,0,0) + E_{0,2} + E_{2,0}$ on $\mathbb F_4$): since every coset $Y$ of $H_u$ hits each $\mu \in \mathbb F_4$ once, $(M v)|_Y$ and $((M + I) v)|_Y$ never lie in $\{0, \mathbf 1_Y\}$ for any nonzero $v \in \mathrm{Even}_Y$, yielding $L_{u_Y} \cap L_0 = L_{v_Y} \cap L_0 = \{0\}$ for all $m^2/16$ quadruples $Y$ simultaneously and proving $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$.
2. **Statement & frontmatter polish:** Explicitly states $L_\beta \cap L_0 = \{0\}$ and $W_w^{(Z)} \cap L_0 = \{0\}$ in (a) (where no enclosing set $T$ is introduced), and adds [[S41043]] (cited in the Statement) to `uses`.

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.1 (Theorem 1.1).
- `attacks/round62-dicke-beyond-32-25/29-referee-25.md`, Section 2.1 (explicit $0$-good Lagrangian proof of $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$ and full audit of (a)–(d)).

## History

- 2026-11-25 created in round 62 by referee 29 as corrected replacement for [[S41360]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
