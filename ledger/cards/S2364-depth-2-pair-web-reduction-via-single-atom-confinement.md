---
id: S2364
kind: theorem
title: "Depth-2 Pair-Web Reduction via Single-Atom Confinement"
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0420, S0425, S0620, S0623, S2240, S2241, S2242, S2243, S2260, S2262, S2263]
assumes: []
concludes: []
related: [S1120, S1124, S2140, S2362, S2363, S0622, S2149, S2880]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
referees: []
tags: [dicke-states, 2-adic, pair-web, protrusion-trapping, single-atom-confinement, stabilizer-rank]
superseded_by: S2880
statement_sha: 5fdc783a435562cb
---

## Statement

Let $\sum_{l=1}^r c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ be an exact stabilizer decomposition in the framework of `S2240`--`S2244`, where $R = \mathbb{Z}[\zeta_8]$, $\varpi = 1 - \zeta_8$, $e_l = -\min(0, v_\varpi(c_l))$, and $H \subseteq [n]$ is a $T_*$-trapping core matching union (`S2240`) with residual ambient cube $Q_H \cong \mathbb{F}_2^{n-|H|}$ and shallow background cap $e_{\mathrm{sh}} = \max_{l \in \mathcal{F}_{\mathrm{sh}}} e_l$. Suppose the $H$-survival hypothesis (`S2241(H-surv)`) and the disjoint pair-web matching hypothesis (`S2242(H-pair)`) hold on $Q_H$, so that the surviving deep pieces on $Q_H$ partition into disjoint same-flat pairs $P = \{l_1, l_2\}$ with $A'_{l_1} = A'_{l_2} =: A_P \subseteq Q_H$ and deepest pair depth $e_P = \max(e_{l_1}, e_{l_2}) \ge e_{\mathrm{sh}} + 3$. Then:

1. **(Single-Atom Replacement Outside $U_{\le T_*}$ Without Smith Penalty).** By Single-Atom Confinement (`S2242(2)`), on the non-trapped region $C_P^{\mathrm{deep}} \setminus U_{\le T_*}$ of each deep pair $P = \{l_1, l_2\}$, the pair sum satisfies $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) \ge -e_{\mathrm{sh}}$ pointwise. Consequently:
   - Either $\tau_{l_1}|_{A_P}$ and $\tau_{l_2}|_{A_P}$ differ by a constant phase $\zeta_8^\delta \in R^\times$ on $A_P$ and $c_{l_1} + c_{l_2}\zeta_8^\delta = \tilde{c}_P$ has $2$-adic depth $-\min(0, v_\varpi(\tilde{c}_P)) \le e_{\mathrm{sh}}$, in which case the pair $P = \{l_1, l_2\}$ collapses identically on all of $A_P$ to a **single** stabilizer piece $\tilde{c}_P \tau_{l_1}\mathbf{1}_{A_P}$ of depth $\le e_{\mathrm{sh}}$ (eliminating both deep atoms $l_1, l_2$ globally on $Q_H$ without the $+2$ depth loss of `S0425`);
   - Or $\tau_{l_1}^{-1}\tau_{l_2}|_{A_P}$ is non-constant on $A_P$, in which case the locus where $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) \ge -(e_P - 3)$ is contained in a single affine hyperplane $H_P \subsetneq A_P$ (`S0425`), forcing the entire complement half-flat $A_P \setminus H_P$ of size $\frac{1}{2}|A_P|$ to lie inside $U_{\le T_*}(Q_H)$:
     $$A_P \setminus H_P \subseteq C_P^{\mathrm{deep}} \cap U_{\le T_*}(Q_H).$$

2. **(Depth-$2$ Reduction of the Residual Pair-Web Deficit).** Replacing the 4-layer Smith normal form bound (`S2243`, which used `S0425` to rewrite each pair $P$ at depth $e_P - 2$ and required $\mu_R(\widetilde{G}_H) \le 4$) by the Single-Atom Replacement of part (1) reduces the residual $R$-module layer budget on $Q_H \setminus U_{\le T_*}(Q_H)$ from $4$ layers ($e_{\mathrm{sh}}+1, \dots, e_{\mathrm{sh}}+4$) to **$2$ layers** ($e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2$):
   $$\mu_R(\widetilde{G}_H^{\mathrm{red}}) \le 2, \qquad d_{\max}(\widetilde{M}_H^{\mathrm{red}}) \le 2(T_* - k).$$

