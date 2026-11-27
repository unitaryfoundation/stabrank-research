---
id: S41521
aliases: [S41521]
kind: theorem
title: layer-1 exact-optimality X-intersection-one and Z_4 flat-vanishing rigidity, W_8 dimension ceiling <= 5, pure-junk Delta = 4 on W_{16r}, and exact-size m^2/4 amplification (corrects S41363(a.3) pure-Z hypothesis, (b) d=5 s=4 proof, and (d) zero-vector hypothesis; non-NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0319, S4485, S4523, S36780, S37700, S39906, S39907, S41125, S41362]
assumes: []
concludes: []
related: [S0185, S0186, S0339, S40802, S40841, S41240, S41363, S41520]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md, attacks/round62-dicke-beyond-32-25/29-referee-25.md]
referees: []
superseded_by:
tags: [W-state, exact-optimality, rigidity, junk-excess, layer-1, second-layer, amplification, non-NORM-BASED, round62]
lean:
statement_sha: 0d37b0eb65010d2a
---

## Statement

All parts of this theorem are completely **non-NORM-BASED** (pure algebra). Use $A_w = a_w + V_w$, $L_w$, $\delta(u, w)$ from [[S36780]], $I_w^A, \pi_w^A, \Delta_w^A$ from [[S41125]], and $N(G, \rho) := \{w \in T : \mathrm{codim}_G(G \cap L_w) \le \rho\}$.
- (a) *(Layer-1 exact-optimality $X$-intersection-one, $\mathbb Z_4$-phase flat-vanishing, and code-projector ball-size law.)* For every integer $m \ge 3$ and every exact optimal odd-canonicalized decomposition $T$ of $W_m$ ($|T| = \lceil m/2 \rceil$, every $A_w \subseteq O_m$, [[S41125]](d)):
  1. for every Hermitian Pauli $Q \in \mathcal P_m \setminus \mathcal Z_m$ and $\lambda \in \{\pm 1\}$, $|\{w \in T : Q w = \lambda w\}| \le 1$ (hence $|\{w \in T : Q w = \pm w\}| \le 2$);
  2. for every distinct $u \ne w \in T$:
     - $\dim X(L_u \cap L_w) \le 1$, and $X(L_u \cap L_w) = \{0\}$ whenever $A_u \cap A_w = \emptyset$;
     - $\delta(u, w) \ge \dim(V_u + V_w) - \mathbf 1_{A_u \cap A_w \ne \emptyset} \ge \max(\dim V_u, \dim V_w) - 1$;
     - for every scalar $\lambda \in \mathbb C^\times$, $u + \lambda w$ cannot vanish identically (equivalently, $w/u$ cannot be constant) on any affine flat $F \subseteq A_u \cap A_w$ of dimension $> \frac{\dim(V_u \cap V_w) + 1}{2}$;
  3. for every $u \in T$ and every subgroup $G \le L_u$ with $G \cap \mathcal Z_m = \{0\}$ (equivalently $\dim G = \dim X(G) = s$) and $s \in [1, \min(\dim V_u, \lfloor (m - 1)/2 \rfloor)]$, $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$, hence $|N(G, s - 1)| \le 2$ ($s = 1$) and $|N(G, s - 1)| \le 2 s - 1$ ($s \ge 2$).
