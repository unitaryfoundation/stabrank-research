---
id: S2983
title: Hull-level active-cell Kraft law, double codimension drop along hull chains, and downward induction on hull dimension
kind: theorem
status: refuted
priority: high
tags: [project-b, s0045, s0351, s2149, s2842, s2621, kraft-inequality, downward-induction, codim-2, hull-chains]
uses: [S0001, S0004, S0041, S0052, S0065, S0420, S0425, S2100, S2101, S2102, S2140, S2142, S2240, S2341, S2420, S2421, S2422, S2484, S2620, S2621, S2622, S2780, S2784, S2801, S2825, S2842, S2980, S2982, S3760, S3764, S3765, S3768, S3770, S3772, S3773]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2984, S2985, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3863
statement_sha: b2f335877d9e31a8
---

## Statement

Let $T \subseteq H$ be an active cell with $\Omega_T^\circ \ne \emptyset$, and let $F \subseteq F_*(T)$ be either the full in-layer hull $F_*(T) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ or a parity sub-hull $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($\Omega_{T,a}^\circ \ne \emptyset$), with $\dim_{\mathbb{F}_2} F = d$ and effective non-vanishing degree exponent $D_{\mathrm{eff}}^*(F) \in [0, 3(|T|-1)]$ defined so that $|\operatorname{supp}(P_T^{\ne 0}|_F)| \ge 2^{d - D_{\mathrm{eff}}^*(F)}$. Assume all proper deeper cells $T' \supsetneq T$ have already been pruned on $F$ (so $F \cap U_{\le T_*} = \emptyset$). Then:

