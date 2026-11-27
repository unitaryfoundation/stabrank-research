---
id: S3893
aliases: [S3893]
kind: theorem
title: Pair-hub absorption inequality at k = 7 and the conditional rank bound (n/log n)^(7/3)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0047, S2342, S2880, S3885, S3797, S4090]
assumes: []
concludes: []
related: [S3029, S3025, S0622, S0623, S3883]
proofs: [attacks/round35-repair/W2-F-note.md#sec-5]
referees: [attacks/round37-referee/referee-R02.md]
superseded_by:
tags: [round35, Dicke, k7, pair-hub, ov5-jump, superquadratic-reduction]
lean:
statement_sha: 545080979e8c8db9
---

## Statement

Let $k = 7$, $e_{\mathrm{sh}} = 0$, $T_* = a_N - 1 + \lceil 35/2 \rceil$, $D_7$ as in [[S2420]], and let $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a $\varpi^3$-normalized decomposition ([[S2880]]) with $M = \chi(D^n_7)$. Let $\mathcal{P}_{\mathrm{hub}} \subseteq \binom{H_{\mathrm{deep}}}{2}$ be a family of pairs such that each $A_{12} := A_{l_1} \cap A_{l_2}$ has dimension $> T_*$ and satisfies one of the regimes of [[S3885]], and let $B_1 := |\mathcal{P}_{\mathrm{hub}}| \le \binom{M}{2}$. With $\Delta_3^{\mathrm{in}} := \Delta_3(H_{\mathrm{deep}}) \cap \Lambda_7$, $\Delta_3^{\mathrm{out}} := \Delta_3(H_{\mathrm{deep}}) \setminus \Lambda_7$ and $\Delta_{3, \mathrm{rem}}^{\mathrm{in}} := \Delta_3^{\mathrm{in}} \setminus \bigcup_{\mathcal{P}_{\mathrm{hub}}} A_{12}$,
$$\binom{n}{7} \le (1 + B_1) M \cdot D_7(T_*) + \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + h_{\Delta_3^{\mathrm{out}}}(7) + \sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hub}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}))}(7),$$
where each $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})) \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*}(A_{12})$. If the last three terms sum to at most $(1 - \delta)\binom{n}{7}$ for some $\delta \in (0, 1]$, then $\chi(D^n_7) = \Omega_\delta((n / \log n)^{7/3})$, which is $\omega(n^{2.33})$.

## Description

Successor of the $k = 7$ bullet of S3029(3). The inequality is the sealed one with $\binom{M}{2}$ kept as $B_1$. The rate is corrected: with S2420's $D_7$ one has $D_7(T_*) = \Theta((\log n)^7)$, so $M^3 \gg n^7 / (\log n)^7$ and $M = \Omega_\delta((n/\log n)^{7/3})$, not $\Omega_\delta(n^{7/3} / \log n)$. The route's own section 6 prose already says $(n/\log n)^{7/3}$. The conclusion $\omega(n^{2.33})$ survives.

"Hub-regular" is replaced by the regimes of S3885, so the card does not rest on S3023(2b). The hypothesis on the residual is open; nothing here settles S0622.

By S0623, if the hypothesis holds for all large $n$, then $\chi(T^{\otimes m}) \ge m^{2 + \epsilon'}$ for every $\epsilon' < 1/3$.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 5.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 6.1(3).
- `attacks/round35-repair/referee-R13.md`, S3029 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3029(3), k = 7.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; slicing comes from S3885.
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_7$; the sealed citation means S4090, same definition.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Correct. S2880(3), $h$ subadditive, $h_S(7)=|S|$ on the layer, (SI) from S3885 on each $A_{12}$. Containment from $s_{\mathrm{deep}} \ge 2$. $1+B_1 \le M^2$ gives the rate. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
