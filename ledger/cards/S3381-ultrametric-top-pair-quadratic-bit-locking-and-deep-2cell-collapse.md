---
id: S3381
aliases: [S3381]
kind: theorem
title: Ultrametric top-pair quadratic bit locking and single-atom unit-modulus collapse on deep 2-cells and top-pair m-cells
status: refereed
priority: archived
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2242, S2620, S2621, S3761, S3762, S3767, S3760, S3970, S3971, S3987]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N84.md]
superseded_by:
tags: [Dicke, ultrametric-locking, top-pair, deep-2-cells, unit-modulus-indicator, degree-collapse, round32]
statement_sha: f1c312110dd1be1d
---

## Statement

Let $T = \{l_1, l_2, \dots, l_m\} \subseteq H$ ($m \ge 2$, $c_{l_j} \in \mathbb{Q}(i)^\times$, $e_j = -v_\varpi(c_{l_j})$) be an active cell (or phantom-reduced core $T_{\mathrm{red}}$, [[S3160]]) with $\Omega_{T,a}^\circ \ne \emptyset$ whose top valuation shell has size $|T_{\max}| = 2$:
$$e_1 = e_2 > e_3 \ge e_4 \ge \dots \ge e_m \qquad \text{with } e_1 = e_2 \ge 2 \quad (\text{setting } e_3 := -\infty \text{ when } m = 2).$$
Fix $x_0 \in \Omega_{T,a}^\circ$ and anchor $\Sigma_T(x) = \hat{q}_{12}(x) c_{l_2}\zeta_{12}^* + \sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^*$ on $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ with $l_1$ as reference piece ([[S3380]]). Then:
1. **(Universal Ultrametric Top-Pair Valuation Lock at $\hat{q}_{12}(x) = 1$):**
   For every $x \in F_*(T, a)$, the tail sum $\Sigma_{T,\ge 3}(x) := \sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^*$ lies in $\varpi^{-e_3} R$, so $v_\varpi(\Sigma_{T,\ge 3}(x)) \ge -e_3 > -e_1 = v_\varpi(c_{l_2}\zeta_{12}^*)$. Consequently, at every point $x \in F_*(T, a)$ with $\hat{q}_{12}(x) = 1$:
   $$v_\varpi\big(\Sigma_T(x)\big) = -e_1 \le -2 < -1 \qquad \text{and} \qquad v_\varpi\big(\eta_0 - 2\Sigma_T(x)\big) = 2 - e_1 \quad (\text{when } e_1 \ge 3).$$
   Therefore $\hat{q}_{12}(x) = 0$ (i.e. $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta_{12}^*$) holds at every $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4}) \supseteq \Omega_{T,a}^\circ$; and whenever $e_1 \ge 3$, $\hat{q}_{12}(x) = 0$ holds across $100\%$ of $F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ (both inside and outside $\Lambda_k$), so $\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) \subseteq F_*(T, a) \cap (U_{\le T_*} \cup \operatorname{Ov}_{m+1}(H))$.
2. **(Exact Single-Atom Collapse $P_T^{\in \mu_4} = P_T^{\in R^\times} = 1 \oplus \hat{q}_{12}$ on All Deep 2-Cells with $e_1 = e_2 \ge 2$):**
   When $m = 2$ ($T = \{l_1, l_2\}$ with $e_1 = e_2 \ge 1$ and $\Omega_T^\circ \ne \emptyset$), $F_*(T) = F_*(T, a)$ has a single parity stratum ([[S2242]]).
   - For all $e_1 = e_2 \ge 2$ (including $e_1 = e_2 = 2$ as well as $e_1 = e_2 \ge 3$), $\mathcal{N}_{\mu_4}(T) = \mathcal{N}_{\varpi^{-1}}(T) = \{0\}$, so across $100\%$ of $F_*(T)$:
     $$P_{\{l_1, l_2\}}^{\in \mu_4}\big|_{F_*(T)}(x) = P_{\{l_1, l_2\}}^{\in R^\times}\big|_{F_*(T)}(x) = 1 \oplus \hat{q}_{12}(x) \qquad \forall x \in F_*(T),$$
     with $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_{F_*(T)}) = \deg_{\mathbb{F}_2}(\hat{q}_{12}) \le 2$ and $|\operatorname{supp}_{F_*(T)}(P_T^{\in \mu_4})| \ge \frac{1}{4}|F_*(T)| = 2^{d_*(T) - 2}$; both $\tau_{l_1}(x) = \tau_{l_1}(x_0)$ and $\tau_{l_2}(x) = \tau_{l_2}(x_0)$ are constant across $100\%$ of $\Omega_T^\circ$; and both individual linear parities $\lambda_{l_1}, \lambda_{l_2}$ are constant across $100\%$ of $F_*(T)$ ($r_\lambda(T, F_*(T)) = 0$).
   - For $e_1 = e_2 = 1$, $P_{\{l_1, l_2\}}^{\in R^\times}|_{F_*(T)} \equiv 1$ and $P_{\{l_1, l_2\}}^{\ne 0}|_{F_*(T)} \equiv 1$ have degree $0$ across $100\%$ of $F_*(T)$.
