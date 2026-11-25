---
id: S40960
aliases: [S40960]
kind: proposition
title: staircase dense-junk barrier - near-optimal linearly independent decompositions of W_m and W_a (x) W_b (x) Phi_0 violate constant-floor BJ, SC(eta), and sparse-cover dense-junk with no log blowup (partly NORM-BASED in (c))
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0314, S36780, S37385, S40800, S40803, S40841]
assumes: []
concludes: []
related: [S0319, S35863, S36060, S40410, S40726, S40802, S40804]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md]
referees: []
superseded_by: S41040
tags: [W-state, second-layer, junk-excess, coordinate-support, barrier, construction, staircase, round62, NORM-BASED]
lean:
statement_sha: b77d9dd3b525578c
---

## Statement

For a stabilizer state $w$ with support $A_w = a_w + V_w$ ([[S36780]]) on disjoint blocks $A, R$, write $I_w^A := \{i \in A : e_i \in \pi_A(A_w)\}$, $\pi_w^A := \dim \pi_A(V_w)$, $\Delta_w^A := \pi_w^A - \max(|I_w^A| - 1, 0)$, $C(\pi_A(V_w)) := \{i \in A : \exists v \in \pi_A(V_w),\, v_i = 1\}$, and for $C \subseteq A$, $\widetilde{\Delta}_w^A(C) := \dim \pi_{A \setminus C}(\pi_A(V_w))$.
- (a) *(Layer-1 staircase construction; pure linear algebra.)* For every integer $a \ge 16$ and every integer $2 \le d \le \lfloor a / 6 \rfloor$:
  1. there exists a linearly independent (hence zero-sum-free) decomposition $T_A$ of $W_a$ with $\frac{3}{4} a \le |T_A| \le a - 1$ in which at least $\frac{a}{12}$ terms (strictly more than $\frac{1}{12} |T_A|$) simultaneously satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(V_w)| > \frac{a}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for every cover $C \subseteq A$ of size $|C| \le \frac{a}{8}$;
  2. more generally, for every $\epsilon \in (0, 1]$ and every integer $2 \le d \le \min(\lfloor \frac{\epsilon a}{4} \rfloor, \lfloor \frac{a}{6} \rfloor)$, there exists a linearly independent decomposition $T$ of $W_a$ of size $|T| \le (1 + \epsilon)\lceil a/2 \rceil$ in which at least $\frac{\epsilon}{20} |T|$ terms satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(V_w)| > \frac{a}{5}$, and $\widetilde{\Delta}_w^A(C) \ge \frac{d}{4}$ for every $C \subseteq A$ of size $|C| \le \frac{a}{10}$.
- (b) *(Layer-2 and general product near-optimal barrier; pure linear algebra.)* Let $a \ge 16$, $b \ge 4$, $\Phi_0 \ne 0$ on a disjoint register ($g_0 := \chi(\Phi_0) \ge 1$, $K^* := \chi(W_a \otimes W_b \otimes \Phi_0)$), and let $2 \le d \le \lfloor a/6 \rfloor$ be any integer.
  1. For every $\epsilon \in (0, 1]$ with $\epsilon K^* \ge a g_0$, there exists a linearly independent (hence zero-sum-free) decomposition $T^*$ of $W_a \otimes W_b \otimes \Phi_0$ with $K^* \le |T^*| \le (1 + \epsilon) K^*$ in which strictly more than $\frac{\epsilon}{48} |T^*|$ terms simultaneously satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{a}{4}$ (forcing $\frac{1}{|T^*|} \sum_{w \in T^*} |C(\pi_A(V_w))| > \frac{\epsilon}{192} a$), and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for every $C \subseteq A$ of size $|C| \le \frac{a}{8}$. (At additive excess $|T^*| \le K^* + (a - 1) g_0$, at least $\frac{a g_0}{12}$ terms satisfy the same bounds.)
  2. Symmetrically, for $m \ge 32$, $\Phi_0 = 1$, $2 \le d \le \lfloor m/10 \rfloor$, and any $\epsilon \in (0, 1]$ with $\epsilon \gamma(m, m) \ge 2 m$, there exists a linearly independent decomposition $T^*$ of $W_m \otimes W_m$ of size $\le (1 + \epsilon)\gamma(m, m)$ in which at least $\frac{\epsilon}{96} |T^*|$ terms satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{m}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for all $|C| \le \frac{m}{8}$, while at least $\frac{\epsilon}{96} |T^*|$ further terms satisfy $I_w^B = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^B = \pi_w^B \le d - 1$, $|C(\pi_B(V_w))| > \frac{5}{32} m$, and $\widetilde{\Delta}_w^B(C) > \frac{d}{4}$ for all $|C| \le \frac{5}{64} m$.