3. **(Sharpened Trapping Threshold $T_* = a_N + \lceil 5k/2 \rceil$).** Under the hypotheses of `S2244` (`(H-surv)` and `(H-pair)`), the reduced layer budget $\mu_R(\widetilde{G}_H^{\mathrm{red}}) \le 2$ lowers the trapping threshold required to force an exact super-polynomial lower bound $r = \Omega(n^{\delta k})$ from $T_* = a_N + \lceil 7k/2 \rceil$ (`S2244`, $24$ layers at $k=6$) to
   $$T_*^{\mathrm{red}} = a_N + \left\lceil \frac{5k}{2} \right\rceil \qquad (18\text{ layers at }k=6,\text{ or }T_*^{\mathrm{red}} = a_N + \left\lceil \frac{3k}{2} \right\rceil + 1 = 13\text{ layers when }\mu_R = 1).$$

## Proof

1. Let $P = \{l_1, l_2\}$ be a deep pair on $Q_H$ with $A'_{l_1} = A'_{l_2} = A_P$ and $e_P = \max(e_{l_1}, e_{l_2}) \ge e_{\mathrm{sh}} + 3$. By Single-Atom Confinement (`S2242(2)`), every point $x \in C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H)$ is covered by the pair $P$ and by no other deep pair $P' \ne P$; since the target $\mathbf{1}_{\Lambda_k}$ is $R$-integral ($v_\varpi = 0$) and the shallow background has depth $\le e_{\mathrm{sh}}$, the pair sum $S_P(x) := c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$ must have $v_\varpi(S_P(x)) \ge -e_{\mathrm{sh}} \ge -(e_P - 3)$ at every $x \in C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H)$.
   Now analyze $S_P(x)$ on the affine flat $A_P$ using the classification of `S0425`:
   - If $e_{l_1} \ne e_{l_2}$, then $v_\varpi(S_P(x)) = -e_P$ at every $x \in A_P$, so $C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H) = \emptyset$.
   - If $e_{l_1} = e_{l_2} = e_P$, write $c_{l_i} = \varpi^{-e_P} u_i$ with $u_i \in R \setminus \varpi R$. For any $x \in A_P$, $\varpi^{e_P} S_P(x) = u_1 \tau_{l_1}(x)(1 + (u_2/u_1)\tau_{l_1}(x)^{-1}\tau_{l_2}(x))$. By `S0425`, the ratio $\eta(x) := \tau_{l_1}(x)^{-1}\tau_{l_2}(x) = \zeta_8^{\Delta q(x)}$ on $A_P$ is either constant, affine-linear of order $2$ or $4$, or bent quadratic:
     - If $\Delta q$ is bent quadratic on a non-trivial subspace of $A_P$, the Walsh--Hadamard decomposition of `S0425` expresses $S_P|_{A_P}$ as a linear combination of $\tau$-states at valuation $\ge -e_P + 2$, and at least half of the points of $A_P$ have exact valuation $-e_P, -(e_P-1),$ or $-(e_P-2) < -(e_P - 3) \le -e_{\mathrm{sh}}$.
     - If $\Delta q$ is affine-linear and non-constant on $A_P$, then $\eta(x)$ takes at least two distinct values on two complementary half-flats $H_P$ and $A_P \setminus H_P$ of $A_P$ differing by a factor of $-1$ or $\pm i$. Since $v_\varpi((1 + \alpha) - (1 - \alpha)) = v_\varpi(2\alpha) = 4$ and $v_\varpi((1 + \alpha) - (1 \pm i\alpha)) = v_\varpi((1\mp i)\alpha) = 2$, on at least one of the two half-flats $A_P \setminus H_P$ we have $v_\varpi(\varpi^{e_P}S_P(x)) \le 2$, i.e., $v_\varpi(S_P(x)) \le -(e_P - 2) < -(e_P - 3) \le -e_{\mathrm{sh}}$. Hence no point of $A_P \setminus H_P$ can lie in $C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H)$.
     - Finally, if $\eta(x) = \zeta_8^\delta$ is constant on $A_P$, then $S_P(x) = (c_{l_1} + c_{l_2}\zeta_8^\delta)\tau_{l_1}(x)\mathbf{1}_{A_P}(x)$ is already a single stabilizer piece $\tilde{c}_P \tau_{l_1}\mathbf{1}_{A_P}$ across all of $A_P$. Whenever $C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H) \ne \emptyset$, evaluating at any $x \in C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H)$ forces $v_\varpi(\tilde{c}_P) \ge -e_{\mathrm{sh}}$, so $P$ collapses globally on $Q_H$ to a single shallow piece of depth $\le e_{\mathrm{sh}}$.

