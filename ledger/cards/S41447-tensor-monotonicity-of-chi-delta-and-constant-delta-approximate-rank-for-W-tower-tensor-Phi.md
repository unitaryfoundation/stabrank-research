---
id: S41447
aliases: [S41447]
kind: theorem
title: Tensor monotonicity of chi_delta and constant-delta approximate stabilizer rank upgrade for W_m^(x)J tensor Phi (NORM-BASED in b)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S2300, S2305, S39060, S4300, S41560, S41441, S41444]
assumes: []
concludes: []
related: [S41203, S41320, S41443]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [approximate-rank, constant-delta, tensor-monotonicity, W-tower, magic-state, Dicke, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 7dd2d8e8619a231f
---

## Statement

- **(a) (Tensor monotonicity of approximate stabilizer rank, non-NORM-BASED.)** For all nonzero vectors $A$ on $C$ and $B$ on a disjoint qubit set $R$, and every $\delta \in [0, 1)$, $\chi_\delta(\hat A \otimes \hat B) \ge \chi_\delta(\hat B)$.
- **(b) (Constant-$\delta$ approximate rank of $W_m^{\otimes J} \otimes \Phi$, NORM-BASED.)** For every $\delta \in [0, 1)$ ($\gamma := 1 - \delta^2$), all integers $J, m$ with $m \ge \max(16 J, 256)$ and $J \ge 32\log_2(2048 (Jm)^2 / \gamma^2)$, and every nonzero vector $\Phi$ on a disjoint qubit set $R$ with fidelity deficit $L_\Phi = \log_2(1/F_S(\Phi))$ satisfying
  $$200\log_2(2Jm) + 16\log_2\!\left(\frac{64}{\gamma}\right) + 200 \ \le\ L_\Phi \ \le\ Jm,$$
  $$\chi_\delta\big(\widehat{W_m^{\otimes J} \otimes \Phi}\big) \ \ge\ 2^{-16}\,\frac{\sqrt{Jm}\, L_\Phi^{3/2}}{\log_2(2Jm)}.$$
  In particular, for every fixed $\beta \in (\frac{5}{9}, 1)$ and $\delta \in [0, 1)$, taking $J = \lfloor m/16 \rfloor$ ($N_1 = Jm = \Theta(m^2)$), $n = \lfloor N_1^\beta \rfloor$, and $N = N_1 + n$:
  $$\chi_\delta\big(\widehat{W_m^{\otimes J} \otimes T^{\otimes n}}\big) \ =\ \Omega_{\beta, \delta}\!\left(\frac{N^{\frac{1 + 3\beta}{2}}}{\log N}\right), \qquad \chi_\delta\big(\widehat{W_m^{\otimes J} \otimes D^n_{\lfloor n/4 \rfloor}}\big) \ =\ \Omega_{\beta, \delta}\!\left(\frac{N^{\frac{1 + 3\beta}{2}}}{\log N}\right).$$

## Description

Upgrades [[S41203]](b)–(c) from exact stabilizer rank $\chi$ to **all constant $\delta \in [0, 1)$** approximate stabilizer rank $\chi_\delta$ (even down to $\gamma = 1 - \delta^2 = 1/\mathrm{poly}(Jm)$) while simultaneously **eliminating** [[S41203]]'s $\frac{1}{2J+1}$ exponent loss (achieving clean exponents $\frac{1}{2}, \frac{3}{2}$ in $Jm$ and $L_\Phi$ with explicit $\delta$-independent constant $2^{-16}$).

Proof idea:
- **(a)** Simple weighted averaging over $x \in \mathrm{supp}(\hat A)$ of the squared $\ell_2$-approximation error $\sum_x \|\hat A(x)|\hat B\rangle - \sum_{t \in T} c_t |t(x, \cdot)\rangle\|_2^2 \le \delta^2$ selects a slice $x$ achieving $\chi_\delta(\hat B) \le |T|$ (completely **non-NORM-BASED**).
- **(b)** Combines (a) with [[S2305]](2) to bootstrap $K \ge \chi_\delta(\hat\Phi) \ge \frac{L_\Phi^2}{200\ell}$, sets $g := \lfloor \frac{L_\Phi^2}{200\ell} \rfloor$, and applies the Perturbed Multi-Block Shell Reduction Lemma from [[S41444]] (with $M_0 = (Jm)^2$ and target $|\hat\Phi\rangle_R$, using the generic code-capture bound $\kappa(k_0, \hat\Phi) \le 2^{k_0 - L_\Phi}$ from [[S2300]](1) at $q_0 = \lfloor L_\Phi/(8\ell) \rfloor$). The $T^{\otimes n}$ and $D^n_{\lfloor n/4 \rfloor}$ corollaries follow directly from [[S39060]](iii) and [[S4300]](3).

**NORM-BASED** in (b) (via [[S2300]](1), [[S2305]], [[S41441]]/[[S41444]]); clause (a) is **non-NORM-BASED**.

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.6 (Theorem 1.6).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
