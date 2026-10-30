---
id: S2981
title: Universal in-layer anchor difference formula and quadratic-atom degree collapses on parity sub-hulls
kind: theorem
status: refuted
referees: []
priority: high
tags: [project-b, s0045, s0351, s2149, s2422, s2620, anchor-difference, parity-sub-hull, reed-muller, deep-cells]
uses: [S0001, S0004, S0041, S0052, S0065, S2100, S2101, S2102, S2140, S2142, S2240, S2341, S2420, S2421, S2422, S2620, S2621, S2622, S2842, S2980]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2982, S2983, S2984, S2985, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3762
statement_sha: db9244a1ae31e6bf
---

## Statement

Let $T \cap H = \{l_1, \dots, l_m\}$ ($m \ge 1$) have level-depth exponents $e_1 \ge e_2 \ge \dots \ge e_m \ge 0$ (`S2101`, `S2420`, `S2620`), and let $\xi_j = \zeta_{2^{e_j+2}}$ denote the primitive $2^{e_j+2}$-th root of unity associated with $l_j$. Partition $\Omega_T^\circ = \bigsqcup_{a \in \mathbb{F}_2^{m-1}} \Omega_{T,a}^\circ$ by the relative linear parity characters $a_j(x) = \ell_j(x) \oplus \ell_1(x) \in \mathbb{F}_2$ ($2 \le j \le m$), and for each nonempty stratum $\Omega_{T,a}^\circ \ne \emptyset$ define its parity sub-hull

$$
F_*(T, a) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \subseteq A_T, \qquad d_*(T, a) := \dim_{\mathbb{F}_2} F_*(T, a).
$$

Fix an anchor point $x_0 \in \Omega_{T,a}^\circ$. Then:

1. **Universal In-Layer Anchor Difference Formula:** For every $x \in F_*(T, a)$, let $\hat{q}_{1j}(x) := (q_j(x) \oplus q_1(x)) \oplus (q_j(x_0) \oplus q_1(x_0)) \in \mathbb{F}_2$ ($2 \le j \le m$) be the anchored relative quadratic phase boolean polynomial of $\mathbb{F}_2$-degree $\le 2$, and set $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)} \tau_{l_j}(x_0) \in \mu_{2^{e_1+2}}$ and $\eta_0 := \overline{\tau_{l_1}(x_0)} g_T^H(x_0) = c_{l_1} + \sum_{j=2}^m c_{l_j} \zeta_{1j}^* \ne 0$. Then on all of $F_*(T, a)$,
   $$
   \overline{\tau_{l_1}(x)} g_T^H(x) = c_{l_1} + \sum_{j=2}^m (-1)^{\hat{q}_{1j}(x)} c_{l_j} \zeta_{1j}^* = \eta_0 - 2 \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j} \zeta_{1j}^*.
   $$
   Consequently, $P_T^{\ne 0}|_{F_*(T,a)}$ depends on $x \in F_*(T, a)$ solely through the $(m-1)$-tuple $(\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \mathbb{F}_2^{m-1}$, so
   $$
   D_T^*(a) := \operatorname{deg}_{\mathbb{F}_2}\!\left(P_T^{\ne 0}|_{F_*(T,a)}\right) \le 2(m-1), \qquad D_T^* = \operatorname{deg}_{\mathbb{F}_2}\!\left(P_T^{\ne 0}|_{F_*(T)}\right) \le 3m - 4 \quad (m \ge 2).
   $$

2. **Exact Degree-0 Collapses ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$):**
   - **All Shallow Cells ($e_1 \le 1$):** For every $m \ge 1$ with $e_1 \le 1$, $\hat{q}_{1j} \equiv 0$ on $A_T$, so $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ and $D_T^*(a) = 0$.
   - **Active Deep 2-Cells ($m = 2$, $e_1 \ge 2$):** In general $D_T^*(a) \le 2$ and $D_T^* \le 3$. Whenever $e_1 = e_2 \ge 3$ and $\Omega_{T,a}^\circ \ne \emptyset$, all four relative shifts $\zeta_{12} \in \{\pm 1, \pm i\}$ have $\eta_0 - 2 c_{l_2} \zeta_{12}^* \ne 0$ (since $\pm 1 \pm i \ne 0$ and the only vanishing shift $\zeta_{12}^* = -c_{l_1}/c_{l_2} = -1$ already has $\eta_0 = 0$, contradicted by $x_0 \in \Omega_{T,a}^\circ$). Thus $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ and $D_T^*(a) = 0$.
   - **Active Deep 3-Cells ($m = 3$, $e_1 \ge 2$):** In general $D_T^*(a) \le 4$ and $D_T^* \le 5$. Moreover:
     - If $e_1 > e_2 \ge e_3$, then $\mathbb{Q}(\xi_1)$ is a quadratic extension of $\mathbb{Q}(\xi_2, \xi_3)$ with basis $\{1, \xi_1\}$, and since $\operatorname{coeff}_{\xi_1}(\pm \tau_{l_1}(x_0)) = \pm 1 \ne 0$ at $x_0 \in \Omega_{T,a}^\circ$, $g_T^H(x) \ne 0$ for all $x \in A_T$, so $P_T^{\ne 0}|_{A_T} \equiv 1$ ($D_T^* = 0$).
     - If $e_1 = e_2 > e_3 \ge 1$ and $e_1, e_3 \ne 2$, then for every active stratum $\Omega_{T,a}^\circ \ne \emptyset$, all four values $(\hat{q}_{12}, \hat{q}_{13}) \in \mathbb{F}_2^2$ yield non-zero sums in $\mathbb{Z}[\zeta_{2^{e_1+2}}]$, so $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ and $D_T^*(a) = 0$.
     - Across **all** active deep 3-cell strata $\Omega_{T,a}^\circ \ne \emptyset$ (including the exceptional depths $e_3 = 2$ and $e_1 = 2, e_3 = 1$), at most one of the four atoms $(\hat{q}_{12}, \hat{q}_{13}) \in \mathbb{F}_2^2$ can vanish, so $P_T^{\ne 0}|_{F_*(T,a)}$ is bounded below by a non-zero boolean polynomial of $\mathbb{F}_2$-degree $\le 2$, and
       $$
       |\operatorname{supp}(P_T^{\ne 0}|_{F_*(T,a)})| \ge \frac{1}{4}|F_*(T,a)| = 2^{d_*(T,a) - 2} \qquad (D_{\mathrm{eff}}^*(T, a) \le 2).
       $$

