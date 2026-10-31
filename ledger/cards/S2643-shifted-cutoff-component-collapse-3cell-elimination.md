---
id: S2643
aliases: [S2643]
kind: theorem
title: "Shifted-cutoff component collapse eliminating all shallow-e_3 3-cells and mixed-layer 3-cells with zero auxiliary flats"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S2240, S2242, S2342, S2343, S2640, S4060, S4080, S4081]
assumes: []
concludes: []
related: [S2346, S2403, S2405, S2644, S2645, S4117]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [shifted-cutoff, component-collapse, 3-cell-elimination, mixed-layer-cap, zero-blowup, round31]
superseded_by: S4117
statement_sha: b741530da30c25ba
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $s_l = \tau_l \mathbf{1}_{A_l}$), fix any dimension threshold $T_* \ge k$ and any integer cutoff $e_{\mathrm{cut}} \ge 0$, and define $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, $H_{\le m} = \{l \in H : -v_\varpi(c_l) \le m\}$, and $H_{\ge m} = \{l \in H : -v_\varpi(c_l) \ge m\}$.

1. **(Flat-Preserving Shifted-Cutoff Collapse Off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$):** Assume all pieces in $H_{\ge e_{\mathrm{cut}}+3}$ are $\varpi^3$-normalized via [[S2342]](1), and let $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ be the graph on $H_{\ge e_{\mathrm{cut}}+3}$ with an edge $\{l_1, l_2\}$ whenever there exists $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ such that $T_H(x) \cap H_{\ge e_{\mathrm{cut}}+1} = \{l_1, l_2\}$. Setting $\tilde{c}_l := c_l - c_{\mathrm{root}(\mathcal{K})}$ on each connected component $\mathcal{K}$ of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ and $\tilde{c}_l := c_l$ for all $l \in H_{\le e_{\mathrm{cut}}+2}$ (or applying [[S2640]](3) with $e_{\mathrm{sh}} = e_{\mathrm{cut}}$) produces coefficients $\tilde{c}_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$ for all $l \in H$ on the **exact original high flats** $\{A_l\}_{l \in H}$ such that
   $$\widetilde{G}_H^{(e_{\mathrm{cut}})}(x) := \sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\bigr).$$

2. **(Complete Elimination of All 3-Cells With $e_3 \le e_{\mathrm{cut}}$ and All Mixed-Layer 3-Cells):** In particular, with **zero auxiliary flats created**, $\widetilde{G}_H^{(e_{\mathrm{cut}})}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on:
   - Every 2-cell $C_{\{l_1, l_2\}}^H \setminus U_{\le T_*}$;
   - Every 3-cell $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ ($e_1 = e_2 > e_3$) with $e_3 \le e_{\mathrm{cut}}$ across **all** gap regimes $\delta = e_1 - e_3 = 1$, $\delta = 2$, and $\delta \ge 3$ (since for $\delta \in \{1, 2\}$ all three pieces lie in $H_{\le e_{\mathrm{cut}}+2}$ where $\tilde{c}_l = c_l$, while for $\delta \ge 3$ the top pair $\{l_1, l_2\}$ has $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_3} R \subseteq \varpi^{-e_{\mathrm{cut}}} R$ and $l_3 \in H_{\le e_{\mathrm{cut}}}$ has $\tilde{c}_{l_3} = c_{l_3}$);
   - Every $m$-cell $C_T^H \setminus U_{\le T_*}$ ($m \ge 3$) satisfying $|T \cap H_{\ge e_{\mathrm{cut}}+1}| \le 2$;
   - At $e_{\mathrm{cut}} = 2$: **every mixed-layer 3-cell** $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ of [[S2402]](3) (meeting both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$ with co-locked leaders $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$, which forces $e_3 \le 2$).

3. **(Unconditional Shifted-Cutoff Slicing Inequality):** Setting $T_* := a_{N_{\mathrm{eff}}} - 1 + \lceil \frac{k}{2}(e_{\mathrm{cut}} + 5) \rceil$ ($N_{\mathrm{eff}} = \lfloor (e_{\mathrm{cut}}+2)/2 \rfloor + 2$), for every cover $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ we have unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k\Bigl(a_{N_{\mathrm{eff}}} - 1 + \bigl\lceil \tfrac{k}{2}(e_{\mathrm{cut}} + 5) \bigr\rceil\Bigr) + h_{E_{\mathrm{ov}}}(k).$$

## Description

Extends the zero-blowup component-collapse theorem [[S2343]] from 2-cells to all 3-cells with $e_3 \le e_{\mathrm{cut}}$ (and all $m$-cells having at most $2$ pieces of depth $\ge e_{\mathrm{cut}}+1$). By leaving $H_{\le e_{\mathrm{cut}}+2}$ untouched and collapsing $H_{\ge e_{\mathrm{cut}}+3}$ via $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$, every $\delta \in \{1, 2\}$ 3-cell with $e_3 \le e_{\mathrm{cut}}$ has $e_1 = e_2 \le e_{\mathrm{cut}} + 2$ and is untouched, while every $\delta \ge 3$ 3-cell with $e_3 \le e_{\mathrm{cut}}$ has $\tau_{l_2} = -\tau_{l_1}$ on the top pair and an untouched third piece $l_3$. At $e_{\mathrm{cut}} = 2$, this eliminates all mixed-layer 3-cells of [[S2402]](3) with zero flat blowup.

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 4 (Theorem 4.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the proof invokes S2342, S2343, S2402(3), S0052 only.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 18 never names S2344; parity is S2400, already in uses.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 3 closes the exchanged web off $U\cup E_{\mathrm{ov}}$, which is S4060 at $e=e_{\mathrm{cut}}+2$. Read $a_{N_{\mathrm{eff}}}$ as $a_N$; the index has no definition.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Overclaimed. Clauses 1, 2 stand. Clause 3 uses $a_{N_{\rm eff}}$, defined nowhere; proof reaches only $a_N$ with $N=\binom nk$. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: gap at least 3 phases are S4080(2); the mixed-layer step needs only $e_3\le2$, S4081(3).
- 2026-10-30 attacks/round36-referee/Z4-report.md: Overclaimed in attacks/round36-referee/referee-N05.md; $a_{N_{eff}}$ is undefined and the proof reaches $a_N$. Corrected in S4117, where clause 2 drops two false brackets.
