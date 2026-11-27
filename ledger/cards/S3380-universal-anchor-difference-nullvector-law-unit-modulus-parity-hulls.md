---
id: S3380
aliases: [S3380]
kind: theorem
title: Universal in-layer anchor-difference nullvector law and quadratic degree bound for unit-modulus indicators on parity sub-hulls
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2101, S2142, S2341, S2420, S2620, S2621, S2622, S2842, S3165, S3761, S3762, S3763, S3760, S3861, S3970, S3971, S3987]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by: S3987
tags: [Dicke, anchor-difference, nullvector-law, unit-modulus-indicator, parity-sub-hull, phantom-immunity, round32]
statement_sha: 41da2eb94a74fda2
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$) with non-zero coefficients $c_l \in \mathbb{C} \setminus \{0\}$ (and when $c_l \in \mathbb{Q}(i)^\times$, write $e_l := -v_\varpi(c_l) \in \mathbb{Z}$ with $\varpi = 1+i$ and $R = \mathbb{Z}_{(2)}[i]$). Fix any threshold $T_* \ge 0$, set $L := \{l \in [M] : \dim A_l \le T_*\}$, $H := [M] \setminus L$, and $U_{\le T_*} := \bigcup_{l \in L} A_l$. For any active cell $T \subseteq H$ with $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and any non-empty parity stratum $\Omega_{T,a}^\circ \subseteq \Omega_T^\circ$ with parity sub-hull $F_*(T, a) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \subseteq A_T$, let $I_{F_*(T,a)}(T) = \{l_1, \dots, l_m\} \subseteq T_{\mathrm{red}}$ be a minimal effective phase-rank basis of size $m = \rho_{\mathrm{eff}}(T, F_*(T,a)) \le |T_{\mathrm{red}}| \le |T| - 2r$ ([[S3160]]), so that $g_T^H(x) = \sum_{j=1}^m c_{l_j}\tau_{l_j}(x)$ on $F_*(T, a)$. Fix any anchor $x_0 \in \Omega_{T,a}^\circ$, set $\eta_0 := \overline{\tau_{l_1}(x_0)} \in \mu_4$ and $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$, let $\hat{q}_{1j} : F_*(T, a) \to \{0, 1\}$ ($\deg_{\mathbb{F}_2} \hat{q}_{1j} \le 2$, $\hat{q}_{1j}(x_0) = 0$) be the anchored relative quadratic phase polynomials of [[S2981]](1), and set $\Sigma_T(x) := \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^*$ and $\mathcal{U}(\eta_0) := \frac{\eta_0 - \mu_4}{2} = \{0,\, \eta_0,\, -i\varpi^{-1}\eta_0,\, \varpi^{-1}\eta_0\} \subseteq \varpi^{-1} R$. Then:
1. **(Exact Modulo-$\varpi^{-1} R$ and $\mathcal{U}(\eta_0)$ Characterizations and Degree $\le 2(\rho_{\mathrm{eff}}^*(T,a)-1)$ on $F_*(T, a)$):**
   For every $x \in F_*(T, a)$, the unit-modulus indicator $P_T^{\in \mu_4}(x) = \mathbf{1}_{g_T^H(x) \in \mu_4}$ and (when $c_l \in \mathbb{Q}(i)^\times$) the unit-valuation indicator $P_T^{\in R^\times}(x) = \mathbf{1}_{v_\varpi(g_T^H(x)) = 0}$ of [[S3164]] satisfy the exact pointwise equivalences:
   $$P_T^{\in \mu_4}(x) = 1 \iff \eta_0 - 2\Sigma_T(x) \in \mu_4 \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \mathcal{U}(\eta_0),$$
   $$P_T^{\in R^\times}(x) = 1 \iff \eta_0 - 2\Sigma_T(x) \in R^\times \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R \iff v_\varpi\big(\Sigma_T(x)\big) \ge -1.$$
   Consequently, on $F_*(T, a)$, both $P_T^{\in \mu_4}|_{F_*(T,a)}$ and $P_T^{\in R^\times}|_{F_*(T,a)}$ depend on $x$ solely through $(\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \mathbb{F}_2^{m-1}$ and are non-zero $\mathbb{F}_2$-polynomials of algebraic degree
   $$\deg_{\mathbb{F}_2}\!\big(P_T^{\in \mu_4}\big|_{F_*(T,a)}\big),\;\; \deg_{\mathbb{F}_2}\!\big(P_T^{\in R^\times}\big|_{F_*(T,a)}\big) \le 2\big(\rho_{\mathrm{eff}}(T, F_*(T,a)) - 1\big) \le 2\big(|T_{\mathrm{red}}| - 1\big).$$
2. **(Universal In-Layer Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$):**
   At every generator $x \in \Omega_{T,a}^\circ$, we have $g_T^H(x) = 1$, so $\overline{\tau_{l_1}(x)} g_T^H(x) = \overline{\tau_{l_1}(x)} \in \mu_4$, forcing
   $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* = \frac{\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}}{2} \in \mathcal{U}(\eta_0) \subseteq \varpi^{-1} R \qquad \forall x \in \Omega_{T,a}^\circ.$$
   Thus for every $x \in \Omega_{T,a}^\circ$, $\hat{q}(x) = (\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \{0, 1\}^{m-1}$ lies in $\mathcal{N}_{\mu_4}(T, a) := \{q \in \{0, 1\}^{m-1} : \sum_{j=2}^m q_{1j} c_{l_j}\zeta_{1j}^* \in \mathcal{U}(\eta_0)\} \subseteq \mathcal{N}_{\varpi^{-1}}(T, a) := \{q \in \{0, 1\}^{m-1} : \sum_{j=2}^m q_{1j} c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R\}$ (i.e. $\hat{q}(x)$ is a $0/1$-nullvector of $(c_{l_2}\zeta_{12}^*, \dots, c_{l_m}\zeta_{1m}^*)$ modulo $\varpi^{-1} R$), whereas at every outside-layer unpunctured point $y \in (F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k$, $\Sigma_T(y) = \frac{\eta_0}{2} \in \varpi^{-2}\mu_4$ has exact valuation $v_\varpi(\Sigma_T(y)) = -2$.
3. **(Individual Linear-Parity Pinning Criterion $r_\lambda(T, F_*(T,a)) = 0$ and Phase Constancy on $\Omega_{T,a}^\circ$):**
   Whenever $\mathcal{N}_{\mu_4}(T, a)$ contains no vector $q$ with $v_\varpi(\sum_{j=2}^m q_{1j} c_{l_j}\zeta_{1j}^*) = -1$, every $x \in \Omega_{T,a}^\circ$ satisfies $\overline{\tau_{l_1}(x)} \in \{\pm \eta_0\}$, so $\lambda_{l_1}(x) = \lambda_{l_1}(x_0)$ on $\Omega_{T,a}^\circ$ and all $m$ individual linear parities $\lambda_{l_1}, \dots, \lambda_{l_m}$ are constant across $100\%$ of $F_*(T, a)$ ($r_\lambda(T, F_*(T,a)) = 0$). Whenever $\mathcal{N}_{\mu_4}(T, a) = \{(0, \dots, 0)\}$, every individual phase $\tau_{l_j}(x) = \tau_{l_j}(x_0)$ ($1 \le j \le m$) is constant across $100\%$ of $\Omega_{T,a}^\circ$.

## Description

Unifies Agent 44's unit-modulus phantom-immune indicators $P_T^{\in \mu_4}$ and $P_T^{\in R^\times}$ (`S3164`) with Agent 35's Universal In-Layer Anchor Difference Formula (`S2981`) on parity sub-hulls $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$. Because $R/\varpi R \cong \mathbb{F}_2$, every unit $u \in R^\times$ satisfies $\eta_0 - u \in \varpi R$, making $P_T^{\in R^\times}(x) = 1$ on $F_*(T, a)$ strictly equivalent to $\Sigma_T(x) \in \varpi^{-1} R$ ($v_\varpi(\Sigma_T(x)) \ge -1$) and lowering the degree bound of $P_T^{\in \mu_4}|_{F_*(T,a)}$ from $3(m-1)$ to $2(m-1)$. Evaluating at $x \in \Omega_{T,a}^\circ$ forces $\hat{q}(x) \in \{0, 1\}^{m-1}$ to be a $0/1$-nullvector of $(c_{l_2}\zeta_{12}^*, \dots, c_{l_m}\zeta_{1m}^*)$ modulo $\varpi^{-1} R$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 1, Theorem 1.1) and verified exhaustively across $4{,}356$ configurations in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 1).

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Minor: explicit set $U(\eta_0)$ wrong ($\pm i\varpi^{-1}$ swapped), misquotes S3160(2); valuation claims correct Status unchanged.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: $\hat q_{1j}$ here is the polynomial of S3761; the formula printed in S2981(1) omits $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$; the reduced basis goes via S3761.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 re-pointed to S3760, S3861; uses edge only, no citation in text.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: quotes false $I\subseteq T_{\mathrm{red}}$ and writes $c_{l_j}$ for $\hat c$; the route proof works for any expansion, so S3987 restates it.
