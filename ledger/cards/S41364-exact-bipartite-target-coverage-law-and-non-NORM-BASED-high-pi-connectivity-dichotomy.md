---
id: S41364
aliases: [S41364]
kind: theorem
title: exact bipartite target-coverage law for entangled stabilizer states and non-NORM-BASED high-pi connectivity dichotomy (non-NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S36780, S41042, S41043, S41123]
assumes: []
concludes: []
related: [S37700, S41240, S41360, S41362]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/29-referee-25.md]
superseded_by:
tags: [W-state, second-layer, entangled-terms, target-coverage, connectivity, dichotomy, non-NORM-BASED, round62]
lean:
statement_sha: 1483499d27db2b6f
---

## Statement

Both parts of this theorem are completely **non-NORM-BASED** (pure linear algebra and [[S41043]](a.3)/[[S41123]](a.1)).
- (a) *(Exact bipartite target-coverage law for entangled stabilizer states.)* Let $w$ be any (arbitrarily entangled) stabilizer state on disjoint finite qubit blocks $A, B$ with support $A_w = a_w + V_w$ ([[S36780]]). Set $V_w^A := \{v_A \in \mathbb F_2^A : (v_A, 0) \in V_w\}$ ($k_w^A := \dim V_w^A$), $V_w^B := \{v_B \in \mathbb F_2^B : (0, v_B) \in V_w\}$ ($k_w^B := \dim V_w^B$), and $r_w := \pi_w^A - k_w^A = \pi_w^B - k_w^B = \dim V_w - k_w^A - k_w^B \ge 0$ (where $\pi_w^A = \dim \pi_A(V_w)$). Then the set $S_w := A_w \cap (\Lambda_1^A \times \Lambda_1^B)$ of weight-$(1, 1)$ target points in $A_w$ satisfies
  $$|S_w| \ \le \ (k_w^A + 1)(k_w^B + 1) + r_w,$$
  and this inequality is sharp for every triple of integers $k^A, k^B, r \ge 0$ (attained whenever $|A| \ge k^A + r + 1$ and $|B| \ge k^B + r + 1$). Consequently, every decomposition $T$ of $W_a \otimes W_b$ satisfies $\sum_{w \in T}\big((k_w^A + 1)(k_w^B + 1) + r_w\big) \ge a b$, and if $k_w^A = k_w^B = 0$ for all $w \in T$ then $\sum_{w \in T}(\pi_w^A + 1) \ge a b$.
- (b) *(Non-NORM-BASED high-$\pi^A$ connectivity dichotomy.)* For integers $m \ge 8$, $\tau \ge 1$, and any nonzero vector $\Phi$ on a disjoint register $R$ ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$), write $N_{>\tau}^{\pi}(T) := |\{w \in T : \pi_w^A > \tau\}|$ and use $\bar T_A^{(0)}(L_0), \kappa_s$ from [[S41042]].
  1. For every decomposition $T$ of $W_a \otimes \Phi$ and every Lagrangian $L_0 \le \mathbb F_2^{2|R|}$, $\kappa_{2\tau}(\bar T_A^{(0)}(L_0)) \le 1 + N_{>\tau}^{\pi}(T)$.
  2. If for some real $\kappa_* \ge 0$ every $a \in [\lceil m/2 \rceil, m]$ admits an optimal decomposition $T_a$ of $W_a \otimes \Phi$ with $N_{>\tau}^{\pi}(T_a) \le \kappa_*$, then
     $$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\,\frac{m g}{24},\ \frac{m g}{1536(1 + \kappa_*)},\ (98304\,\tau)^{-1/3}(m g)^{2/3}\,\right\}.$$
  3. Contrapositively, whenever $K < \frac{m g}{24}$ and $98304 K^3 < (m g)^2$, putting $\tau_* := \lceil \frac{(m g)^2}{98304 K^3} \rceil - 1 \ge 1$, at some stage $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ satisfies $N_{>\tau_*}^{\pi}(T) \ge \frac{m g}{1536 K} - 1$ (at layer 2 and $K = m^{6/5}$: $\Omega(m^{4/5})$ terms with $\pi_w^A = \Omega(m^{2/5})$, proved with zero dependence on [[S2303]] / Lemma Q).

## Description

Isolates two elementary, 100% non-NORM-BASED structural constraints on entangled decompositions of $W_a \otimes W_b$ and $W_m \otimes \Phi$. Part (a) decomposes an affine flat $A_w$ across $A | B$ into $2^{r_w}$ disjoint Cartesian coset blocks $F_t^A \times F_t^B$ of $V_w^A \times V_w^B$: because unit vectors in distinct cosets $F_t^A$ live on pairwise disjoint coordinate blocks, the excess counts $x_t = |F_t^A \cap \Lambda_1^A| - 1$ sum to at most $k_w^A$ (and symmetrically $\sum y_t \le k_w^B$), giving the sharp bilinear-plus-linear cap $|S_w| \le (k_w^A + 1)(k_w^B + 1) + r_w$ (showing that $X$-entanglement $r_w$ only adds linearly to target coverage, unlike the product $(k_w^A + 1)(k_w^B + 1)$ of local dimensions). Part (b) combines [[S41123]](a.1) (all terms with $\pi_w^A \le \tau$ form a clique in $\mathcal G_{2\tau}$) with [[S41043]](a.3), showing completely without Lemma Q or [[S2303]] that any sub-$m^{4/3}$ decomposition of $W_m \otimes W_m$ must sustain at least $\Omega(m^2/K)$ high-dimension terms with $\pi_w^A = \Omega(m^4/K^3)$ at some stage $a \in [\lceil m/2 \rceil, m]$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.5 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 (wave 5) by line 25.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
