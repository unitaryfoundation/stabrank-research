---
id: S3085
title: "Exact Unit-Pivot 3-Cell Shift Identity and Downward 2-3 Forest Component Collapse"
kind: theorem
status: refereed
priority: archived
tags: [dicke-state, stabilizer-rank, component-collapse, 3-cells, downward-forest-shift, zero-valuation-loss]
uses: [S0001, S0041, S0164, S2343, S2681, S2682, S2342, S3750, S3926, S4117]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove the exact unit-pivot 3-cell shift identity and downward 2-3 forest component collapse with zero valuation loss across arbitrarily many shells."}
referees: [attacks/round35-repair/referee-R14.md]
statement_sha: 136f6bc99ee5c8c7
---

## Statement

Fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ and let $G_{\ge e_{\mathrm{cut}}+2} = (L, E_2)$ be the 2-cell locking graph at threshold $e_{\mathrm{cut}} + 2$ (`S2643`), whose connected components $\mathcal{K} \in \operatorname{Comp}(G_{\ge e_{\mathrm{cut}}+2})$ have component shifts $d_l = -\zeta_{\mathrm{root}, l} c_{\mathrm{root}(\mathcal{K})}$ ensuring $c'_l = c_l + d_l \in \varpi^{-(e_{\mathrm{cut}}+1)} R$ and zero net discrepancy on every pure 2-cell core with $e_{\mathrm{diff}} \ge e_{\mathrm{cut}} + 2$.

Let $T = \{l_1, l_2, l_3\}$ be a deep 3-cell with $e_1 = e_2 > e_3 \ge e_{\mathrm{cut}} + 3$ locked on branch $b \in \{1, 2, 3, 4\}$ with phase relations $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$ and $\tau_{l_3}(x) = \eta_b\tau_{l_1}(x)$ on $\Omega_{T, b}^\circ$ (Theorem `S3081`).

1. **Exact Unit-Pivot 3-Cell Shift Identity:** For any shift tuple $(d_{l_1}, d_{l_2}, d_{l_3}) \in K^3$, the net shift discrepancy $\Delta_{T, b}(x) := \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ on $\Omega_{T, b}^\circ$ satisfies the exact identity
   $$\Delta_{T, b}(x) = \Big(\overline{\eta_b}\big(d_{l_1} + \zeta_b d_{l_2}\big) + d_{l_3}\Big)\tau_{l_3}(x) \qquad \forall x \in \Omega_{T, b}^\circ.$$
   Setting the **downward 3-cell shift propagation rule**
   $$d_{l_3} := -\overline{\eta_b}\big(d_{l_1} + \zeta_b d_{l_2}\big)$$
   achieved with the **unit pivot coefficient** $1 \in R^\times$ on $d_{l_3}$ yields:
   - **Exact Zero Discrepancy on $\Omega_{T, b}^\circ$:** $\Delta_{T, b}(x) \equiv 0$ identically on $\Omega_{T, b}^\circ$;
   - **Collapsed Shifted Coefficient in $\varpi^{-e_{\mathrm{cut}}} R$:** If the shifted leader coefficients $c'_{l_j} := c_{l_j} + d_{l_j}$ ($j = 1, 2$) satisfy $c'_{l_1} + \zeta_b c'_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, then the shifted third-piece coefficient $c'_{l_3} := c_{l_3} + d_{l_3}$ satisfies
     $$c'_{l_3} = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \overline{\eta_b}\big(c'_{l_1} + \zeta_b c'_{l_2}\big) \in \varpi^{-e_{\mathrm{cut}}} R,$$
     with **zero valuation loss** regardless of the gap $\delta = e_1 - e_3 \ge 1$.
