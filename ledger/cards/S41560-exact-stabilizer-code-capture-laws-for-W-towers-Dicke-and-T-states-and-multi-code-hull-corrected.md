---
id: S41560
aliases: [S41560]
kind: theorem
title: Exact stabilizer-code capture laws for W-towers, pure Dicke states, and T^(x)n, plus sharpened multi-code hull capture of W_m (corrects S41440)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S2300, S4090, S4300, S41160]
assumes: []
concludes: []
related: [S0062, S3796, S4550, S39060, S41321, S41440, S41441, S41442, S41443, S41444]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md, attacks/round62-dicke-beyond-32-25/30-referee-27.md]
referees: []
superseded_by: S42215
tags: [stabilizer-code, capture, W-state, W-tower, Dicke, magic-state, T-state, multi-code-hull, non-NORM-BASED, round62]
lean:
statement_sha: 386103b490a22364
---

## Statement

For any unit vector $|\hat\Psi\rangle \in (\mathbb C^2)^{\otimes n}$ and any integer $k_0 \ge 0$, define its **$2^{k_0}$-dimensional stabilizer-code capture**
$$\kappa(k_0, \hat\Psi) \ :=\ \max\Big\{\big\|P_{\mathcal C}|\hat\Psi\rangle\big\|_2^2 \ :\ \mathcal C \subseteq (\mathbb C^2)^{\otimes n} \text{ stabilizer code with } \dim \mathcal C \le 2^{k_0}\Big\}.$$
Then:
- **(a) (Multiplicative $W$-contraction law for stabilizer codes.)** For every integer $m \ge 1$, every unit vector $|\hat\Phi\rangle$ on a finite qubit set $R$ disjoint from $C$ ($|C| = m$), and every integer $k_0 \ge 0$,
  $$\kappa\big(k_0,\, |\hat W_m\rangle_C \otimes |\hat\Phi\rangle_R\big) \ \le\ \max_{0 \le \Delta \le k_0} \frac{\Delta + \frac{9}{4}}{m}\,\kappa\big(k_0 - \Delta,\, |\hat\Phi\rangle_R\big).$$
  Consequently, for all integers $J \ge 1$, $m_1, \dots, m_J \ge 1$, and $k_0 \ge 0$,
  $$\kappa\big(k_0,\, |\hat W_{m_1}\rangle \otimes \cdots \otimes |\hat W_{m_J}\rangle\big) \ \le\ \max_{\substack{\Delta_1, \dots, \Delta_J \ge 0 \\ \Delta_1 + \dots + \Delta_J \le k_0}} \prod_{r=1}^J \frac{\Delta_r + \frac{9}{4}}{m_r},$$
  and in particular for uniform $W_m^{\otimes J}$,
  $$\kappa\big(k_0,\, |\widehat{W_m^{\otimes J}}\rangle\big) \ \le\ \left(\frac{\frac{k_0}{J} + \frac{9}{4}}{m}\right)^J,$$
  which is exact at $k_0 = 0$ ($m \ge 3$, [[S39060]](ii)), recovers [[S41321]](a) at $J = 1$, and is sharp up to $+\frac{5}{4}$ per block for all $0 \le k_0 \le J(m - 1)$ via product computational-flat codes achieving $\left(\frac{\lfloor k_0/J \rfloor + 1}{m}\right)^J$.
