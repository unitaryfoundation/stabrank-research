---
id: S2802
slug: zero-crosstalk-high-3cell-elimination-s2346
title: Zero-crosstalk 3-cell residual pruning and elimination of high-dimension 3-cells in S2346
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, pair-web, ov3, ov4, spanning-tree, closure]
uses: [S0047, S0052, S0065, S2241, S2341, S2342, S2343, S2344, S2345, S2346, S2401, S2800, S2801]
related: [S2108]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3879
statement_sha: 7756b8aac718c24b
---

## Statement

Let $n \ge k \ge 2$, let $f = \sum_{l=1}^M c_l \phi_l$ satisfy $f|_{\Lambda_k} = \delta_{0^n}$ in the setting of `S2346` with $a_2 = e_{\max}(H_{\mathrm{deep}}^{(2)}) \ge 2$, and let $T_* = a_2 - 1 + \lceil 5k/2 \rceil$ be the pair-web pruning threshold of `S2343` (under $a_2 > \lceil 5k/2 \rceil + 3$, so $a_2 > T_* - a_2 + 4$). For every realized deep 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with $e_1 = e_2 > e_3$ and each parity $a \in \{0,1\}$, let $\Omega_{T,a}^\circ := \{x \in \Omega_T^\circ : \lambda_{l_3}(x) - \lambda_{l_1}(x) \equiv a \pmod 2\}$, $F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \subseteq A_T$, and $d_*(T,a) := \dim F_*(T,a)$.

1. (**Zero-crosstalk 3-cell residual pruning**) Let $\widetilde{G}_H^{(2)} = \sum_{e \in E(\mathcal{F})} \tilde{g}_e \mathbf{1}_{A_e}$ be the spanning-tree pair-web approximation from `S2343` with threshold $T_*$. On any high-dimension parity sub-hull $F_*(T,a)$ with $d_*(T,a) > T_*$, the pair-web $\widetilde{G}_H^{(2)}|_{F_*(T,a) \cap C_T^{\mathrm{deep}}}$ equals $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2}$ (since $\dim A_{12} \ge d_*(T,a) > T_*$), and the remaining third-state contribution $\tilde{h}_{T,a} := (c_{l_3}\phi_{l_3} + G_{\mathrm{sh}}^{\mathrm{trunc}})|_{F_*(T,a)}$ ensures that on $F_*(T,a) \cap C_T^{\mathrm{deep}}$, the combined function $(\widetilde{G}_H^{(2)} + \tilde{h}_{T,a})\mathbf{1}_{F_*(T,a)}$ equals $V_{F_*(T,a)}$ up to the unit $2^{-e_1}\zeta_a$, hence has non-zero 2-adic valuation bounded by $e_1 - (e_{\mathrm{sh}} + s_{\mathbb{R}}(3)) = e_1 - e_{\mathrm{sh}} - 2$. Moreover, because $F_*(T,a) \subseteq A_T = B_{l_1} \cap B_{l_2} \cap B_{l_3}$:
   - $\mathrm{supp}(\tilde{h}_{T,a}) \subseteq F_*(T,a) \subseteq \mathrm{Ov}_3(H_{\mathrm{deep}})$, so adding $\tilde{h}_{T,a}$ has **zero leakage** onto $\mathbb{F}_2^n \setminus \mathrm{Ov}_3(H_{\mathrm{deep}})$ and leaves the `S2342`/`S2343` covering on $\mathrm{Ov}_1 \cup \mathrm{Ov}_2$ completely unchanged;
   - For any two distinct pairs $(T,a) \ne (T',a')$, if $T \ne T'$ then $F_*(T,a) \cap F_*(T',a') \subseteq A_T \cap A_{T'} \subseteq \mathrm{Ov}_4(H_{\mathrm{deep}})$, while if $T = T'$ and $a \ne a'$ then $F_*(T,0) \cap F_*(T,1) = \emptyset$. Thus the corrections $\{\tilde{h}_{T,a}\}_{d_*(T,a) > T_*}$ have **strictly disjoint supports outside $\mathrm{Ov}_4(H_{\mathrm{deep}})$** and **zero crosstalk** on $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_4(H_{\mathrm{deep}})$.

