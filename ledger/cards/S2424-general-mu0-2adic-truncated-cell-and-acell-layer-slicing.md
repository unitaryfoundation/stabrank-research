---
id: S2424
aliases: [S2424]
kind: theorem
title: Unconditional general-mu0 2-adic truncated cell slicing and repair of S2148-S2150
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S0420, S0425, S0623, S2102, S2240, S2243, S2260, S2420]
assumes: []
concludes: []
related: [S2104, S2106, S2146, S2148, S2149, S2150, S2263, S4063, S4093]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-51, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4093
tags: [dicke, 2-adic-truncation, cell-closure, general-mu0, pair-web, super-quadratic]
statement_sha: 2834ab0b2403d878
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)$), let $\mu_0 \ge 1$ and $e_{\mathrm{sh}} \ge 0$ be integers, and put $e(\mu_0) := e_{\mathrm{sh}} + \bar{e}(\mu_0)$ where $\bar{e}(1)=0$, $\bar{e}(2)=2$, $\bar{e}(3)=3$, $\bar{e}(4)=4$, and $\bar{e}(\mu_0) = s(\mu_0) \le \lfloor \mu_0 \log_2 \mu_0 \rfloor - \mu_0 + 2$ for $\mu_0 \ge 5$ (`S0420`, `S2102`). Set
$$a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil, \qquad T_* := a_N + \left\lceil \frac{k}{2}\big(e(\mu_0) + 3\big) \right\rceil,$$
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l, \qquad H_{\mathrm{deep}} := \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\},$$
and let $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) := \{x \in \mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge \mu_0 + 1\}$. Then:
1. **(Exact 2-Adic Truncated Cell Web Off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$):** Because every deep 1-cell is globally empty outside $U_{\le T_*}$ (`S2240(2)`), truncated Möbius cell replacement (`S2102`) over $2 \le |T| \le \mu_0$ produces a stabilizer web $\widetilde{G}_{H, \mu_0}$ of $\varpi$-adic depth $\mu_R(\widetilde{G}_{H, \mu_0}) \le e(\mu_0)$ supported on $\{A_l\}_{l \in H_{\mathrm{sh}}} \cup \{A_T : T \subseteq H_{\mathrm{deep}},\ 2 \le |T| \le \mu_0,\ A_T \ne \emptyset\}$ such that
   $$\widetilde{G}_{H, \mu_0}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\big).$$
2. **(Unconditional General-$\mu_0$ Layer Slicing Bound):** Let $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$ be the family of inclusion-maximal flats in $\{A_T : T \subseteq H_{\mathrm{deep}},\ 2 \le |T| \le \mu_0,\ 0 \le \dim A_T \le T_*\}$. For every subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, we have unconditionally:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)\big|\Big) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \le \Bigg(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\Bigg) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
3. **(Unconditional General-$\mu_0$ Reduction from Bounded High-Deep Multiplicity to the Goal):** If for some integers $\mu_0 \ge 1$ and $k > 2\mu_0$ and constant $\delta \in (0, 1]$, after modifying an optimal decomposition of $\mathbf{1}_{\Lambda_k}$ by at most $O(n^2)$ states, $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ is covered by a set $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(k) \le (1 - \delta)\binom{n}{k}$, then for every $0 < \epsilon < \frac{k}{2\mu_0} - 1$,
   $$\chi(D^n_k) \ge \Omega_{k, \mu_0, \delta}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu_0}\right) - O(n^2) = \omega(n^{2+\epsilon}),$$
   unconditionally implying `S0622` and `S0023`.

## Description

Extends Agent 29's unconditional pair-web reduction (`S2243` and `S2244`, proved at $\mu_0 = 2$) to arbitrary multiplicity $\mu_0 \ge 1$, unconditionally repairing `S2146`, `S2148`, and `S2150` across all $\mu_0 \ge 1$. Because `S2240(2)` guarantees that deep 1-cells are globally empty outside $U_{\le T_*}$, only intersection flats $A_T$ of order $2 \le |T| \le \mu_0$ enter the truncated 2-adic Möbius cell web $\widetilde{G}_{H, \mu_0}$ off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$. Applying `S0052` prunes all intersection flats of dimension $> T_*$ at zero cost and absorbs all low intersection flats ($\dim A_T \le T_*$) into $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$ at cost $\le \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j} D_k(T_*)$.

## Evidence

Proved in `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` (Section 5, Theorem 5.1).

## History

- 2026-10-22 created in round 31 by Agent 07.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: S2244 is the template only; $a_N$ here is layer-size. Clause 3 is the correct Hilbert reduction at general $\mu_0$; it does not repair S2150 as sealed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N02.md`): Gap. Sealed clause 1 (flats, $\bar e$) is not route Theorem 5.1(1) (acells, $s_{\mathbb R}$). Smith repair works except at $\mu_0=4$: $\bar e(4)=4$ is an $L_S$ bound, cell ceiling is $s(4)=5$. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: Gap in attacks/round36-referee/referee-N02.md, $\bar e(4)=4$ is an $L_S$ bound while the cell ceiling is $s(4)=5$; corrected in S4093.