- **(b) (Stabilizer-code capture of pure Dicke states $D^n_k$.)** For all integers $n \ge 2$, $1 \le k \le n - 1$, $k_* := \min(k, n - k)$, $c := k_*/n \in (0, \frac{1}{2}]$, and $0 \le k_0 \le n$,
  $$\kappa\big(k_0,\, |\hat D^n_k\rangle\big) \ \le\ \frac{1}{\binom{n}{k_*}} \inf_{y \in (0, 1)} \left(\frac{1 + y}{y(1 - y)}\right)^{k_*} (1 + y)^{k_0} \ \le\ \frac{\big(e\frac{k_0}{k_*} + 3 + 2\sqrt 2\big)^{k_*}}{\binom{n}{k_*}} \ \le\ \left(\frac{e k_0 + (3 + 2\sqrt 2) k_*}{n}\right)^{k_*}.$$
  Moreover, whenever $c \ge c^* := 1 - \frac{1}{\sqrt 2}$,
  $$\kappa\big(k_0,\, |\hat D^n_k\rangle\big) \ \le\ \sqrt{8 n c(1 - c)}\, 2^{-(1 - H_2(c)) n}\,\big(2(1 - c)\big)^{k_0}.$$
- **(c) (Single-qubit $T$-contraction law and exact stabilizer-code capture of $T^{\otimes n}$.)** For every unit vector $|\hat\Phi\rangle$ on a disjoint qubit set $R$ and every integer $k_0 \ge 0$, $\kappa(k_0, |T\rangle \otimes |\hat\Phi\rangle) \le \max\!\big(\cos^2(\frac{\pi}{8})\,\kappa(k_0, |\hat\Phi\rangle),\, \kappa(k_0 - 1, |\hat\Phi\rangle)\big)$ (omitting the second term at $k_0 = 0$). Consequently (recovering [[S4550]] at $\phi = T$), for every integer $n \ge 1$ and every $0 \le k_0 \le n$,
  $$\kappa\big(k_0,\, |T\rangle^{\otimes n}\big) \ =\ \cos^{2(n - k_0)}\!\left(\frac{\pi}{8}\right).$$
- **(d) (Multi-code hull capture of $W_m$ and orthogonal residual.)** For every integer $m \ge 1$ and every set $S$ of $r \ge 2$ stabilizer states on $m$ qubits, [[S41160]](1) code merging at threshold $(2r)^{-1}$ yields stabilizer codes $\mathcal C_1, \dots, \mathcal C_p$ ($p \le r$) whose hull $U := \mathrm{span}(\bigcup_{a=1}^p \mathcal C_a) \supseteq V := \mathrm{span}(S)$ satisfies
  $$\big\|P_V |\hat W_m\rangle\big\|_2^2 \ \le\ \big\|P_U |\hat W_m\rangle\big\|_2^2 \ \le\ \frac{4(r - 1)\log_2(2r) + \frac{9}{2}}{m} \ <\ \frac{4 r \log_2(2r)}{m},$$
  and hence
  $$\mathrm{cap}_r(\hat W_m) \ \le\ \frac{4(r - 1)\log_2(2r) + \frac{9}{2}}{m} \ <\ \frac{4 r \log_2(2r)}{m},$$
  strictly sharpening [[S0062]] by replacing $\log_2 m$ with $\log_2(2r)$ whenever $r \ll m$. Whenever $\|P_V |\hat W_m\rangle\|_2^2 < 1$, the unit residual $|\eta_S\rangle := P_{V^\perp}|\hat W_m\rangle / \|P_{V^\perp}|\hat W_m\rangle\|_2$ satisfies $\langle \eta_S | s \rangle = 0$ for all $s \in S$ and
  $$F_S(|\eta_S\rangle) \ \le\ \frac{\mathrm{cap}_{r+1}(\hat W_m) - \|P_V |\hat W_m\rangle\|_2^2}{1 - \|P_V |\hat W_m\rangle\|_2^2} \ \le\ \frac{\mathrm{cap}_{r+1}(\hat W_m)}{1 - \|P_V |\hat W_m\rangle\|_2^2}$$
  (and hence $F_S(|\eta_S\rangle) \le \frac{\mathrm{cap}_{r+1}(\hat W_m)}{1 - \mathrm{cap}_r(\hat W_m)}$ whenever $\mathrm{cap}_r(\hat W_m) < 1$); and whenever $\|P_U|\hat W_m\rangle\|_2^2 < 1$, $|\eta_U\rangle := P_{U^\perp}|\hat W_m\rangle / \|P_{U^\perp}|\hat W_m\rangle\|_2$ satisfies $\langle \eta_U | U \rangle = 0$ and $F_S(|\eta_U\rangle) \le \frac{(\sqrt{9/(4m)} + \|P_U|\hat W_m\rangle\|_2)^2}{1 - \|P_U|\hat W_m\rangle\|_2^2}$.