2. In `S2243`, the $4$-layer window $e_{\mathrm{sh}} + 1 \le e \le e_{\mathrm{sh}} + 4$ arose because arbitrary same-flat pairs $P$ of depth $e_P = e_{\mathrm{sh}} + 4$ could only be reduced to depth $e_P - 2 = e_{\mathrm{sh}} + 2$ via `S0425`. By part (1), any deep pair $P$ with $e_P \ge e_{\mathrm{sh}} + 3$ whose non-trapped deep core $C_P^{\mathrm{deep}} \setminus U_{\le T_*}(Q_H)$ is non-empty either collapses globally to a single piece of depth $\le e_{\mathrm{sh}}$ (contributing $0$ to the quotient module $\widetilde{M}_H$ modulo $\varpi^{-e_{\mathrm{sh}}}R$) or has $A_P \setminus H_P \subseteq U_{\le T_*}(Q_H)$. Thus only pairs of depth $e_P \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$ can survive nontrivially outside $U_{\le T_*}(Q_H)$ without half-flat trapping, giving $\varpi^2 \widetilde{G}_H^{\mathrm{red}} = 0$, $\mu_R(\widetilde{G}_H^{\mathrm{red}}) \le 2$, and $d_{\max}(\widetilde{M}_H^{\mathrm{red}}) \le 2(T_* - k)$ by `S0622` and `S0623`.

3. Substituting $\mu_R(\widetilde{G}_H^{\mathrm{red}}) \le 2$ into the degree-deficit balance of `S2244` (`S2149`) replaces the deficit $4(T_* - k) - 3(T_* - a_N - k/2)$ by
   $$2(T_* - k) - 3\left(T_* - a_N - \frac{k}{2}\right) = 3a_N - \frac{k}{2} - T_*.$$
   Setting $T_* = a_N + \lceil 5k/2 \rceil$ gives $3a_N - k/2 - T_* \le 2a_N - 3k < 0$ (since $a_N \le k + v_2(k!) < 2k$ for $k \ge 3$), forcing the residual deep subsystem to vanish on $Q_H \setminus U_{\le T_*}(Q_H)$.

## Notes

- This theorem resolves why the $+2$ Smith normal form penalty of `S0425` was over-counted in the $4$-layer window of `S2243`: `S0425` applies to an isolated pair in vacuum, whereas on the non-trapped core $C_P^{\mathrm{deep}} \setminus U_{\le T_*}$ the pair sum $S_P(x)$ is already pinned to shallow depth $\le e_{\mathrm{sh}}$ by Single-Atom Confinement (`S2242(2)`).
- Lowering the trapping threshold from $a_N + \lceil 7k/2 \rceil$ ($24$ layers at $k=6$) to $a_N + \lceil 5k/2 \rceil$ ($18$ layers at $k=6$) removes $k = 6$ full layers from the 24-layer protrusion bottleneck analyzed in Round 30 (`29-referee-24-layer-protrusion.md`).

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: missing step: (H-surv), (H-pair) and the degree-deficit balance exist in no sealed card, and $a_N<2k$ is the reading S3261 failed on. Route 04 Thm 5.1 is another statement.
- 2026-10-31 Clause 1 second bullet false: $c(1+(-1)^{x_1})$ at $v(2)=4$; hypotheses undefined; true content is S2242(2),(3) and S2880; see attacks/round38-prove/P11-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q20.md` confirmed the rejection of the sealed text.