- (c) *(Unconditional asymptotic barrier against non-exact proofs of [[S40841]] and [[S40803]]; NORM-BASED via [[S37385]].)* For every real $\beta \in [0, \frac{1}{5})$ there exists $m_0(\beta)$ such that for all $m \ge m_0(\beta)$, every $a \in [\lceil m/2 \rceil, m]$, and every integer $2 \le d \le \lfloor a/6 \rfloor$, $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta})\gamma(a, m)$ with strictly more than $\frac{1}{48} m^{-\beta} |T^*|$ terms satisfying $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{a}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for all $|C| \le \frac{a}{8}$. In particular (taking $d = \lfloor a/6 \rfloor$ or $d = \lfloor a^{4/5} \rfloor$), $T^*$ simultaneously violates constant-floor bounded junk excess ([[S40841]], for every $c_{\mathrm{fl}} < \frac{a}{12}$ and $\delta > \beta$), sublinear average support ([[S40803]], for every $\eta > \beta$), and sparse-cover dense-junk bounds ([[S40800]](c), for $|C_w| \le \frac{a}{8}$ and $\delta > \beta$).

## Description

Constructs an elementary, log-free staircase gadget that settles the near-optimal calibration of both constant-floor `BJ` ([[S40841]]) and `SC(\eta)` ([[S40803]]). On $W_a$, partitioning a subset of $A \setminus \{1, \dots, q\}$ into $d$ even blocks $P_1, \dots, P_d$ of size $b = 2\lfloor \frac{a-q}{2d} \rfloor \ge 4$ and replacing each $\delta_{e_i}$ ($1 \le i \le q$) by the exact disjoint-flat staircase $\mathbf 1_{e_i + V_0} - \sum_{k=1}^d \mathbf 1_{e_i + v_k + \mathrm{span}\{v_{k+1}, \dots, v_d\}}$ ($v_j = \mathbf 1_{P_j}$) removes the $\log_2 m$ blowup of [[S40802]](a.2), matches any desired dimension shell $d \in [2, \lfloor a/6 \rfloor]$ (including the `S37384`/`S40726` shell $d = \lfloor a^{4/5} \rfloor$), and defeats every coordinate cover $C$ of size $\le a/8$. Splitting only block $B = B_1 \sqcup B_2$ via $W_A \otimes W_B = W_A \otimes |0_{B_1}\rangle W_{B_2} + W_A \otimes W_{B_1} |0_{B_2}\rangle$ preserves exact linear independence and injects $\Omega(\epsilon K^*)$ dense-junk terms at multiplicative cost $(1 + \epsilon) K^*$ for any $\epsilon \ge a g_0 / K^*$ (unconditionally $\epsilon = m^{-\beta}$ for any $\beta < 1/5$ via [[S37385]]).

Consequence: no argument using only zero-sum-freeness / linear independence and $(1 + m^{-\beta})$-approximate optimality can prove [[S40841]] or [[S40803]]; any proof must genuinely exploit exact optimality (e.g. strict junk-pruning surgery shrinking $|T|$). Parts (a)–(b) are completely non-NORM-BASED; part (c) is NORM-BASED solely via [[S37385]] to guarantee $\gamma(a, m) \ge m^{6/5 - o(1)}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.1 (Proposition 1.1).

## History

- 2026-11-25 created in round 62 (wave 3) by line 15.