3. **(Universal Top-Pair Branch A / Branch B Dichotomy on Any Subflat $F \subseteq F_*(T, a)$ for $m \ge 3$):**
   For any $m \ge 3$ with $e_1 = e_2 > e_3 \ge \dots \ge e_m$ ($e_1 \ge 2$) and any affine subflat $F \subseteq F_*(T, a)$ of dimension $d = \dim F \ge 1$ containing $x_0 \in \Omega_{T,a}^\circ$:
   - **Branch A ($\hat{q}_{12}|_F \not\equiv 0$ on $F$):** $\deg_{\mathbb{F}_2}(\hat{q}_{12}|_F) \le 2$ and $|\operatorname{supp}_F(\hat{q}_{12})| \ge 2^{d - 2} = \frac{1}{4}|F|$ is disjoint from $\Omega_{T,a}^\circ$ (and lies $100\%$ inside $F \cap (U_{\le T_*} \cup \operatorname{Ov}_{m+1}(H))$ with zero $D_k(d)$ subtraction whenever $e_1 \ge 3$);
   - **Branch B ($\hat{q}_{12}|_F \equiv 0$ identically on $F$):** On $100\%$ of $F$, $\{l_1, l_2\}$ merges into a single phase $(c_{l_1} + c_{l_2}\zeta_{12}^*)\tau_{l_1}(x)$ ($\rho_{\mathrm{eff}}(T, F) \le m - 1$), $\Sigma_T|_F$ depends on at most $m - 2$ quadratic bits, and $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F), \deg_{\mathbb{F}_2}(P_T^{\in R^\times}|_F), \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le 2(m - 2)$.

## Description

Exploits the non-archimedean ultrametric inequality in $R = \mathbb{Z}_{(2)}[i]$ on the Anchor Difference Formula (`S3380`): whenever a cell $T$ of any size $m \ge 2$ has a top-valuation pair ($e_1 = e_2 > e_3 \ge \dots \ge e_m$, $e_1 \ge 2$), the tail sum over $j \ge 3$ lies in $\varpi^{-e_3} R$ and cannot cancel $c_{l_2}\zeta_{12}^*$ of valuation $-e_1 < -e_3$. This forces $\hat{q}_{12} = 0$ across $100\%$ of $\Omega_{T,a}^\circ$ and $\operatorname{supp}(P_T^{\in R^\times})$, gives the exact identity $P_T^{\in \mu_4}|_{F_*(T)} = 1 \oplus \hat{q}_{12}$ for all deep 2-cells with $e_1 = e_2 \ge 2$, and establishes a universal Branch A / Branch B dichotomy reducing degrees from $2(m-1)$ to $2(m-2)$ for all $m \ge 3$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 2, Theorem 2.1) and verified in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 2).

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07); every step checked. Remark: all valuations check; (2) cites S2242(2) outside its range, true by direct check
- 2026-10-30 attacks/round35-repair/recard-35-report.md: shallow clause not used; S3767 repairs the S2242(2) citation; refereed stands.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 re-pointed to S3760, S3861; uses edge only, no citation in text.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: "or phantom-reduced core" needs the deletion identity only, $\rho_{\mathrm{eff}}$ in Branch B is the definition, and the route proof does not invoke S3161.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 07 of round 32 never cites S2420, and this card has no layer count; edge dropped.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N84.md`): Minor. Ultrametric lock, the $m=2$ identity and the branch dichotomy all check against S3987, S3761, S3762. Only slip: the route cites S2242 for parity at $e_1\le2$, out of range; S3767, in `uses`, covers it. |
- 2026-10-31 Per attacks/round36-referee/referee-N84.md, these are listed and never invoked; S2341, also unused, is left to the repair agents.
- 2026-10-31 Listed, never invoked (referee N84); the quarter bound is the minimum distance of degree 2; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