- (b) *(Exact optimal $W_8$ dimension ceiling $\le 5$.)* Every exact optimal odd-canonicalized decomposition $T$ of $W_8$ ($|T| = 4$) satisfies $\max_{w \in T} \dim V_w \le 5$ (neither $\dim V_w = 7$ nor $\dim V_w = 6$ can occur).
- (c) *(Layer-1 exact optimal pure-junk $\Delta_w = 3$ on $W_{12r}$ and $\Delta_w = 4$ on $W_{16r}$.)* For every integer $r \ge 1$:
  1. $W_{12 r}$ admits an exact optimal decomposition (size $6 r$) in which $\frac{1}{3}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = \dim V_w = 3$;
  2. $W_{16 r}$ admits an exact optimal decomposition (size $8 r$) in which $\frac{1}{4}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = \dim V_w = 4$ (upgrading [[S41125]](c.1)'s $\Delta_w = 2$ on $W_{10r}$).
- (d) *(Exact-size $m^2/4$ Amplification Lemma.)* Let $k \ge 2$ be even, and let $T_k$ be a linearly independent decomposition of $W_k \otimes W_k$ of exact size $k^2 / 4$ containing $M$ terms with $\pi_w^A \ge d$ (regardless of their junk excess $\Delta_w^A$). Then:
  1. at $r = 1$ ($m = 3 k$), unconditionally, $W_{3k} \otimes W_{3k}$ admits a linearly independent decomposition $T$ of exact size $K = m^2 / 4$ in which at least $M = \frac{4 M}{9 k^2} K$ terms satisfy $I_w^A = \emptyset$ and $\Delta_w^A = \pi_w^A \ge d$;
  2. if moreover $0^k \notin \pi_A(A_w)$ and $0^k \notin \pi_B(A_w)$ for all $w \in T_k$ (in particular, whenever $T_k$ is odd-canonicalized on $A$ and $B$), then for every integer $r \ge 1$ and $m = 3 k r$, $W_m \otimes W_m$ admits a linearly independent decomposition $T$ of exact size $K = m^2 / 4$ in which at least $r^2 M = \frac{4 M}{9 k^2} K$ terms satisfy $I_w^A = \emptyset$ and $\Delta_w^A = \pi_w^A \ge d$.

## Description

Corrected replacement for [[S41363]] (`29-referee-25.md` §2.4). Parts (a.1)–(a.2), (b), and (c) are true and independently verified; this replacement repairs one literally false Statement omission in (a.3), one proof bug in (b), and one missing zero-vector hypothesis in (d):
1. **Repaired Statement in (a.3) (`G cap Z_m = {0}`):** [[S41363]](a.3) required only $\dim X(G) = s$ rather than $\dim G = \dim X(G) = s$ ($G \cap \mathcal Z_m = \{0\}$), making $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$ literally false: on $W_4 = \frac{1}{2} u_4 + \frac{1}{2} v_4$ with $G = \langle X^{\mathbf 1_4}, Z^{\mathbf 1_4} \rangle \le L_{u_4}$ ($\dim X(G) = 1, \dim G = 2$), the sum equals $\frac{3}{4} + \frac{3}{4} = \frac{3}{2} > 1 = s$ (and on the pair decomposition of $W_6$ with $G = \langle X_1 X_2, Z_3 Z_4, Z_5 Z_6 \rangle$, it equals $\frac{19}{8} > 1$). Adding $G \cap \mathcal Z_m = \{0\}$ matches [[S41362]](a) and makes (a.3) exact.
2. **Repaired proof of (b) Fact 2 at $d = 5, s = 4$:** Line 25 claimed $|Z \cap H_0|, |Z \cap H_1|$ lie in the $\mathbb F_2^4$ quadratic spectrum $\{0, 4, 6, 8, 10, 12, 16\}$ and sum to $28$, implicitly assuming $Z = S_0 \sqcup S_1$ rather than $Z \subseteq S_0 \sqcup S_1$. Referee 29 (`29-referee-25.md` §2.4) repairs this directly: $Z \subseteq S_0 \sqcup S_1 \implies |S_0| + |S_1| \ge 28 \implies \max(|S_0|, |S_1|) = 16$ (since $12 + 12 = 24 < 28$), making $h_j / h_1$ constant on the entire $4$-flat $H_0$ or $H_1$ and immediately contradicting (a.2) flat-vanishing ($4 > \frac{6+1}{2} = 3.5$). Also records the trivial omitted subcases $A_{w_4} \cap H_1 = \emptyset$ in Case 2 ($r = 2$) and $U \not\subseteq A_{w_j}$ in Case 1 ($r = 1$).
3. **Repaired hypothesis & proof in (d) ($m^2/4$ Amplification Lemma):** Line 25 asserted that the $r^2$ embedded blocks $(\iota_s \otimes \iota_t)(T_k)$ have pairwise disjoint supports and $|x_A|, |x_B| \ge 3$, which fails whenever any $w \in T_k$ contains $0^k \in \pi_A(A_w)$ or $0^k \in \pi_B(A_w)$ (since $\iota_s(0^k) = 0^{3kr}$ is identical across all $s \in [r]$; if $\gamma(k, k) \le k^2/4 - 3$, a linearly independent $T_k$ containing $|0^k, 0^k\rangle$ yields duplicate $|0^{3kr}, 0^{3kr}\rangle$ terms and breaks linear independence for $r \ge 2$). The replacement splits $r = 1$ (unconditional, since $\mathrm{im}(\iota_A)$ has weights in $3\mathbb Z \not\ni 1$) from general $r \ge 1$ under $0^k \notin \pi_A(A_w), \pi_B(A_w)$ (satisfied automatically by every odd-canonicalized $T_k$).

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.4 (Theorem 1.4).
- `attacks/round62-dicke-beyond-32-25/29-referee-25.md`, Section 2.4 (counterexample to [[S41363]](a.3), repaired proof of (b) Fact 2 at $d = 5, s = 4$, and corrected Amplification Lemma (d)).

## History

- 2026-11-25 created in round 62 by referee 29 as corrected replacement for [[S41363]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
