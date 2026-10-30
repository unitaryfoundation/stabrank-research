---
id: S3089
title: "Exact Pruning of Type 2+2, Type 2+1+1, and Equi-Shell 4-Cells in the Shifted-Cutoff Defect Locus"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, 4-cells, defect-pruning, component-collapse]
uses: [S0001, S0041, S0164, S2342, S2343, S2401, S2403, S2643, S2644, S3085, S3086, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove exact pruning of component-linked Type (2+2), Type (2+1+1), and Type (4) 4-cells from the shifted-cutoff defect locus E_{e_cut+2}."}
superseded_by: S3928
statement_sha: bdc066582a3f5992
---

## Statement

Fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ and let $Q = \{l_1, l_2, l_3, l_4\} \subset L$ be a pure 4-cell with non-empty pure core $\Omega_Q^\circ = (\bigcap_{j=1}^4 A_{l_j}) \setminus \bigcup_{l \notin Q} A_l$ ordered by $\varpi$-adic depth $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{cut}} + 1$. Under the 2–3 Forest Component Collapse (`S2643`, `S3085`, `S3086`), the contribution of $\Omega_Q^\circ$ to the shifted-cutoff defect locus $\mathcal{E}_{e_{\mathrm{cut}}+2} \cap \operatorname{Ov}_4$ is pruned across the three structural types as follows:

1. **Type $(2+2)$ 4-Cells ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{cut}} + 2$, gap $\delta := e_1 - e_3$):**
   - If $\{l_1, l_2\}$ belongs to a common 2–3 forest component $\widehat{\mathcal{K}}_{\mathrm{hi}}$ (with $\tau_{l_2} = -\bar{\zeta}_{12}\tau_{l_1}$ on the cancelling slice) and $\{l_3, l_4\}$ belongs to a common 2–3 forest component $\widehat{\mathcal{K}}_{\mathrm{lo}}$ (with $\tau_{l_4} = -\bar{\zeta}_{34}\tau_{l_3}$), then the component shifts satisfy $d_{l_1}\tau_{l_1} + d_{l_2}\tau_{l_2} \equiv 0$ and $d_{l_3}\tau_{l_3} + d_{l_4}\tau_{l_4} \equiv 0$ independently, so the total 4-cell shift discrepancy $\Delta_Q(x) = \sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) \equiv 0$ vanishes identically on the doubly-cancelling slice with **zero auxiliary flats**, and all four shifted coefficients satisfy $\tilde{c}_{l_j} \in R$.
   - When $\delta = e_1 - e_3 \ge 2$ and $e_3 \ge e_{\mathrm{cut}} + 3$, any point $x \in \Omega_Q^\circ \setminus \Lambda_k$ forces $\Phi_{l_1, l_2}(x) = -\bar{\zeta}_{12}$ (`S2403`), and on the slice where the upper pair already cancels to depth $< e_3$, the lower pair $(l_3, l_4)$ must also cancel on $Q_{34}(-\bar{\zeta}_{34})$, locking both pairs into their respective components (`S2644`). Thus the **only** uncollapsed Type $(2+2)$ 4-cells in $\mathcal{E}_{e_{\mathrm{cut}}+2}$ are either:
     (a) **$\delta = 1$ resonant Type $(2+2)$ 4-cells** ($e_1 = e_2 = e_3 + 1 = e_4 + 1$), or
     (b) **$\delta \ge 2$ coupled Type $(2+2)$ 4-cells** where $e_{\mathrm{diff}}(l_1, l_2) = e_3$ and the lower pair lies on a non-cancelling atom $\Phi_{l_3, l_4}(x) \in \{+\bar{\zeta}_{34}, \pm i\bar{\zeta}_{34}\}$, in which case $e_3 - 1 = e_{\mathrm{diff}}(l_1, l_2)$ (forcing $c_{l_1} + \zeta_b c_{l_2}$ and $c_{l_3} + \zeta'_{b'} c_{l_4}$ to cancel at depth $e_3 - 1$).
