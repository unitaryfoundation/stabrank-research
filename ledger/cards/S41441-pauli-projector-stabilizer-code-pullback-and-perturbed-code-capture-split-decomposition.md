---
id: S41441
aliases: [S41441]
kind: theorem
title: Pauli-projector stabilizer-code pullback lemma and perturbed code-capture split decomposition engine (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S41200, S41560]
assumes: []
concludes: []
related: [S40920, S41201, S41202, S41442, S41443, S41444, S41447]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [code-merging, stabilizer-code, capture, split-decomposition, approximate-rank, point-rank, NORM-BASED, round62]
lean:
statement_sha: c450b612eb8f702e
---

## Statement

- **(a) (Pauli-Projector Stabilizer-Code Pullback Lemma, non-NORM-BASED.)** Let $\mathcal C \subseteq (\mathbb C^2)^{\otimes n_R}$ be a stabilizer code of dimension $2^k$ and $Q_1, \dots, Q_j \in \mathcal P_R^{\mathrm{signed}}$ any finite sequence of signed Hermitian Paulis ($j \ge 0$) with projectors $P_i := \frac{I_R - Q_i}{2}$. Then $P_1 \cdots P_j(\mathcal C)$ is either $\{0\}$ or a stabilizer code on $R$ of dimension $\le 2^k$. Consequently, for every unit vector $|\Psi_0\rangle \in (\mathbb C^2)^{\otimes n_R}$ and every $k_0 \ge k$,
  $$\big\|P_{\mathcal C} P_j \cdots P_1 |\Psi_0\rangle\big\|_2^2 \ \le\ \kappa(k_0, \Psi_0).$$
- **(b) (Perturbed Code-Capture Split Decomposition, NORM-BASED.)** Let $F, R$ be disjoint finite qubit sets ($|F| = w \ge d \ge 1$, $|R| = n_R \ge 0$), $r \ge 0$ and $M \ge 0$ integers with $K := r + M \ge 2$, $|\Psi_0\rangle \in (\mathbb C^2)^{\otimes n_R}$ a unit vector, and $|\mathcal E_0\rangle \in (\mathbb C^2)^{\otimes n_R}$, $|\mathcal E_{\mathrm{off}}\rangle \in (\mathbb C^2)^{\otimes(F \cup R)}$ arbitrary vectors with $\mathcal E_{\mathrm{off}}(0^w, \cdot) = 0$. Suppose
  $$|0^w\rangle_F \otimes \big(|\Psi_0\rangle_R + |\mathcal E_0\rangle_R\big) \ +\ |\mathcal E_{\mathrm{off}}\rangle_{F \cup R} \ =\ \sum_{j=1}^r a_j |s_j\rangle \ +\ \sum_{t \in S_F} c_t |t\rangle,$$
  where $s_1, \dots, s_r$ and $t \in S_F$ ($|S_F| = M$) are arbitrarily entangled normalized stabilizer states on $F \cup R$ satisfying $\dim \pi_F(\mathrm{supp}\, t) \ge d$ for every $t \in S_F$. For every integer $q_0 \in [2, K]$ satisfying
  $$d \ \ge\ \big\lfloor (4 q_0 - 6)\log_2(2K) \big\rfloor + 1 + 2\left\lfloor \frac{K}{q_0} \right\rfloor,$$
  putting $k_0 := \lfloor (4 q_0 - 6)\log_2(2K) \rfloor$, $\varepsilon := \kappa(k_0, \Psi_0)$, $s := \lfloor K / q_0 \rfloor$, $m_r := \lfloor r / q_0 \rfloor$, $c_s := 2^{s + 2} - 2$, and $E := \|\mathcal E_0\|_2 + c_s \|\mathcal E_{\mathrm{off}}\|_2$, there exists a decomposition $|\Psi_0\rangle_R + |\mathcal E_0\rangle_R = |\alpha\rangle_R + |\beta\rangle_R$ on $R$ such that:
  1. $\mathrm{Re}\langle \Psi_0 | \alpha \rangle \ \le\ (2^{m_r} - 1)\varepsilon + (2^{m_r / 2} - 1)\frac{\sqrt{\varepsilon}}{\sqrt 2 - 1}\, E + 2^{m_r / 2}\sqrt{2 r \varepsilon}\,(1 + E)$ (with $|\alpha\rangle_R = 0$ if $r = 0$);
  2. $\||\beta\rangle_R\|_2 \ \le\ (2K)^{q_0 - 3/2}\, 2^{s - d/2}\,(1 + E) + c_s \|\mathcal E_{\mathrm{off}}\|_2$.

## Description

Upgrades the Split Extent–Error Decomposition [[S41200]] in **two decisive ways simultaneously**:
1. **Exponential-extent elimination:** Instead of upper-bounding the $\alpha$-component by its stabilizer extent $\Lambda_S(\alpha) \le \sqrt{D}\cdot (\cdots)$ (which incurs a huge $D = 2^{k_0}$ factor against $F_S(\Psi_0)$), clause (a) shows that every finite sequence of Pauli projections $P_j \cdots P_1$ generated along Subcase 2b preserves stabilizer-code capture $\|P_{\mathcal C} P_j \cdots P_1 |\Psi_0\rangle\|_2^2 \le \kappa(k_0, \Psi_0)$. Thus the inner product $\mathrm{Re}\langle \Psi_0 | \alpha \rangle$ is controlled directly by $\varepsilon = \kappa(k_0, \Psi_0)$ — enabling exponentially large code dimensions $D = 2^{0.02 N}$ (where $D \cdot F_S$ is astronomically $> 1$!) to still give exponentially small $\varepsilon$ via [[S41440]](a)–(b).
2. **Exact perturbation stability for $\chi_\delta$:** Tracks arbitrary on-slice $|\mathcal E_0\rangle$ and off-slice $|\mathcal E_{\mathrm{off}}\rangle$ errors through both Subcase 2a (hyperplane restriction + factor-$2$ rescaling, where $2\Pi_H Q_g |\mathcal E'_{\mathrm{off}}\rangle$ creates a $0^{w'-1}$-slice $|\Delta \mathcal E_0\rangle$ absorbed via the exact recurrence $c_s = 2 c_{s-1} + 2$, $c_s = 2^{s+2} - 2$) and Subcase 2b (where $\mathbb E_g[\|\mathcal E'_{\mathrm{off}, g}\|_2] \le 2^{-1/2}\|\mathcal E'_{\mathrm{off}}\|_2$ contracts strictly since $\sqrt 2\, c_{s-1} < c_s$). When paired with a shifted shell floor $D_{\min} = \lfloor D_{\max}/2 \rfloor$ in [[S41443]]/[[S41444]]/[[S41447]], the random $w$-flat suppresses $\|\tilde{\mathcal E}_{\mathrm{off}}\|_2$ by $2^{-D_{\min}/2} \ll 2^{-s}$, cancelling $c_s = O(2^s)$ completely and making every resulting bound hold for **all constant $\delta \in [0, 1)$** (even $\gamma = 1 - \delta^2 = 1/\mathrm{poly}(N)$).

**NORM-BASED** (clause (b) uses [[S2300]](3) code merging and $\ell_2$ inner-product/norm bounds; clause (a) is purely algebraic/non-NORM-BASED).

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
