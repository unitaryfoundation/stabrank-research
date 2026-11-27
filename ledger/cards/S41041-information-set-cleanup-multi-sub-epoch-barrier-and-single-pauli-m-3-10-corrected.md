---
id: S41041
aliases: [S41041]
kind: theorem
title: information-set cleanup lemma, multi-sub-epoch scaling barrier closing S40801(b.1), and sharpened unconditional single-Pauli drop m^(3/10) at small-drop stages (corrects S40961, partly NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S35821, S36660, S36780, S37384, S37385, S37700, S37880, S40686, S40722, S40800]
assumes: []
concludes: []
related: [S37820, S40726, S40801, S40803, S40961]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md, attacks/round62-dicke-beyond-32-25/17-referee-15.md]
referees: []
superseded_by:
tags: [W-state, product, restriction, support-collapse, local-uncertainty, barrier, second-layer, NORM-BASED, round62]
lean:
statement_sha: 6b6bc47fc4a30117
---

## Statement

- (a) *(Information-Set Cleanup Lemma; pure linear algebra, non-NORM-BASED.)* Let $A$ be a finite coordinate set, $C \subseteq A$, and $V, W \le \mathbb F_2^A$ linear subspaces with $\widetilde{\Delta}(V; C) := \dim \pi_{A \setminus C}(V)$. For any information set $I \subseteq A$ of $W$ (so $\pi_I|_W : W \to \mathbb F_2^I$ is an isomorphism), putting $A' := A \setminus I$ and $V' := \pi_{A'}((V + W) \cap \{v \in \mathbb F_2^A : v_I = 0\})$,
  $$\widetilde{\Delta}(V'; C \cap A') \ \le \ \widetilde{\Delta}(V; C) + \dim \pi_I(V \cap \mathbb F_2^C) \ \le \ \widetilde{\Delta}(V; C) + |I \cap C|.$$
  Consequently, starting from any decomposition $T^{(0)}$ on $A^*_0 \sqcup R$ with fixed covers $C_w := C(\pi_{A^*_0}(V_w^{(0)}))$ and iterating $q$ sub-epochs $s = 1, \dots, q$ — where sub-epoch $s$ applies $r_s$ consecutive R5 moves $\Phi_{Q_j}$ ($1 \le j \le r_s$, each projecting by $\frac{I - \lambda_j Q_j}{2}$ and restricting two active block-$A$ coordinates to $0$), leaving active block-$A$ coordinate set $B^{(s)} \subseteq A^*_{s-1}$, and then sets $W^{(s)} := \mathrm{span}\{\pi_{B^{(s)}}(X(Q_j)) : 1 \le j \le r_s\} \le \mathbb F_2^{B^{(s)}}$, chooses an information set $I_s \subseteq B^{(s)}$ of $W^{(s)}$, and restricts $I_s$ to $0$ (leaving $A^*_s := B^{(s)} \setminus I_s$) — every surviving image $w^{(q)}$ of $w \in T^{(0)}$ (arbitrarily entangled with $R$, with joint direction space $V_w^{(q)}$ on $A^*_q \sqcup R$) obeys
  $$\widetilde{\Delta}\big(\pi_{A^*_q}(V_w^{(q)});\, C_w \cap A^*_q\big) \ \le \ |(I_1 \cup \dots \cup I_q) \cap C_w|.$$
- (b) *(Multi-sub-epoch pass, invariant scaling barrier, and Sym-TDAC invariance; NORM-BASED in (1).)*
  1. There exist absolute constants $C_0, C > 0$ such that for any zero-sum-free decomposition $T$ of $W_a \otimes \Phi$ ($a \ge 32$, $\Phi \ne 0$, $g = \chi(\Phi) \ge 1$, $|T| = K \le \frac{a g}{160}$, $S_{\mathrm{dim}} := \sum_{w \in T} \pi_w^A \ge 1$), restricting a support-collapsing set $S$ of size $\lfloor a/4 \rfloor$ ([[S40686]]) plus $H = \{i \in A \setminus S : d_i^{(C)} > 36 S_{\mathrm{dim}}/a\}$ ($|H| < a/12$) and running $Q_{\max} := \min\{\lfloor \frac{a}{8 r} \rfloor,\, \lfloor \frac{a^3 g^2}{K^2 S_{\mathrm{dim}}} 2^{-C_0\sqrt{\log_2(2 a g)}} \rfloor - 2\}$ cleaned-up sub-epochs of $r = \lfloor \frac{a g}{160 K} \rfloor \ge 1$ moves each via [[S40800]](a) removes from the single decomposition $T$ (without re-optimization) at least $\min\big(\frac{a^{5/2} g^{3/2}}{K^{3/2}\sqrt{S_{\mathrm{dim}}}},\, \frac{a^4 g^3}{K^3 S_{\mathrm{dim}}}\big)\, 2^{-C\sqrt{\log_2(2 a g)}}$ terms whenever $Q_{\max} \ge 1$. However, for any initial restriction size $s > 0$ and total cleaned-up moves $T_{\mathrm{moves}} \ge r$, the per-coordinate gain over $s + 3 T_{\mathrm{moves}}$ spent coordinates obeys the exact AM-GM invariant ceiling $\frac{p_0^{3/2}}{\sqrt{S_{\mathrm{dim}}}} \cdot \frac{\sqrt{s\, T_{\mathrm{moves}}}}{s + 3 T_{\mathrm{moves}}} \le \frac{p_0^{3/2}}{2\sqrt{3}\sqrt{S_{\mathrm{dim}}}}$ ($p_0 \asymp a g / K$), which balances Move 1 ($\frac{S_{\mathrm{dim}}}{K^{3/2}}$) at the exact [[S37700]] rate $\frac{a g}{K^{3/2}}$ ($m^{6/5}$ at layer 2).
  2. *(Pure algebra.)* For any partition $A = A' \sqcup S$ and any Clifford operator $I_{A'} \otimes C_{S \cup R}$ acting trivially on $A'$, every stabilizer state $w$ on $A \sqcup R$ satisfies $\pi_{A'}(V_{(I_{A'} \otimes C_{S \cup R}) w}) = \pi_{A'}(V_w)$ identically. Thus applying `Sym-TDAC` ([[S40722]]) on $A'$ with $R_{\mathrm{new}} = S \cup R$ preserves the uncollapsed support projections $\pi_{A'}(V_w)$ rather than the collapsed kernels $V_{w, S}^A$, and cannot bypass [[S40801]](b.2)'s $Z_S^{z_w}$ barrier without restricting $S$.
- (c) *(Sharpened unconditional single-Pauli heavy cluster at small-drop stages; NORM-BASED via [[S37384]] and [[S40800]].)* There exist absolute constants $C_0, C > 0$ such that for every integer $m \ge 1$ and every nonzero vector $\Phi$ on a disjoint register ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$) satisfying $K \le (m^3 g)^{4/13} 2^{-C_0\sqrt{\log_2(2 m g)}}$: for at least $\lceil \frac{1}{2}\lfloor m/4 \rfloor \rceil \ge 1$ stages $a_i = m - 2i$ ($0 \le i < \lfloor m/4 \rfloor$), the 2-coordinate drop satisfies $G_i := \chi(W_{a_i}\otimes\Phi) - \chi(W_{a_i - 2}\otimes\Phi) \le \frac{16 K}{m}$, every optimal decomposition $T$ of $W_{a_i} \otimes \Phi$ satisfies $\max_{w \in T} \pi_w^A \le \frac{K^{3/2}}{m} 2^{C\sqrt{\log_2(2 m g)}}$, and there exists $S \subseteq A$ of size $\lfloor a_i / 2 \rfloor$ yielding a zero-sum-free restricted decomposition $T''$ of $W_{A \setminus S} \otimes \Phi$ ($|T''| \le K$) in which some single Hermitian Pauli operator on $(A \setminus S) \cup R$ whose $X$-part has at least two ones in $A \setminus S$ fixes at least
  $$\frac{m^2 g}{K^{9/4}}\, 2^{-C\sqrt{\log_2(2 m g)}}$$
  terms of $T''$. In particular, at layer 2 ($g = \lceil m/2 \rceil$, $K = m^{6/5}$) this gives an unconditional single-Pauli cluster of size $m^{3/10 - o(1)}$ (strictly upgrading [[S40801]](a)'s $m^{4/15 - o(1)}$ everywhere below $(m^3 g)^{4/13} = m^{16/13}$), and at layer 3 ($g = \gamma(m, m) \ge m^{6/5 - o(1)}$ by [[S37385]], $K = m^{32/25}$) gives $m^{8/25 - o(1)}$ (upgrading $m^{23/75 - o(1)}$).

## Description

Corrected replacement for [[S40961]] (`17-referee-15.md` §2.2). Fixes a Statement precision bug in the entangled R5 iteration clause of [[S40961]](a), which defined $W^{(s)} = \mathrm{span}\{\pi_{A^*_{s-1}}(X(Q_j))\}$ over the *pre-sub-epoch* coordinate set $A^*_{s-1}$: because R5 moves $1, \dots, j-1$ delete two coordinates each, $Q_j$ acts only on the remaining coordinates (so $\pi_{A^*_{s-1}}(X(Q_j))$ is undefined for $j \ge 2$), and an information set of $W^{(s)}$ inside $A^*_{s-1}$ could intersect coordinates already deleted during sub-epoch $s$. Defining $B^{(s)} \subseteq A^*_{s-1}$ as the active block-$A$ coordinates surviving all $r_s$ R5 deletions of sub-epoch $s$, setting $W^{(s)} := \mathrm{span}\{\pi_{B^{(s)}}(X(Q_j)) : 1 \le j \le r_s\} \le \mathbb F_2^{B^{(s)}}$, and taking $I_s \subseteq B^{(s)}$ makes every projection well-defined, keeps $I_1, \dots, I_q$ pairwise disjoint from both each other and all R5 deletions, and yields the exact bound $\widetilde{\Delta}(\pi_{A^*_q}(V_w^{(q)}); C_w \cap A^*_q) \le |(I_1 \cup \dots \cup I_q) \cap C_w|$. Also adds [[S37385]] to `uses` for the layer-3 specialization in (c). All mathematics of (a)–(c) is independently verified.

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.2 (Theorem 1.2).
- `attacks/round62-dicke-beyond-32-25/17-referee-15.md`, Section 2.2.

## History

- 2026-11-25 created in round 62 by referee 17 as corrected replacement for [[S40961]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