## Description

Corrected replacement for [[S41440]]. All core mathematical proofs of (a)–(d) in Line 27 are sound and non-NORM-BASED; Referee 30 caught and repaired three Statement defects:
1. **(d) Quantifier bug:** [[S41440]](d) wrote $\mathrm{cap}_r(\hat W_m) \le \|P_U |\hat W_m\rangle\|_2^2$ inside the universal quantifier over every set $S$ of $r$ stabilizer states — false for $S = \{|0^m\rangle, |1^m\rangle\}$ ($m \ge 3$), where $\|P_U |\hat W_m\rangle\|_2^2 = 0 < \frac{9}{4m} \le \mathrm{cap}_2(\hat W_m)$. Replaced with $\|P_V |\hat W_m\rangle\|_2^2 \le \|P_U |\hat W_m\rangle\|_2^2 \le \dots$ followed by taking the maximum over $S$ to bound $\mathrm{cap}_r(\hat W_m)$.
2. **(d) Division-by-zero edge case:** [[S41440]](d) asserted $F_S(|\eta_S\rangle) \le \frac{\mathrm{cap}_{r+1}(\hat W_m)}{1 - \mathrm{cap}_r(\hat W_m)}$ whenever $\|P_V |\hat W_m\rangle\|_2^2 < 1$, which divides by zero whenever $\mathrm{cap}_r(\hat W_m) = 1$ (e.g. $m = 4, r = 2, S = \{|0^4\rangle, |1^4\rangle\}$). Replaced with the sharper, everywhere-defined bound $\frac{\mathrm{cap}_{r+1}(\hat W_m) - \|P_V |\hat W_m\rangle\|_2^2}{1 - \|P_V |\hat W_m\rangle\|_2^2}$ (implying $\frac{\mathrm{cap}_{r+1}(\hat W_m)}{1 - \mathrm{cap}_r(\hat W_m)}$ whenever $\mathrm{cap}_r(\hat W_m) < 1$).
3. **(a) Sharpness range & (c) [[S4550]] attribution:** Restricts the computational-flat sharpness witness $\left(\frac{\lfloor k_0/J \rfloor + 1}{m}\right)^J$ in (a) to $0 \le k_0 \le J(m - 1)$ (for $k_0 > J(m - 1)$ the expression exceeds $1$), and explicitly notes in (c) that the $T^{\otimes n}$ equality recovers [[S4550]] while the general 1-qubit contraction $\kappa(k_0, |T\rangle \otimes |\hat\Phi\rangle)$ against arbitrary $|\hat\Phi\rangle$ is new.

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1 (Theorem 1.1).
- `attacks/round62-dicke-beyond-32-25/30-referee-27.md`, Section 2.1.

## History

- 2026-11-25 created in round 62 by referee 30 as corrected replacement for S41440.
- 2026-12-02 refereed independently (agent E, PR 40): `attacks/auto-S41560-referee-code-capture/02-referee-b-c.md`, (b) and (c) Correct; `01-referee-a-d.md`, (a) and (d) Fixable gap (minor): every inequality holds, but the remark "sharp up to $+\frac54$ per block" in (a) is exact only when $J\mid k_0$ (gap $\{k_0/J\}+\frac54$, e.g. $J=2$, $k_0=1$), and "strictly sharpening S0062 whenever $r\ll m$" in (d) holds only for $r\le2m^{2/3}$ (fails at $m=2^{30}$, $r=2^{25}$). Deprecated, superseded by S42215, which drops the two remarks.
