---
id: S41040
aliases: [S41040]
kind: proposition
title: staircase dense-junk barrier (corrects S40960) - near-optimal linearly independent decompositions of W_m and W_a (x) W_b (x) Phi_0 violate constant-floor BJ, SC(eta), and sparse-cover dense-junk with no log blowup (partly NORM-BASED in (c))
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0314, S36780, S37385, S40800, S40841]
assumes: []
concludes: []
related: [S0319, S35863, S36060, S40410, S40726, S40802, S40804, S40960, S40803]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md, attacks/round62-dicke-beyond-32-25/17-referee-15.md]
referees: []
superseded_by:
tags: [W-state, second-layer, junk-excess, coordinate-support, barrier, construction, staircase, round62, NORM-BASED]
lean:
statement_sha: 310171b0a9d598d8
---

## Statement

For a stabilizer state $w$ with support $A_w = a_w + V_w$ ([[S36780]]) on disjoint blocks $A, R$, write $I_w^A := \{i \in A : e_i \in \pi_A(A_w)\}$, $\pi_w^A := \dim \pi_A(V_w)$, $\Delta_w^A := \pi_w^A - \max(|I_w^A| - 1, 0)$, $C(\pi_A(V_w)) := \{i \in A : \exists v \in \pi_A(V_w),\, v_i = 1\}$, and for $C \subseteq A$, $\widetilde{\Delta}_w^A(C) := \dim \pi_{A \setminus C}(\pi_A(V_w))$.
- (a) *(Layer-1 staircase construction; pure linear algebra.)* For every integer $a \ge 16$ and every integer $2 \le d \le \lfloor a / 6 \rfloor$:
  1. there exists a linearly independent (hence zero-sum-free) decomposition $T_A$ of $W_a$ with $\frac{3}{4} a \le |T_A| \le a - 1$ in which at least $\frac{a}{12}$ terms (strictly more than $\frac{1}{12} |T_A|$) simultaneously satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(V_w)| > \frac{a}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for every cover $C \subseteq A$ of size $|C| \le \frac{a}{8}$;
  2. more generally, for every $\epsilon \in (0, 1]$ and every integer $2 \le d \le \min(\lfloor \frac{\epsilon a}{4} \rfloor, \lfloor \frac{a}{6} \rfloor)$, there exists a linearly independent decomposition $T$ of $W_a$ of size $|T| \le (1 + \epsilon)\lceil a/2 \rceil$ in which at least $\frac{\epsilon}{20} |T|$ terms satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(V_w)| > \frac{a}{5}$, and $\widetilde{\Delta}_w^A(C) \ge \frac{d}{4}$ for every $C \subseteq A$ of size $|C| \le \frac{a}{10}$.
- (b) *(Layer-2 and general product near-optimal barrier; pure linear algebra.)* Let $a \ge 16$, $b \ge 4$, $\Phi_0 \ne 0$ on a disjoint register ($g_0 := \chi(\Phi_0) \ge 1$, $K^* := \chi(W_a \otimes W_b \otimes \Phi_0)$), and let $2 \le d \le \lfloor a/6 \rfloor$ be any integer.
  1. For every $\epsilon \in (0, 1]$ with $\epsilon K^* \ge a g_0$, there exists a linearly independent (hence zero-sum-free) decomposition $T^*$ of $W_a \otimes W_b \otimes \Phi_0$ with $K^* \le |T^*| \le (1 + \epsilon) K^*$ in which strictly more than $\frac{\epsilon}{48} |T^*|$ terms simultaneously satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{a}{4}$ (forcing $\frac{1}{|T^*|} \sum_{w \in T^*} |C(\pi_A(V_w))| > \frac{\epsilon}{192} a$), and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for every $C \subseteq A$ of size $|C| \le \frac{a}{8}$. (At additive excess $|T^*| \le K^* + (a - 1) g_0$, without requiring $\epsilon K^* \ge a g_0$, at least $\frac{a g_0}{12}$ terms satisfy the same bounds.)
  2. Symmetrically, for $m \ge 32$, $\Phi_0 = 1$, $2 \le d \le \lfloor m/10 \rfloor$, and any $\epsilon \in (0, 1]$ with $\epsilon \gamma(m, m) \ge 2 m$, there exists a linearly independent decomposition $T^*$ of $W_m \otimes W_m$ of size $\le (1 + \epsilon)\gamma(m, m)$ in which at least $\frac{\epsilon}{96} |T^*|$ terms satisfy $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{m}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for all $|C| \le \frac{m}{8}$, while at least $\frac{\epsilon}{96} |T^*|$ further terms satisfy $I_w^B = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^B = \pi_w^B \le d - 1$, $|C(\pi_B(V_w))| > \frac{5}{32} m$, and $\widetilde{\Delta}_w^B(C) > \frac{d}{4}$ for all $|C| \le \frac{5}{64} m$.
