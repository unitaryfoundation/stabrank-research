---
id: S41363
aliases: [S41363]
kind: theorem
title: layer-1 exact-optimality X-intersection-one and Z_4 flat-vanishing rigidity, W_8 dimension ceiling <= 5, pure-junk Delta = 4 on W_{16r}, and exact-size m^2/4 amplification (non-NORM-BASED)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0319, S4485, S4523, S36780, S37700, S39906, S39907, S41125, S41362]
assumes: []
concludes: []
related: [S0185, S0186, S0339, S40802, S40841, S41240, S41360]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md]
referees: []
superseded_by: S41521
tags: [W-state, exact-optimality, rigidity, junk-excess, layer-1, second-layer, amplification, non-NORM-BASED, round62]
lean:
statement_sha: 18959dadee3a539e
---

## Statement

All parts of this theorem are completely **non-NORM-BASED** (pure algebra). Use $A_w = a_w + V_w$, $L_w$, $\delta(u, w)$ from [[S36780]], $I_w^A, \pi_w^A, \Delta_w^A$ from [[S41125]], and $N(G, \rho) := \{w \in T : \mathrm{codim}_G(G \cap L_w) \le \rho\}$.
- (a) *(Layer-1 exact-optimality $X$-intersection-one, $\mathbb Z_4$-phase flat-vanishing, and code-projector ball-size law.)* For every integer $m \ge 3$ and every exact optimal odd-canonicalized decomposition $T$ of $W_m$ ($|T| = \lceil m/2 \rceil$, every $A_w \subseteq O_m$, [[S41125]](d)):
  1. for every Hermitian Pauli $Q \in \mathcal P_m \setminus \mathcal Z_m$ and $\lambda \in \{\pm 1\}$, $|\{w \in T : Q w = \lambda w\}| \le 1$ (hence $|\{w \in T : Q w = \pm w\}| \le 2$);
  2. for every distinct $u \ne w \in T$:
     - $\dim X(L_u \cap L_w) \le 1$, and $X(L_u \cap L_w) = \{0\}$ whenever $A_u \cap A_w = \emptyset$;
     - $\delta(u, w) \ge \dim(V_u + V_w) - \mathbf 1_{A_u \cap A_w \ne \emptyset} \ge \max(\dim V_u, \dim V_w) - 1$;
     - for every scalar $\lambda \in \mathbb C^\times$, $u + \lambda w$ cannot vanish identically (equivalently, $w/u$ cannot be constant) on any affine flat $F \subseteq A_u \cap A_w$ of dimension $> \frac{\dim(V_u \cap V_w) + 1}{2}$;
  3. for every $u \in T$ and every subgroup $G \le L_u$ with $\dim X(G) = s \in [1, \min(\dim V_u, \lfloor (m - 1)/2 \rfloor)]$, $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$, hence $|N(G, s - 1)| \le 2$ ($s = 1$) and $|N(G, s - 1)| \le 2 s - 1$ ($s \ge 2$).
- (b) *(Exact optimal $W_8$ dimension ceiling $\le 5$.)* Every exact optimal odd-canonicalized decomposition $T$ of $W_8$ ($|T| = 4$) satisfies $\max_{w \in T} \dim V_w \le 5$ (neither $\dim V_w = 7$ nor $\dim V_w = 6$ can occur).
- (c) *(Layer-1 exact optimal pure-junk $\Delta_w = 3$ on $W_{12r}$ and $\Delta_w = 4$ on $W_{16r}$.)* For every integer $r \ge 1$:
  1. $W_{12 r}$ admits an exact optimal decomposition (size $6 r$) in which $\frac{1}{3}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = \dim V_w = 3$;
  2. $W_{16 r}$ admits an exact optimal decomposition (size $8 r$) in which $\frac{1}{4}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = \dim V_w = 4$ (upgrading [[S41125]](c.1)'s $\Delta_w = 2$ on $W_{10r}$).
- (d) *(Exact-size $m^2/4$ Amplification Lemma.)* If $W_k \otimes W_k$ ($k \ge 2$ even) admits a linearly independent decomposition $T_k$ of exact size $k^2 / 4$ containing $M$ terms with $\pi_w^A \ge d$ (regardless of their junk excess $\Delta_w^A$), then for every integer $r \ge 1$ and $m = 3 k r$, $W_m \otimes W_m$ admits a linearly independent decomposition $T$ of exact size $K = m^2 / 4$ in which at least $r^2 M = \frac{4 M}{9 k^2} K$ terms satisfy $I_w^A = \emptyset$ and $\Delta_w^A = \pi_w^A \ge d$.

## Description

Advances exact-optimality shell rigidity at Layer 1 and clarifies the calibration frontier for constant-floor `BJ^{(c_{\mathrm{fl}})}` ([[S40841]]) at $c_{\mathrm{fl}} \ge 5$. In (a), because every optimal odd-canonicalized decomposition of $W_m$ has exact 2-coordinate drop $G_m^{(2)} = 1$, the sign character $\chi_{u,w}(P) = \lambda_u(P)\lambda_w(P)$ on $L_u \cap L_w$ must have $\ker(\chi_{u,w}) \subseteq \mathcal Z_m$, forcing $\dim X(L_u \cap L_w) \le 1$ (and $= 0$ if $A_u \cap A_w = \emptyset$), and for arbitrary $\mathbb Z_4$-quadratic phase ratios $\phi(x) = i^{L(x)}(-1)^{Q(x)}$, rank–nullity on $T_B : W \to (U/W)^*$ forces $2 f - D \le \dim X(L_u \cap L_w) \le 1$, banning constant ratios on flats of dimension $> \frac{\dim(V_u \cap V_w) + 1}{2}$. Combining (a) with the full-support point/ball lower bounds $Q(3) = \beta(4) = \beta(5) = 4$ and $Q(5) \ge 5$ ([[S4485]], [[S4523]], [[S39907]]) eliminates $\dim V_w = 7, 6$ on $W_8$ purely algebraically in (b). Part (c) cancels the CNOT-embedded triple junk $\iota(W_4)$ (resp. $\iota(W_5)$) of $4$ (resp. $5$) $O_3$ triples via $u_4, v_4$ (resp. $u_5, v_5$ plus a pair), achieving pure-junk $\Delta_w = 4$ already at Layer 1 ($W_{16r}$). Part (d) shows via one [[S0319]] block step that breaking universal `BJ^{(c_{\mathrm{fl}})}` at exact size $m^2/4$ for any $c_{\mathrm{fl}} \ge 5$ reduces directly to attaining $\pi_w^A > c_{\mathrm{fl}}$ (even with zero junk!) in an exact-size $k^2/4$ decomposition of $W_k \otimes W_k$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.4 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 (wave 5) by line 25.
