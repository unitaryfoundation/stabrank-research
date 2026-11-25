---
id: S41440
aliases: [S41440]
kind: theorem
title: Exact stabilizer-code capture laws for W-towers, pure Dicke states, and T^(x)n, plus sharpened multi-code hull capture of W_m
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S2300, S4090, S4300, S41160]
assumes: []
concludes: []
related: [S0062, S3796, S39060, S41321, S41441, S41442, S41443, S41444]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: []
superseded_by: S41560
tags: [stabilizer-code, capture, W-state, W-tower, Dicke, magic-state, T-state, multi-code-hull, non-NORM-BASED, round62]
lean:
statement_sha: eb7dece03a31149e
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
  which is exact at $k_0 = 0$ ($m \ge 3$, [[S39060]](ii)), recovers [[S41321]](a) at $J = 1$, and is sharp up to $+\frac{5}{4}$ per block via product computational-flat codes $\left(\frac{\lfloor k_0/J \rfloor + 1}{m}\right)^J$.
- **(b) (Stabilizer-code capture of pure Dicke states $D^n_k$.)** For all integers $n \ge 2$, $1 \le k \le n - 1$, $k_* := \min(k, n - k)$, $c := k_*/n \in (0, \frac{1}{2}]$, and $0 \le k_0 \le n$,
  $$\kappa\big(k_0,\, |\hat D^n_k\rangle\big) \ \le\ \frac{1}{\binom{n}{k_*}} \inf_{y \in (0, 1)} \left(\frac{1 + y}{y(1 - y)}\right)^{k_*} (1 + y)^{k_0} \ \le\ \frac{\big(e\frac{k_0}{k_*} + 3 + 2\sqrt 2\big)^{k_*}}{\binom{n}{k_*}} \ \le\ \left(\frac{e k_0 + (3 + 2\sqrt 2) k_*}{n}\right)^{k_*}.$$
  Moreover, whenever $c \ge c^* := 1 - \frac{1}{\sqrt 2}$,
  $$\kappa\big(k_0,\, |\hat D^n_k\rangle\big) \ \le\ \sqrt{8 n c(1 - c)}\, 2^{-(1 - H_2(c)) n}\,\big(2(1 - c)\big)^{k_0}.$$
- **(c) (Exact stabilizer-code capture of $T^{\otimes n}$.)** For every unit vector $|\hat\Phi\rangle$ on a disjoint qubit set $R$ and every integer $k_0 \ge 0$, $\kappa(k_0, |T\rangle \otimes |\hat\Phi\rangle) \le \max\!\big(\cos^2(\frac{\pi}{8})\,\kappa(k_0, |\hat\Phi\rangle),\, \kappa(k_0 - 1, |\hat\Phi\rangle)\big)$ (omitting the second term at $k_0 = 0$). Consequently, for every integer $n \ge 1$ and every $0 \le k_0 \le n$,
  $$\kappa\big(k_0,\, |T\rangle^{\otimes n}\big) \ =\ \cos^{2(n - k_0)}\!\left(\frac{\pi}{8}\right).$$
- **(d) (Multi-code hull capture of $W_m$ and orthogonal residual.)** For every integer $m \ge 1$ and every set $S$ of $r \ge 2$ stabilizer states on $m$ qubits, [[S41160]](1) code merging at threshold $(2r)^{-1}$ yields stabilizer codes $\mathcal C_1, \dots, \mathcal C_p$ ($p \le r$) whose hull $U := \mathrm{span}(\bigcup_{a=1}^p \mathcal C_a) \supseteq V := \mathrm{span}(S)$ satisfies
  $$\mathrm{cap}_r(\hat W_m) \ \le\ \big\|P_U |\hat W_m\rangle\big\|_2^2 \ \le\ \frac{4(r - 1)\log_2(2r) + \frac{9}{2}}{m} \ <\ \frac{4 r \log_2(2r)}{m},$$
  strictly sharpening [[S0062]] by replacing $\log_2 m$ with $\log_2(2r)$ whenever $r \ll m$. Whenever $\|P_V |\hat W_m\rangle\|_2^2 < 1$, the unit residual $|\eta_S\rangle := P_{V^\perp}|\hat W_m\rangle / \|P_{V^\perp}|\hat W_m\rangle\|_2$ satisfies $\langle \eta_S | s \rangle = 0$ for all $s \in S$ and $F_S(|\eta_S\rangle) \le \frac{\mathrm{cap}_{r+1}(\hat W_m)}{1 - \mathrm{cap}_r(\hat W_m)}$ (and whenever $\|P_U|\hat W_m\rangle\|_2^2 < 1$, $|\eta_U\rangle := P_{U^\perp}|\hat W_m\rangle / \|P_{U^\perp}|\hat W_m\rangle\|_2$ satisfies $\langle \eta_U | U \rangle = 0$ and $F_S(|\eta_U\rangle) \le \frac{(\sqrt{9/(4m)} + \|P_U|\hat W_m\rangle\|_2)^2}{1 - \|P_U|\hat W_m\rangle\|_2^2}$).