- (c) *(Unconditional asymptotic barrier against non-exact proofs of [[S40841]] and [[S40803]]; NORM-BASED via [[S37385]].)* There exists an absolute constant $C_1 > 0$ such that for every real $\beta \in [0, \frac{1}{5})$ there exists $m_0(\beta)$ with the following property: for all $m \ge m_0(\beta)$, every $a \in [\lceil m/2 \rceil, m]$, and every integer $2 \le d \le \lfloor a/6 \rfloor$, $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta})\gamma(a, m)$ with strictly more than $\frac{1}{48} m^{-\beta} |T^*|$ terms satisfying $I_w^A = \emptyset$, $\lceil d/2 \rceil \le \Delta_w^A = \pi_w^A \le d - 1$, $|C(\pi_A(V_w))| > \frac{a}{4}$, and $\widetilde{\Delta}_w^A(C) > \frac{d}{4}$ for all $|C| \le \frac{a}{8}$. In particular, for every $\beta \in [0, \frac{1}{5})$, $\delta \in (\beta, 1]$, $\eta \in (\beta, 1)$, and fixed $c_{\mathrm{fl}} \ge 0$, there exists $m_1(\beta, \delta, \eta, c_{\mathrm{fl}}) \ge m_0(\beta)$ such that for all $m \ge m_1$, every $a \in [\lceil m/2 \rceil, m]$, and every integer $d \in [\lceil a^{4/5} 2^{C_1\sqrt{\log_2(2 a)}} \rceil, \lfloor a/6 \rfloor]$ (in particular $d = \lfloor a/6 \rfloor$, where $\lceil d/2 \rceil \ge \frac{a - 5}{12}$ also exceeds every floor $c_{\mathrm{fl}} < \frac{a - 5}{12}$), the decomposition $T^*$ simultaneously violates the inequalities of constant-floor bounded junk excess ([[S40841]] at $c_{\mathrm{fl}}$ and $\delta$), sublinear average support ([[S40803]] at $\eta$), and sparse-cover dense-junk ([[S40800]](c) at $\delta$ for every cover assignment with $|C_w| \le \frac{a}{8}$).

## Description

Corrected replacement for [[S40960]] (`17-referee-15.md` §2.1). Parts (a), (b), and the main construction in (c) are completely verified (with the proof clarification that the even-block factors $T_{\mathrm{opt}}(W_{B_1})$ and $T_{\mathrm{opt}}(W_{A_1})$ in (b) are chosen as $W_2$-pair decompositions, guaranteeing disjoint support $\{x_{B_1} \ne 0\}$ / $\{x_{A_1} \ne 0\}$ from $T_1$). Repairs three bugs in the "In particular" clause of [[S40960]](c):
1. **Unconditional shell threshold:** Because [[S37385]] only guarantees $\gamma(a, m) \ge m^{6/5} 2^{-c\sqrt{\log m}}$, the threshold $\frac{a \lceil m/2 \rceil}{16 |T^*|} - \frac{1}{8}$ of [[S40841]] / [[S40800]](c) can be as large as $\Theta(a^{4/5} 2^{+c\sqrt{\log m}}) \gg a^{4/5}$, so taking $d = \lfloor a^{4/5} \rfloor$ is not unconditionally proved to exceed it; replacing $d = \lfloor a^{4/5} \rfloor$ by $d \in [\lceil a^{4/5} 2^{C_1\sqrt{\log_2(2 a)}} \rceil, \lfloor a/6 \rfloor]$ (in particular $d = \lfloor a/6 \rfloor$) ensures $\frac{d}{4} > \frac{a \lceil m/2 \rceil}{16 |T^*|} - \frac{1}{8}$ unconditionally.
2. **Floor arithmetic:** For $a \equiv 1, 2, 3, 4, 5 \pmod{12}$ (e.g. $a = 12r + 5$), $\lceil \lfloor a/6 \rfloor / 2 \rceil = \frac{a - 5}{12} < \frac{a}{12}$, refuting [[S40960]](c)'s "$c_{\mathrm{fl}} < \frac{a}{12}$"; corrected to $c_{\mathrm{fl}} < \frac{a - 5}{12}$ (and any fixed constant $c_{\mathrm{fl}} \ge 0$ for large $m$).
3. **Quantifier order:** With $m_0(\beta)$ depending only on $\beta$, at fixed $m = m_0(\beta)$ the inequalities $\frac{1}{48} m^{-\beta} |T^*| > |T^*|^{1 - \delta}$ and $\frac{1}{192} m^{-\beta} a > a^{1 - \eta}$ fail for $\delta, \eta$ sufficiently close to $\beta$; repaired by introducing $m_1(\beta, \delta, \eta, c_{\mathrm{fl}})$.

Parts (a)–(b) are non-NORM-BASED; part (c) is NORM-BASED solely via [[S37385]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.1 (Proposition 1.1).
- `attacks/round62-dicke-beyond-32-25/17-referee-15.md`, Section 2.1.

## History

- 2026-11-25 created in round 62 by referee 17 as corrected replacement for [[S40960]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
