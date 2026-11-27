---
id: S2943
aliases: [S2943]
slug: deep-4cell-parity-fibre-cap-and-2plus1plus1-extinction
kind: theorem
title: Parity-fibre cap <= 4 on all deep 4-cells and delta >= 3 extinction of coherent (2+1+1) 4-cells
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2342, S2400, S2404, S2680, S2682, S2940, S4080, S4122]
assumes: []
concludes: []
related: [S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R08.md]
tags: [deep-4-cell, parity-fibre-cap, 2plus1plus1-extinction, valuation-hierarchy, round31, wave3]
statement_sha: c0613460a1854550
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a realized deep 4-cell off $U_{\le T_*}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), with $\varpi^3$-normalized phases (`S2342`). Let $W_T^{\mathrm{act}} := \{a \in W_T : \Omega_{T,a}^\circ \ne \emptyset\}$ be the set of realized parity fibres of $T$. Then:

1. (**Classification into three valuation hierarchies**) By `S2344`(1), $|T_{\max}| \in \{2, 4\}$ is even, so $T$ must belong to one of three valuation profiles:
   - **Type $(4)$:** $e_1 = e_2 = e_3 = e_4 = e$;
   - **Type $(2+2)$:** $e_1 = e_2 > e_3 = e_4$ (with gap $\delta := e_1 - e_3 \ge 1$);
   - **Type $(2+1+1)$:** $e_1 = e_2 > e_3 > e_4$ (with gaps $\delta_{13} := e_1 - e_3 \ge 1$ and $\delta_{34} := e_3 - e_4 \ge 1$).

2. (**Universal parity-fibre cap $|W_T^{\mathrm{act}}| \le 4$ on all deep 4-cells with $e_1 \ge e_{\mathrm{sh}} + 3$**) Suppose $e_1 \ge e_{\mathrm{sh}} + 3$ (or $e_1 \ge e_{\mathrm{sh}} + 2$ in Types $(2+2)$ and $(2+1+1)$). Then on $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$:
   - In **Type $(4)$**, by `S2683`(2), $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$ holds on $\Omega_T^\circ$ and hence identically on $F_*(T)$, restricting $\Lambda_T^{\mathrm{rel}}(F_*(T))$ to a 4-element subspace of $W_T \cong \mathbb{F}_2^3$.
   - In **Types $(2+2)$ and $(2+1+1)$**, reducing $\varpi^{e_1} g_T^{\mathrm{deep}}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R$ modulo $\varpi^2 R$ locks $\tilde{\lambda}_{l_1}(x) - \tilde{\lambda}_{l_2}(x) \equiv b_{12} \pmod 2$ ($b_{12} \in \{0, 1\}$) on $\Omega_T^\circ$ and hence identically on $F_*(T)$, restricting $\Lambda_T^{\mathrm{rel}}(F_*(T))$ to a 4-element affine hyperplane of $W_T$.
   - Consequently, in every valuation profile with $e_1 \ge e_{\mathrm{sh}} + 3$:
     $$|W_T^{\mathrm{act}}| \le \big|\Lambda_T^{\mathrm{rel}}(F_*(T))\big| \le 4,$$
     and in **Type $(2+2)$** with $\delta = e_1 - e_3 \ge 2$, $e_3 \ge e_{\mathrm{sh}} + 2$, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$, `S2683`(3b) locks both $\tilde{\lambda}_{l_1} \equiv \tilde{\lambda}_{l_2} \pmod 2$ and $\tilde{\lambda}_{l_3} \equiv \tilde{\lambda}_{l_4} \pmod 2$ on $F_*(T)$, giving $|W_T^{\mathrm{act}}| \le 2$.

3. (**Exact extinction of coherent-leader Type $(2+1+1)$ 4-cells at gap $\delta_{13} \ge 3$**) Suppose $T$ has Type $(2+1+1)$ ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$) with top gap $\delta_{13} = e_1 - e_3 \ge 3$ and coherent leader coefficients $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ (in particular whenever $l_1, l_2$ lie in the same connected component of $\Gamma_2^{\mathrm{deep}}$, `S2342`(3)). Then $\Omega_T^\circ = \emptyset$ identically.

## Description

Proves that 2-adic parity locking cuts the maximum number of realized parity hulls $F_*(T,a)$ on any deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 \ge e_{\mathrm{sh}} + 3$) in half from $2^{4-1} = 8$ to at most $4$ (and to at most $2$ in the $(2+2)$ gap-$\ge 2$ coherent regime), and extends the $\delta \ge 3$ coherent-pair 3-cell extinction theorem (`S2682`) to Type $(2+1+1)$ 4-cells: when $e_1 = e_2 \ge e_3 + 3 > e_4 + 3$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$, the leader pair cancels into $\varpi^{-e_{\mathrm{sh}}} R$, leaving $c_{l_3}\tau_{l_3} + c_{l_4}\tau_{l_4}$ with an impossible uncancelled valuation $-e_3$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 3, Theorem 3.1) and verified in `scripts/r31_33_zero_crosstalk_4cell_verify.py`.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Minor. (1)-(3) check. Last bullet of (2) cites S2683(3b), which needs $e_3\ge e_{\mathrm{sh}}+3$; sealed $e_3\ge e_{\mathrm{sh}}+2$ follows by reducing mod $\varpi^2$ after $\tau_{l_2}=-\tau_{l_1}$. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the sealed S2344(1) is the even-leader law, which stands and is S2400(1), already in uses.
- 2026-10-30 attacks/round36-referee/Z1-report.md: the step in clause 3 forcing $\tau_{l_2}=-\tau_{l_1}$ is the profile S4080(0).
- 2026-10-30 Round 36: needs S2683 (2) and (3b) on the deep cell, which stand; re-pointed to S4122; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