1. **Hull-Level Active-Cell Kraft Inequality:** Whenever $d \ge d_0^*(D_{\mathrm{eff}}^*(F), k)$, the active external punctures $\mathcal{I}_H^*(F) = \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\}$ satisfy $\operatorname{codim}_F(F \cap A_{l'}) \ge 2$ for every $l' \in \mathcal{I}_H^*(F)$ and
   $$
   \mathcal{K}_H(F) = \sum_{l' \in \mathcal{I}_H^*(F)} 2^{-\operatorname{codim}_F(F \cap A_{l'})} \ge 2^{-D_{\mathrm{eff}}^*(F)} - \frac{|F \cap \Omega_T^\circ|}{2^d} \ge 2^{-D_{\mathrm{eff}}^*(F)} - \frac{D_k(d)}{2^d} > 0.
   $$
   Consequently, if $|F \cap \Omega_T^\circ| \le 2^{d - D_{\mathrm{eff}}^*(F) - 1}$, there exists an active external line $l' \in \mathcal{I}_H^*(F)$ whose hull-restricted codimension satisfies the two-sided sandwich
   $$
   \mathbf{2} \le \operatorname{codim}_F(F \cap A_{l'}) \le D_{\mathrm{eff}}^*(F) + \lceil \log_2 |H \setminus T| \rceil + 1.
   $$

2. **Double Codimension Drop Along Hull Chains:** For any $s$-step chain of active cells $T_1 \subsetneq T_2 \subsetneq \dots \subsetneq T_{s+1}$ ($s \ge 1$) and corresponding hulls $F_r = \operatorname{aff}_{\mathbb{F}_2}(E_r) \subseteq A_{T_r}$ ($E_r \subseteq \Omega_{T_r}^\circ$ nonempty) satisfying $F_{r+1} \subseteq F_r \cap A_{T_{r+1}}$ for each $1 \le r \le s$:
   $$
   \dim F_{r+1} \le \dim(F_r \cap A_{T_{r+1}}) \le \dim F_r - 2 \qquad (1 \le r \le s),
   $$
   and hence
   $$
   \dim F_{s+1} \le \dim F_1 - 2s, \qquad s \le \left\lfloor \frac{\dim F_1 - \dim F_{s+1}}{2} \right\rfloor \le \left\lfloor \frac{\dim F_1}{2} \right\rfloor.
   $$

3. **Hull-Dimension Downward Induction Theorem:** Let $\mu_0 := \max\{|T| : T \subseteq H,\; \Omega_T^\circ \ne \emptyset\}$ be the maximum active overlap multiplicity of $H$. Every nonempty cell $T \subseteq H$ with $|T| = \mu_0$ has $U_T^H = \emptyset$ and $\Omega_T^\circ = A_T \setminus U_{\le T_*}$, so if $F_*(T) \cap U_{\le T_*} = \emptyset$ (in particular when $L = \emptyset$),
   $$
   \Omega_T^\circ = F_*(T) = A_T \qquad \text{and} \qquad d_*(T) = \dim A_T \le d_0^*(D_{\mathrm{eff}}^*(T), k) - 1.
   $$
   More generally, along any maximal chain of active hulls $F_1 \supsetneq F_2 \supsetneq \dots \supsetneq F_s$ ($1 \le s \le \mu_0$) where each $F_r$ has $\dim F_r \ge d_0^*(D_{\mathrm{eff}}^*(F_r), k)$ and spawns a deeper active cell $T_{r+1} \supsetneq T_r$ on $\operatorname{supp}(P_{T_r}^{\ne 0}|_{F_r}) \setminus \Omega_{T_r}^\circ$, the codimension increments $\Delta_r := \dim F_r - \dim F_{r+1}$ satisfy the simultaneous lower bounds
   $$
   \Delta_r \ge \max\!\left(\mathbf{2},\; D_{\mathrm{eff}}^*(F_r) + 1 - \lceil \log_2 |H \setminus T_r| \rceil\right).
   $$
   In particular, for $\mu_0 \le 3$ ($H \cap \operatorname{Ov}_4(H) = \emptyset$), choosing parity sub-hulls at $r = 1, 2, 3$ gives effective degrees $D_{\mathrm{eff}}^*(F_1) = 0$ ($|T_1|=1$), $D_{\mathrm{eff}}^*(F_2) \le 2$ ($|T_2|=2$), and $D_{\mathrm{eff}}^*(F_3) \le 2$ ($|T_3|=3$), so the total degree overhead across a 3-step hull chain is at most $0 + 2 + 2 = 4$ (and equals $0$ whenever $T_2, T_3$ lie in the degree-0 regimes of `S2981`).

## Proof summary

1. Every point of $\operatorname{supp}(P_T^{\ne 0}|_F) \setminus \Omega_T^\circ$ lies in $U_T^{H,*}(F) = \bigcup_{l' \in \mathcal{I}_H^*(F)} (F \cap A_{l'})$ since $F \cap U_{\le T_*} = \emptyset$. Dividing $|\operatorname{supp}(P_T^{\ne 0}|_F)| - |F \cap \Omega_T^\circ| \le \sum_{l' \in \mathcal{I}_H^*(F)} 2^{d - \operatorname{codim}_F(F \cap A_{l'})}$ by $2^d$ gives the Kraft lower bound, and averaging over $|\mathcal{I}_H^*(F)| \le |H \setminus T|$ gives the upper codimension bound while `S2980`(2) gives the lower bound $\ge 2$.
2. Fix $r \in \{1, \dots, s\}$ and pick $l' \in T_{r+1} \setminus T_r$. Since $F_r = \operatorname{aff}_{\mathbb{F}_2}(E_r)$ with $E_r \subseteq \Omega_{T_r}^\circ$ and $l' \notin T_r$, `S2842`(1) gives $\operatorname{codim}_{F_r}(F_r \cap A_{l'}) \ge 2$. Since $F_{r+1} \subseteq F_r \cap A_{T_{r+1}} \subseteq F_r \cap A_{l'}$, $\dim F_{r+1} \le \dim F_r - 2$.
3. At $|T| = \mu_0$, any $x \in F_*(T) \cap U_T^H$ would lie in $A_T \cap A_{l'} = A_{T \cup \{l'\}}$ for some $l' \in H \setminus T$, contradicting maximality of $\mu_0$ once deeper cells are empty; hence $F_*(T) = \Omega_T^\circ$ and `S2980`(3) forces $d_*(T) \le d_0^*(D_{\mathrm{eff}}^*(T), k) - 1$. The degree sum $0 + 2 + 2 = 4$ at $\mu_0 \le 3$ follows directly from `S2981`.

Full details are given in Theorem 4.1 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. Clauses 1, 2 hold. Clause 3 is false: $\lvert T\rvert=\mu_0$ gives neither $U_T^H=\emptyset$ nor $\Omega_T^\circ=F_*(T)=A_T$. Its $\Delta_r$ bound has no proof anywhere. |
- 2026-10-30 attacks/round35-repair/recard-35-report.md: $D_{\mathrm{eff}}$ values $0,2,2$ and degree-0 regimes re-pointed; S3773 needed, the sealed text has no depth hypothesis on $T_3$; own status governed by R11 Wrong.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong (R11); clause 3's $\Omega_T^\circ=F_*(T)=A_T$ false; successors S3863, S3865, S3866, S3867; the bound on $\Delta_r$ has no proof and no successor.