2. (**Unconditional elimination of high-dimension deep 3-cells**) For every $(T,a)$ with $d_*(T,a) > T_*$, on the unpunctured locus $F_*(T,a) \cap C_T^{\mathrm{deep}} \setminus \{0^n\}$ the function $f$ coincides modulo $2^{-e_3 + T_* + 1}$ with a real projective stabilizer expression on $F_*(T,a)$ of non-zero valuation $\le e_{\mathrm{sh}} + 2$, whereas $f|_{\Lambda_k \setminus \{0^n\}} \equiv 0$. Since $d_*(T,a) \ge T_* + 1$ and $e_{\mathrm{sh}} = \max(0, T_* - e_3) \le T_* - 1$, whenever $a_2 \ge 6$ we have
   $$d_*(T,a) - (e_{\mathrm{sh}} + 2) \ge (T_* + 1) - (T_* + 1) + (a_2 - 2) > \left\lfloor \log_2 D_k(d_*(T,a)) \right\rfloor,$$
   so by `S0052` (Degree-Valuation Capacity Collapse) every point $x \in \Omega_{T,a}^\circ$ is forced to satisfy $V_{F_*(T,a)}(x) = 0$, which is impossible on $\Omega_{T,a}^\circ \subseteq C_T^{\mathrm{deep}}$ by `S2344`. Therefore **no high-dimension parity sub-hull can exist**:
   $$\Omega_{T,a}^\circ = \emptyset \quad \text{whenever } d_*(T,a) > T_*, \qquad \text{and hence } d_*(T) = \dim \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \le T_* + 1$$
   for every realized deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$.

3. (**Refined `S2346` low-dimension 3-cell cover**) Consequently, in `S2346(3)`, the high-dimension 3-cell union $\bigcup_{T : \dim F_*(T) > T_*+1} \Omega_T^\circ$ is identically empty at **zero closure cost**, without any $\binom{M}{2}$ or $\binom{M}{3}$ coefficient blowup and without increasing $T_* = a_2 - 1 + \lceil 5k/2 \rceil$:
   $$\Lambda_k \setminus \{0^n\} \;\subseteq\; U_{\le T_*}^{(1,2)} \;\cup\; \bigcup_{\substack{T \in \binom{H_{\mathrm{deep}}}{3} \\ \dim F_*(T,a) \le T_*}} F_*(T,a) \;\cup\; \mathrm{Ov}_4(H_{\mathrm{deep}}).$$

## Proof Sketch

On $F_*(T,a)$, by `S2800(1)` and `S2801(1)`, all three characters $\tilde{\phi}_{l_r}|_{F_*(T,a)}$ ($r=1,2,3$) share a common $\mu_4$ factor $\zeta_a$ and reduce to real signs $(-1)^{q_r(x)}$ on the entire affine hull $F_*(T,a)$. Adding the shallow truncation $G_{\mathrm{sh}}^{\mathrm{trunc}}|_{F_*(T,a)}$ shifts the effective unit depth by at most $e_{\mathrm{sh}} = \max(0, T_* - e_3)$ (`S2343(2)`), so the non-zero values of $V_{F_*(T,a)}$ on $F_*(T,a)$ have valuation at most $e_{\mathrm{sh}} + s_{\mathbb{R}}(3) = e_{\mathrm{sh}} + 2$ (`S0047`). On $\Omega_{T,a}^\circ \subseteq C_T^{\mathrm{deep}} \cap (\Lambda_k \setminus \{0^n\})$, no 4th deep state is active, so $V_{F_*(T,a)}(x) \equiv 0 \pmod{2^{e_1}}$. If $d_*(T,a) > T_*$, `S0052` forces $V_{F_*(T,a)} \equiv 0$ on an affine subflat of $F_*(T,a)$ containing $\Omega_{T,a}^\circ$, contradicting `S2344`. Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 3.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X1.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X1.md`): Wrong. W2-E's null relation is legal on every reading: a realized deep 3-cell with in-layer hull of dimension $\ge n-2$. Clauses 2, 3 and the first sentence of 1 fail. Only the support bullets stand. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not cited in route 26 Section 3 or the card; codimension reaches it through S2801.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong on re-referee; clauses 2, 3 false by an explicit null-relation example; route 26 Thm 3.1 sound, successors S3878, S3879; emptiness of high hulls has no replacement.