2. **Iterated Downward 2–3 Forest Component Collapse:** Suppose a directed acyclic 2–3 forest $\mathcal{F}_{2,3}$ of directed 3-cell branch stars $(l_1, l_2; b) \to \mathcal{S}_b(l_1, l_2)$ is formed in descending shell order from higher shells ($e_1 = e_2$) to lower shells ($e_3 \ge e_{\mathrm{cut}} + 3$), where each newly entered 2-cell component $\mathcal{K}(l_3)$ has a unique incoming directed 3-cell parent star $(l_1, l_2; b)$ whose leaders satisfy $c'_{l_1} + \zeta_b c'_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ (in particular, this holds automatically whenever $\mathcal{K}(l_1) = \mathcal{K}(l_2)$ on the 2-cell branch $\zeta_b = -\bar{\zeta}_{12}$ with root chosen so $c'_{l_1}, c'_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$). Propagating
   $$d_{l_3} := -\overline{\eta_b(l_1, l_2)}\big(d_{l_1} + \zeta_b d_{l_2}\big), \qquad d_u := \zeta_{l_3, u}\, d_{l_3} \quad (\forall u \in \mathcal{K}(l_3))$$
   downward along $\mathcal{F}_{2,3}$ ensures across **arbitrarily many cascade levels**:
   - Every piece $u$ in the expanded 2–3 forest $\widehat{\mathcal{K}}_3$ satisfies $\tilde{c}_u = \varpi^{e_{\mathrm{cut}}} c'_u \in R$;
   - Every pure 2-cell core inside $\widehat{\mathcal{K}}_3$ and every tree-pivoted 3-cell branch slice $\Omega_{T, b}^\circ$ in $\mathcal{F}_{2,3}$ has **identically zero** shift discrepancy $\Delta(x) \equiv 0$, requiring **zero auxiliary compensating flats**.

## Proof Sketch

On $\Omega_{T, b}^\circ$, substituting $\tau_{l_1}(x) = \overline{\eta_b}\tau_{l_3}(x)$ and $\tau_{l_2}(x) = \zeta_b\overline{\eta_b}\tau_{l_3}(x)$ into $\sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ yields (1) immediately. Adding $c'_{l_3} = c_{l_3} + d_{l_3} = c_{l_3} - \overline{\eta_b}(d_{l_1} + \zeta_b d_{l_2})$ and writing $d_{l_j} = c'_{l_j} - c_{l_j}$ gives $c'_{l_3} = (c_{l_3} + \overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2})) - \overline{\eta_b}(c'_{l_1} + \zeta_b c'_{l_2}) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \overline{\eta_b}(c'_{l_1} + \zeta_b c'_{l_2})$. By Theorem `S3081`(3) with $e_{\mathrm{sh}} = e_{\mathrm{cut}}$ (since $e_3 \ge e_{\mathrm{cut}} + 3$), $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{cut}}} R$; since $\overline{\eta_b} \in \mu_4 \subset R^\times$ is a unit, $c'_{l_1} + \zeta_b c'_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ implies $c'_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$ with no division by $\varpi^\delta$. Inducting downward along the DAG $\mathcal{F}_{2,3}$ and propagating within each 2-cell component via `S2643` proves (2).

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3085).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Minor. (6.1)-(6.3) and the induction check. Setup's threshold $e_{\mathrm{cut}}+2$ and $\varpi^{-(e_{\mathrm{cut}}+1)}R$ are wrong, unused: forest pieces have depth $\ge e_{\mathrm{cut}}+3$, S2342(3) applies
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: S3081, S3084, S3080 replaced by S3750, S2342 (R14), so the card escapes the taint of S3081.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: re-pointed (R14 Minor, yes); read $\mathcal S_b$ as S3926's star; shifts use $c'=c+d$, opposite to S3920, admissible wherever $d$ is constant on 2-cell edges.
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 40 section 6 cites neither; the phases are hypotheses from S3750.
- 2026-10-30 attacks/round36-referee/Z4-report.md: uses the cutoff setting and graph of S2643, unchanged in S4117.
- 2026-10-30 Round 36: route 40 sections 6, 7 never cite S2683; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