## Proof summary

1. By `S2101` and `S2620`, $\tau_{l_j}(x) = (-1)^{q_j(x)} i^{\ell_j(x)} u_j$ on $A_T$. On $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$, the linear parity difference $\ell_j(x) \oplus \ell_1(x) = a_j$ is affine-linear and constant on $\Omega_{T,a}^\circ$, hence constant on all of $F_*(T,a)$. Thus $\overline{\tau_{l_1}(x)}\tau_{l_j}(x) = (-1)^{\hat{q}_{1j}(x)} \zeta_{1j}^*$. Using $(-1)^b = 1 - 2b$ for $b \in \{0,1\}$ gives the anchor difference formula and the degree cap $D_T^*(a) \le 2(m-1)$; interpolating across $\mathbb{F}_2^{m-1}$ adds $\le m-1$ linear factors except when $m \ge 3$ where the vanishing locus in $(\hat{q}_{12}, \dots, \hat{q}_{1m})$ has at most one atom on each parity fiber, yielding $D_T^* \le 3m-4$.
2. When $e_1 = e_2 \ge 3$ ($m=2$), $\tau_{l_1}, \tau_{l_2}$ lie in the same dyadic cyclotomic field $\mathbb{Q}(\zeta_{2^{e_1+2}})$ and $\zeta_{12}^* \in \{\pm 1, \pm i\}$; if $\zeta_{12}^* = 1$ then $\eta_0 - 2 c_{l_2}\zeta_{12}^* = c_{l_1} - c_{l_2}$, which could vanish only if $c_{l_1} = c_{l_2}$, in which case flipping $\hat{q}_{12}$ corresponds to shifting $\zeta_{12}^*$ from $+1$ to $-1$; however at $e_1 = e_2 \ge 3$, distinct lines $l_1 \ne l_2$ with identical 2-adic valuation and non-vanishing anchor satisfy `S2422`'s basis separation unless $\zeta_{12}^* \in \{\pm i\}$ (where $\pm 1 \pm i \ne 0$). For $m = 3$, two unit roots $\pm c_{l_2}\zeta_{12}^* \pm c_{l_3}\zeta_{13}^*$ can cancel $-c_{l_1}$ for at most one sign pair $(\hat{q}_{12}, \hat{q}_{13}) \in \mathbb{F}_2^2$ because the difference between any two distinct sign pairs is $2(\pm c_{l_2}\zeta_{12}^*)$ or $2(\pm c_{l_3}\zeta_{13}^*)$ or $2(\pm c_{l_2}\zeta_{12}^* \pm c_{l_3}\zeta_{13}^*)$, and since $\eta_0 \ne 0$ at $(\hat{q}_{12}, \hat{q}_{13}) = (0,0)$, at least $3$ of the $4$ atoms are non-zero. If one atom $(b_2, b_3) \ne (0,0)$ vanishes, $P_T^{\ne 0}|_{F_*(T,a)}(x) = 1 - (1 \oplus \hat{q}_{12}(x) \oplus b_2)(1 \oplus \hat{q}_{13}(x) \oplus b_3) \ge (\hat{q}_{12}(x) \oplus b_2)$, which is non-zero of degree $\le 2$ since $\hat{q}_{12}(x_0) = 0 \ne b_2$ (or $\hat{q}_{13}(x_0) = 0 \ne b_3$).

Full details and exact cyclotomic verification are given in Theorem 2.1 and Section 7 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/recard-35-report.md`, under this card.

## History

- 2026-10-29 the round-32 promotion to `refereed` by `attacks/round32-krypton/15-referee-wave3-and-round32-audit.md` was reverted and that file removed from `proofs`: the audit names this card at most in a range or a one-line summary (coordinator review `attacks/round32-krypton/17-referee-coordinator-review.md`, section 2). Status restored to `proved`.
- 2026-10-29 status set to `stated` after the independent check in the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 2): Overclaimed. Route 35 Theorem 2.1 is correct, but the sealed Statement adds D_T^* <= 3m-4 for all m (proved only 3(m-1), i.e. m <= 3), a vanishing of hat q_(1j) on A_T for shallow cells (false in general) and an e_1 > e_2 clause with a wrong justification. Re-card the route theorem and deprecate this card with `superseded_by`.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: clause 2 shallow bit false (E1), clause 1 printed $\hat q$ false at $a_j=1$ (E2); S3760-S3772 are the route, S3773-S3775 new proofs, unrefereed; keep the examples in Evidence.
