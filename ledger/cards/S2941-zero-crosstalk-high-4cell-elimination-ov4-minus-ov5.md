---
id: S2941
aliases: [S2941]
slug: zero-crosstalk-high-4cell-elimination-ov4-minus-ov5
kind: theorem
title: Zero-crosstalk 4-cell residual pruning and elimination of high-dimension deep 4-cells on Ov4 minus Ov5
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0425, S2240, S2260, S2343, S2462, S2940, S3790, S0041, S4060, S4163, S4170]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R08.md]
tags: [zero-crosstalk, deep-4-cell, ov4, ov5, high-cell-elimination, layer-slicing, round31, wave3]
statement_sha: 4203bcee13cf6883
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and a dimension threshold $T_*^{(4)} \ge k$, and define $L, H, U_{\le T_*^{(4)}}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ at cutoff $T_*^{(4)}$. For each realized deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}} \ne \emptyset$) and each $a \in W_T$ with $\Omega_{T,a}^\circ \ne \emptyset$, let $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T$. Define the residual low-dimension 4-cell locus
$$\mathrm{Ov}_4^{\mathrm{lo}}\big(H_{\mathrm{deep}}, T_*^{(4)}\big) \setminus U_{\le T_*^{(4)}} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{4}} \ \bigsqcup_{\substack{a \in W_T \\ \dim F_*(T,a) \le T_*^{(4)}}} \Omega_{T,a}^\circ.$$
Then:

1. (**Local real-phase replacement on $F_*(T,a)$ at depth $\le e_{\mathrm{sh}} + 4$, and $\le e_{\mathrm{sh}} + 2$ on rank-$\le 3$ or non-$H_4$ fibres**) For every $T \in \binom{H_{\mathrm{deep}}}{4}$ and $a \in W_T$ with $\Omega_{T,a}^\circ \ne \emptyset$, let $\rho_{T,a} := \mathrm{rank}(N_{\Omega_{T,a}^\circ}) \le 4$. By `S2940`(4), `S0425`, `S2260`, and `S2462`(2), there exist replacement coefficients $(f_{l,T,a})_{l \in T}$ satisfying
   $$f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}} + s_{\mathbb{R}}(\rho_{T,a}))} R \subseteq \varpi^{-(e_{\mathrm{sh}} + 4)} R \qquad \forall l \in T,$$
   such that $\sum_{l \in T} f_{l,T,a}\tau_l(x) = g_T^{\mathrm{deep}}(x) = t_{\mathrm{deep}}(x)$ for all $x \in \Omega_{T,a}^\circ$. Moreover, whenever $\rho_{T,a} \le 3$ or $N_{\Omega_{T,a}^\circ}^{\mathbb{R}}$ is not an $H_4$-Hadamard block (`S2464`, `S2903`(1)), we have $f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}} + 2)} R$ for all $l \in T$.

2. (**Zero downward leakage and zero horizontal crosstalk outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$**) For each $(T,a)$ with $|T| = 4$ and $\dim F_*(T,a) > T_*^{(4)}$, define $\widehat{c}_{l,T,a} := \tilde{c}_l + \sum_{S \subset T, |S|=3, l \in S, \dim F_*(S,a|_S) > T_*^{(4)}} (f_{l,S,a|_S} - \tilde{c}_l)$ and the high-4-cell correction
   $$\tilde{h}_{T,a}(x) := \sum_{l \in T} \big(f_{l,T,a} - \widehat{c}_{l,T,a}\big) \tau_l(x) \mathbf{1}_{F_*(T,a)}(x), \qquad f_{l,T,a} - \widehat{c}_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}}+4)} R.$$
   By `S2940`(1)–(2), the corrections $\{\tilde{h}_{T,a}\}_{|T|=4, \dim F_*(T,a) > T_*^{(4)}}$ are supported on affine flats of dimension $\ge T_*^{(4)} + 1$, vanish identically on $\mathbb{F}_2^n \setminus \mathrm{Ov}_4(H_{\mathrm{deep}})$, and have strictly disjoint supports on $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$.

3. (**Unconditional elimination of high-dimension deep 3-cells and 4-cells at zero closure cost**) Setting $T_*^{(4)} := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 7)\rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$; at $e_{\mathrm{sh}} = 0$, $T_*^{(4)} = a_3 - 1 + \lceil 7k/2\rceil$), every high-dimension 3-cell parity hull ($\dim F_*(T_3, a_3) > T_*^{(4)}$) and every high-dimension 4-cell parity hull ($\dim F_*(T_4, a_4) > T_*^{(4)}$) is eliminated at zero closure cost without any $\binom{M}{3}$ or $\binom{M}{4}$ inflation of $T_*^{(4)}$, yielding for every cover $E_{\mathrm{ov}, 3}^{\mathrm{lo}} \supseteq \mathrm{Ov}_3^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}}$, $E_{\mathrm{ov}, 4}^{\mathrm{lo}} \supseteq \mathrm{Ov}_4^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}}$, and $E_{\mathrm{ov}, 5} \supseteq \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$:
   $$\binom{n}{k} \le |L| \cdot D_k\big(T_*^{(4)}\big) + h_{E_{\mathrm{ov}, 3}^{\mathrm{lo}}}(k) + h_{E_{\mathrm{ov}, 4}^{\mathrm{lo}}}(k) + h_{E_{\mathrm{ov}, 5}}(k).$$

## Description

Extends `S2802` from deep 3-cells ($\mathrm{Ov}_3 \setminus \mathrm{Ov}_4$) to deep 4-cells ($\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$). Because distinct 4-cell parity hulls $F_*(T,a) \ne F_*(T',a')$ have intersection contained in $\mathrm{Ov}_5(H_{\mathrm{deep}})$ and vanish outside $\mathrm{Ov}_4(H_{\mathrm{deep}})$, all high-dimension 4-cell parity hulls ($\dim F_*(T,a) > T_*^{(4)}$) are absorbed into the high web and annihilated by `S0052` at zero closure cost.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 2, Theorem 2.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Minor. Is the $\mu_0=4$ case of Thm 2.2; rank and non-$H_4$ depths follow from S2462(2), S2464(2). Slips: 3-cell $f_{l,S,b}$ undefined on the card, $a_3$ written for $a_N$. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: non-$H_4$ depth $e_{\mathrm{sh}}+2$ on a 4-column punctured fibre; S3790 has no all-ones-row hypothesis; keeps R08 verdict Minor.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: $D_k$ citations should become S0041 (R08).
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 33 Thm 2.2(3) applies S0052 / S2345(1) with an exception set; that is S4060. $D_k$ is S0041's (R08).
- 2026-10-30 Uses clause 1 only, unchanged in S4163, attacks/round36-referee/Z9-report.md.
- 2026-10-30 $k\ge2$: route 33 applies closure with an exception set, S4170(3); no layer count of S0065 is cited; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