2. **Type $(2+1+1)$ 4-Cells ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{cut}} + 1$):**
   - For any point $x \in \Omega_Q^\circ \setminus \Lambda_k$ with $e_4 \ge 1$, the lower pieces have strictly distinct valuations $v_\varpi(c_{l_3}\tau_{l_3}(x)) = -e_3 < -e_4 = v_\varpi(c_{l_4}\tau_{l_4}(x))$, so their sum has exact valuation $v_\varpi(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)) = -e_3$. Consequently, $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) = 0$ forces the upper pair to match depth $e_3$:
     $$v_\varpi\big(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)\big) = -e_3.$$
   - **$\delta_{13} := e_1 - e_3 \ge 3$ Extinction without Co-Locked Leaders:** If $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$ (in particular whenever $l_1, l_2$ are 2-cell co-locked with $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} + 1 < e_3$), then $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) \in \{-(e_1 - 1), -e_{\mathrm{diff}}(l_1, l_2)\}$ can never equal $-e_3$ when $e_1 - e_3 \ge 2$! Hence $\Omega_Q^\circ \subset \Lambda_k$ is **strictly weight-pure** whenever $e_1 - e_3 \ge 2$ and $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$.
   - **Exact Residual Locking when $e_{\mathrm{diff}}(l_1, l_2) = e_3$ (or $\delta_{13} = 1$):** If $\Omega_Q^\circ \setminus \Lambda_k \ne \varnothing$ and $e_4 \ge e_{\mathrm{cut}} + 3$, then $(l_1, l_2, l_3)$ is phase-locked on branch $b$ with $\tau_{l_3}(x) = \eta_b\tau_{l_1}(x)$ and residual $\tilde{c}_{l_3}^{(b)}(l_1, l_2) = c_{l_3} + \overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2})$ of exact depth $e_4$, and $l_4$ is locked to this residual via $\tau_{l_4}(x) = \eta'_b\tau_{l_3}(x)$ and $\tilde{c}_{l_3}^{(b)}(l_1, l_2) + \eta'_b c_{l_4} \in \varpi^{-e_{\mathrm{cut}}} R$.
3. **Type $(4)$ Equi-Shell 4-Cells ($e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{cut}} + 2$):**
   Every point $x \in \Omega_Q^\circ \setminus \Lambda_k$ partitions $\{l_1, l_2, l_3, l_4\}$ into two cancelling pairs (say $\tau_{l_2}(x) = -\bar{\zeta}_{12}\tau_{l_1}(x)$ and $\tau_{l_4}(x) = -\bar{\zeta}_{34}\tau_{l_3}(x)$) or an $(1, i, -1, -i)$ quartet (`S2403`, `S2644`). On any slice where both pairs belong to 2-cell components in $G_{\ge e_{\mathrm{cut}}+2}$, $\Delta_Q(x) \equiv 0$ vanishes identically and all four shifted coefficients lie in $\varpi^{-e_{\mathrm{cut}}} R$.

## Proof Sketch

For Type $(2+2)$, when $\{l_1, l_2\}$ and $\{l_3, l_4\}$ are each component-locked on their cancelling atoms, linearity of $\Delta_Q = \Delta_{\{l_1, l_2\}} + \Delta_{\{l_3, l_4\}}$ gives $\Delta_Q \equiv 0$. For Type $(2+1+1)$, the strict triangle inequality on $\varpi$-adic valuations gives $v_\varpi(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)) = \min(-e_3, -e_4) = -e_3$ because $e_3 > e_4$. Thus any $x \in \Omega_Q^\circ \setminus \Lambda_k$ must satisfy $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) = -e_3$. By the Four-Branch Decomposition (`S2401`), $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x))$ can only take values $-(e_1 - 1)$ (on branches $b \in \{2, 3, 4\}$) or $-e_{\mathrm{diff}}(l_1, l_2)$ (on branch $b = 1$). If $e_1 - e_3 \ge 2$ and $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$, neither value equals $-e_3$, forcing $\Omega_Q^\circ \subset \Lambda_k$. When $e_{\mathrm{diff}}(l_1, l_2) = e_3$ (or $e_1 - 1 = e_3$), $\{l_1, l_2, l_3\}$ collapses on $\Omega_{Q, b}^\circ$ to the single effective piece $\tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x)$, reducing $\{l_1, l_2, l_3, l_4\}$ to an effective 2-cell between $\tilde{c}_{l_3}^{(b)}\tau_{l_3}$ and $c_{l_4}\tau_{l_4}$ at depth $e_4$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3089).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. Clause 2 omits the $+1$ atom of depth $e_1-2$: explicit pure-core point off $\Lambda_k$ at depths $(6,6,4,1)$. Clause 3 fails at $\varpi^{-e}(-3,1,1,1)$ with equal phases. Clause 1(b) contradicts itse
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; clauses 2, 3 false by R15; Type 2+1+1 lock is S3928, Type 2+2 and Type 4 are succ-04's S3664, S3667.
