---
id: S2343
slug: spanning-tree-pair-web-exchange-eliminating-m2-blowup
title: Spanning-tree pair-web coefficient exchange eliminating the quadratic piece blowup in S2243
kind: theorem
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N52.md]
priority: archived
tags: [pair-web, spanning-tree, coefficient-exchange, valuation-descent, H-deep]
uses: [S0001, S2242, S2342, S2240]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: 77ec60fee8a6f829
---

## Statement

In the setting of S2142 and S2241-S2243, let $t = \sum_{l \in L} c_l s_l + \sum_{l \in H} c_l s_l$ be a stabilizer decomposition with shallow threshold $e_{\mathrm{sh}} \ge 0$, deep high index set $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$, and multiplicity-3 overlap locus $E_{\mathrm{ov}} := \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.

Then there exist modified coefficients $\{\tilde{c}_l\}_{l \in H_{\mathrm{deep}}} \subset K$ on the **exact same original high stabilizer pieces** $\{s_l\}_{l \in H_{\mathrm{deep}}}$ (supported on the original flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$ with $\dim A_l > T_*$) such that:
1. **(Pointwise equality off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$)** For every $x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})\bigr)$,
   $$
   \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} c_l s_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
2. **(Uniform $\varpi$-adic valuation bound)** Every modified coefficient satisfies
   $$
   \tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}} + 2)} R \qquad \text{for all } l \in H_{\mathrm{deep}},
   $$
   that is, $\max_{l \in H_{\mathrm{deep}}} \bigl(-v_\varpi(\tilde{c}_l)\bigr) \le e_{\mathrm{sh}} + 2$.
3. **(Zero auxiliary flat creation)** No pairwise intersection pieces $\mathbf{1}_{A_l \cap A_{l'}}$ are introduced: the high piece count remains $|H|$ (compared to $|H| + \binom{|H_{\mathrm{deep}}|}{2}$ in S2243), and every high flat in the exchanged decomposition has dimension $> T_*$.

## Proof / Evidence

Normalize the phases $\tau_l$ ($l \in H_{\mathrm{deep}}$) via S2342(1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ with $r_l \in R$. Let $X_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. For every $x \in X_2$, the active deep index set $J(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\}$ has size $|J(x)| \in \{0, 1, 2\}$:
- If $|J(x)| = 0$, then $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = 0 = t_{\mathrm{deep}}(x)$ for any choice of $\{\tilde{c}_l\}$.
- If $|J(x)| = 1$, say $J(x) = \{l\}$, then $x \in C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, so by S2241 we already have $e_l \le e_{\mathrm{sh}}$ (contradicting $l \in H_{\mathrm{deep}}$); hence $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ for all $l \in H_{\mathrm{deep}}$.
- If $|J(x)| = 2$, say $J(x) = \{l_1, l_2\}$, then $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ defines an edge $\{l_1, l_2\} \in E_2$ of the deep 2-cell graph $G_2 = (H_{\mathrm{deep}}, E_2)$.

Let $\mathcal{K} \subseteq H_{\mathrm{deep}}$ be any connected component of $G_2$. By S2241(2), all vertices $l \in \mathcal{K}$ share a common valuation depth $e_{\mathcal{K}}$.
- **Case 1 ($e_{\mathcal{K}} \le e_{\mathrm{sh}} + 2$):** Set $\tilde{c}_l := c_l$ for all $l \in \mathcal{K}$. Then $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ trivially, and $\tilde{c}_{l_1} s_{l_1}(x) + \tilde{c}_{l_2} s_{l_2}(x) = c_{l_1} s_{l_1}(x) + c_{l_2} s_{l_2}(x)$ on every 2-cell edge of $\mathcal{K}$.
- **Case 2 ($e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$):** Fix a root vertex $l_0 \in \mathcal{K}$ and set
  $$
  \tilde{c}_l := c_l - c_{l_0} \qquad \text{for every } l \in \mathcal{K}.
  $$
  By S2342(3), $\tilde{c}_l = c_l - c_{l_0} \in \varpi^{-e_{\mathrm{sh}}} R \subseteq \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in \mathcal{K}$ (with $\tilde{c}_{l_0} = 0$). Now let $\{l_1, l_2\} \in E_2$ be any edge in $\mathcal{K}$ and let $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. By S2342(2), $s_{l_2}(x) = -s_{l_1}(x)$, so
  $$
  \tilde{c}_{l_1} s_{l_1}(x) + \tilde{c}_{l_2} s_{l_2}(x) = (\tilde{c}_{l_1} - \tilde{c}_{l_2}) s_{l_1}(x) = \bigl((c_{l_1} - c_{l_0}) - (c_{l_2} - c_{l_0})\bigr) s_{l_1}(x) = (c_{l_1} - c_{l_2}) s_{l_1}(x) = c_{l_1} s_{l_1}(x) + c_{l_2} s_{l_2}(x).
  $$
Thus on every $x \in X_2$, $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} c_l s_l(x)$ holds identically, and every $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.

## Obstructions / Notes

- This theorem strictly supersedes S2243: instead of decomposing the deep sum edge-by-edge into $\binom{|H_{\mathrm{deep}}|}{2}$ pairwise intersection indicators $\mathbf{1}_{A_l \cap A_{l'}}$ (which suffered from both the quadratic $\binom{m}{2}$ piece blowup and the uncontrolled dimension of $A_l \cap A_{l'}$), shifting $c_l \mapsto c_l - c_{l_0}$ on each connected component of $G_2$ preserves every 2-cell value on the **original** high pieces $\{s_l\}_{l \in H_{\mathrm{deep}}}$ while dropping all deep valuations to $\le e_{\mathrm{sh}} + 2$ (and setting one root coefficient $\tilde{c}_{l_0} = 0$ per component of depth $\ge e_{\mathrm{sh}}+3$).

## History

- 2026-10-30 Card and proof contain no layer count; S0065 is cited only near a definition of $D_k$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N52.md`): Minor. All three clauses proved; route proof needs only S2240(1)-(2). Card proof cites S2241 where S2240(2) and S2242(1) are meant, a one-line repair; S2240 missing from `uses`. |
- 2026-10-31 Per attacks/round36-referee/referee-N52.md, S2240 gives the congruence and 1-cell emptiness, S2241 is miscited, and S2142, S2243 are setting and comparison only.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