## Description

Generalizes [[S41321]](a)'s linear-in-$k_0$ stabilizer-code capture of $W_m$ to arbitrary $W$-state tensor products $W_{m_1} \otimes \cdots \otimes W_{m_J}$, all pure Dicke states $D^n_k$, all magic tensor powers $T^{\otimes n}$, and multi-code hulls of $W_m$. Whereas the generic extent bound [[S2300]](1) gives $\kappa(k_0, \hat\Psi) \le 2^{k_0} F_S(\Psi)$ (which becomes vacuous once $k_0 \ge L_\Psi$), clauses (a)–(b) stay exponentially small in $J$ or $k_*$ even for **exponential-dimension** stabilizer codes ($k_0 = 0.05 Jm$ or $k_0 = 0.02 n$!), and clause (c) determines $\kappa(k_0, |T\rangle^{\otimes n})$ **exactly** (improving $2^{k_0}\cos^{2n}(\pi/8)$ by $4.38\times$ in $k_0$, since $\cos^{-2}(\pi/8) \approx 1.1716$ vs $2$).

Proof ideas (purely geometric/combinatorial, **non-NORM-BASED** — no [[S2303]]/extent/Lemma Q):
- (a) For a code $\mathcal C$ on $C \cup R$ of dimension $2^k$, slice by $x \in A_C = \pi_C(A)$ ($\dim A_C = d_C$) and cosets of $U_C = X_C(H_{\mathcal C})$ ($\dim U_C = u_C$, $\Delta_C := d_C - u_C \ge 0$). The kernel $\ker(X_C)$ projects at every $x \in A_C$ onto a stabilizer code $\mathcal C_R^{(x)}$ on $R$ of dimension $2^{k - \Delta_C}$ (proving $0 \le \Delta_C \le k$), coset norms are invariant under $U_C$, and affine independence of $\Lambda_1(C)$ yields $2^{-u_C}\sum_\ell N_\ell^2 \le \Delta_C + \frac{(u_C + 1)^2}{2^{u_C}} \le \Delta_C + \frac{9}{4}$.
- (b) Coset Cauchy–Schwarz plus the RREF pivot bound [[S4090]](1) gives $2^{-u}\sum_\ell N_\ell^2 \le x^{-k} y^{-k}(\frac{(1+x)(1+y)}{2})^u (1+y)^{k_0}$; choosing $x = \frac{1-y}{1+y}$ eliminates $u$ identically, and an exact 5-line strict-convexity proof for $H(u_0) = a\frac{a+u_0}{a-u_0}e^{-u_0}$ ($a = 1 + \sqrt 2$) yields the clean closed form $(e k_0/k_* + 3 + 2\sqrt 2)^{k_*}/\binom{n}{k_*}$ (exact at $k_0 = 0$, matching [[S4300]](1)). For $c \ge c^*$, $x = y = \frac{c}{1-c}$ gives the second branch.
- (c) Single-qubit stabilizer group classification ($|\mathrm{im}\,\pi_1| \in \{1, 2, 4\}$) with the exact $\frac{\cos(\pi/8)+\sin(\pi/8)}{\sqrt 2} = \cos(\pi/8)$ decomposition in the $|\mathrm{im}\,\pi_1| = 4$ anticommuting case; equality is attained by $(\mathbb C^2)^{\otimes k_0} \otimes |+\rangle^{\otimes(n-k_0)}$.
- (d) Code merging [[S41160]](1) at threshold $(2r)^{-1}$ gives $\|P_U \hat W_m\|_2^2 \le 2\sum_a \|P_{\mathcal C_a}\hat W_m\|_2^2 \le \frac{4(r-1)\log_2(2r)+9/2}{m}$ by (a).

Together with [[S41441]], clauses (a)–(b) power the Wave-5 breakthroughs [[S41442]], [[S41443]], and [[S41444]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
