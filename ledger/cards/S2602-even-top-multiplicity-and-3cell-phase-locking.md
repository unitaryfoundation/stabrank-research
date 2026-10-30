---
id: S2602
aliases: [S2602]
kind: lemma
title: Even top-valuation multiplicity law and deep 3-cell relative phase-atom locking over Z_(2)[i]
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S2240, S2241, S2242]
assumes: []
concludes: []
related: [S2149, S2243, S2244]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-2, scripts/round31_argon_audit.py]
referees: []
superseded_by: S3820
tags: [2-adic, top-multiplicity, parity-law, 3-cell, phase-locking, outside-layer]
statement_sha: f8867fcc3859936f
---

## Statement

Let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$. For every $m \ge 1$, units $u_1, \dots, u_m \in R^\times$, and phases $\tau_1, \dots, \tau_m \in \mu_4 = \{\pm 1, \pm i\}$, $\sum_{l=1}^m u_l \tau_l \equiv m \pmod{\varpi}$; in particular, $\sum_{l=1}^m u_l \tau_l \not\equiv 0 \pmod{\varpi}$ whenever $m$ is odd. Consequently, in any decomposition $t = \sum_{l=1}^M c_l \mathbf{1}_{A_l}\tau_l = \mathbf{1}_{\Lambda_k}$ with low-dimension union $U_{\le T_*}$ and deep cutoff $e_{\mathrm{sh}} \ge 0$ (`S2240`), at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $H_{\mathrm{deep}}(x) \ne \emptyset$ and maximum active depth $e_{\max}(x) = \max_{l \in H_{\mathrm{deep}}(x)} (-v_\varpi(c_l)) \ge e_{\mathrm{sh}}+1$, the top-depth active multiplicity $m_{\mathrm{top}}(x) := |\{l \in H_{\mathrm{deep}}(x) : v_\varpi(c_l) = -e_{\max}(x)\}|$ is even. On any non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with ordered depths $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}}+1$ ($c_{l_r} = \varpi^{-e_r}u_r$, $u_r \in R^\times$), we have $e_1 = e_2 =: e > e_3$ ($\Delta := e - e_3 \ge 1$), and whenever $e \ge e_{\mathrm{sh}}+3$ and $\zeta_0 \in \mu_4$ denotes the unique root satisfying $u_1 + u_2\zeta_0 \equiv 0 \pmod{\varpi^3}$:
1. If $\Delta = 1$, $\zeta_{12}(x) := \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \{\zeta_0, -\zeta_0\}$ on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$.
2. If $\Delta = 2$, $\zeta_{12}(x) = -\zeta_0$ identically on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$.
3. If $\Delta \ge 3$, $\zeta_{12}(x) = +\zeta_0$ identically on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$.

## Description

Extends the deep 1-cell emptiness (`S2240`) and deep 2-cell co-level/single-atom confinement (`S2242`) to arbitrary active multiplicity via the residue field $R/\varpi R \cong \mathbb{F}_2$, showing that the deepest active layer $M_{\mathrm{top}}(x)$ at every point $x \notin U_{\le T_*}$ has even cardinality. For deep 3-cells, this rules out both $e_1 > e_2 \ge e_3$ ($m_{\mathrm{top}}=1$) and $e_1 = e_2 = e_3$ ($m_{\mathrm{top}}=3$), forcing a tied top pair $e_1 = e_2 = e > e_3$. Moreover, at gap $\Delta = 2$, because $\varpi^2 u_3 \zeta_{13}(x) \equiv \varpi^2 \pmod{\varpi^3}$ is independent of $u_3 \in R^\times$ and $\zeta_{13}(x) \in \mu_4$, the top pair's relative phase $\zeta_{12}(x)$ is still locked to a single phase atom ($-\zeta_0$, where $v_\varpi(u_1+u_2\zeta)=2$) rather than two atoms.

## Evidence

Proved in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 2.1, Lemma 2.1) and exhaustively verified over all unit residue classes in $(R/\varpi^4 R)^\times$ and $\mu_4$ phases in `scripts/round31_argon_audit.py` (Task 2A–2B).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R07.md`, under this card.

## History

- 2026-10-22 created and proved in round 31 by Agent 16 (Route 16).
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Wrong. Clause 1 false: $\Delta=1$ forces valuation exactly 1, so $\zeta_{12}\in\{\pm i\zeta_0\}$. Counterexample $n=2,k=1$, $c=\varpi^{-3},\varpi^{-3}(-2-i),\varpi^{-2}$ on $\mathbb{F}_2^2$. Contradicts S240
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Wrong (R07); clause 1 false since $\Delta=1$ forces $\zeta_{12}\in\{\pm i\zeta_0\}$; S3820 states all three gaps for general units.
