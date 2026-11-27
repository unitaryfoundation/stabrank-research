---
id: S2423
aliases: [S2423]
kind: theorem
title: Unconditional master Mobius-polynomial Dicke layer cell-pruning and codimension pruning
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S2142]
assumes: []
concludes: []
related: [S1724, S1922, S2144, S2145, S2147, S2240]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-41, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N02.md]
superseded_by:
tags: [Dicke, cell-pruning, Mobius-inversion, reed-muller, codimension-pruning, ladder-free]
statement_sha: 8ebd7efa6326a8d7
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits ($c_l \in \mathbb{Q}(i)$, $\tau_l(x) \in \mu_4$), let $\mu \ge 0$ be an integer, and set $a_N := \lceil \log_2 \binom{n}{k} \rceil$ and $T_0 := 3\mu + k + a_N$ (or $T_0 := 2\mu + k + a_N$ when all deep phases are real up to constant scalars). Define $L_{T_0} := \{l \in [M] : \dim A_l \le T_0\}$, $M_{\mathrm{lo}}(T_0) := |L_{T_0}|$, $U_{\le T_0} := \bigcup_{l \in L_{T_0}} A_l$, $W_{> T_0} := \{l \in [M] : v_\varpi(c_l) < 0 \text{ and } \dim A_l > T_0\}$, $H_{\mu, > T_0}^{\mathrm{amb}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_0} : m_{W_{> T_0}}(x) > \mu\}$, and let $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ be the family of inclusion-maximal affine flats in $\{A_{T'} : T' \subseteq W_{> T_0},\ 2 \le |T'| \le \mu,\ A_{T'} \ne \emptyset,\ \dim A_{T'} \le T_0\}$. Then:
1. **(Zero-Cost Pruning of High Intersection Flats):** With $U := H_{\mu, > T_0}^{\mathrm{amb}} \cup U_{\le T_0} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)} F$, we have $\Lambda_k \subseteq \operatorname{cl}_k(U)$ and
   $$\binom{n}{k} - |H_{\mu, > T_0}^{\mathrm{amb}}| \le \Big(M_{\mathrm{lo}}(T_0) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)\big|\Big) D_k(T_0) \le D_k(3\mu + k + a_N)\Bigg(M_{\mathrm{lo}}(T_0) + \sum_{j=2}^\mu \binom{|W_{> T_0}|}{j}\Bigg).$$
2. **(Codimension Pruning of Ultra-High Deep Pieces):** Every $A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ satisfies $\sum_{l \in T'} (n - \dim A_l) \ge n - T_0$, and hence contains at least one piece $l \in T'$ with $T_0 < \dim A_l \le (1 - 1/\mu)n + T_0/\mu$. If $W_{> T_0}$ contains no pieces in $(T_0, (1 - 1/\mu)n + T_0/\mu]$, then $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$ and $M_{\mathrm{lo}}(T_0) \ge (\binom{n}{k} - |H_{\mu, > T_0}^{\mathrm{amb}}|) / D_k(T_0)$.

## Description

Unconditionally repairs `S2144`, `S2145`, and `S2147` for all $\mu \ge 1$ by absorbing all low-dimension pieces $L_{T_0} = \{l \in [M] : \dim A_l \le T_0\}$ (both shallow and deep) into $U_{\le T_0}$ and defining $H_{\mu, > T_0}^{\mathrm{amb}}$ on $\mathbb{F}_2^n \setminus U_{\le T_0}$. On $\mathbb{F}_2^n \setminus (U_{\le T_0} \cup H_{\mu, > T_0}^{\mathrm{amb}})$, Boolean Möbius inversion expresses $t_{\mathrm{hi}} \bmod \varpi$ as $\sum_{1 \le |T'| \le \mu} \Psi_{T'} \mathbf{1}_{A_{T'}}$ with $\deg_{\mathbb{F}_2}(\Psi_{T'}) \le 3\mu$; every high-dimension term ($\dim A_{T'} > T_0$) and every high shallow piece ($l \in S_{> T_0}$) is orthogonal to $\operatorname{RM}(k + a_N, n)$ and is pruned at zero cost by `S0047`.

## Evidence

Proved in `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` (Section 4, Theorem 4.1) and `attacks/round30-structure/24-layer-cell-pruning.md` (Section 3, Theorems 3.1 and 3.4).

## History

- 2026-10-22 created in round 31 by Agent 07 to provide a clean, unconditional replacement for deprecated cards S2144, S2145, and S2147.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N02.md`): Minor. S2142(2) does not apply to $B_T^{\mathrm{hi}}$ (its $t_{\mathrm{sh}}$ hypothesis fails); a two-line atom construction repairs it. $\mu=0$ window undefined but vacuous. Every other clause checked. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: attacks/round36-referee/referee-N02.md, S0065 and S2140 never invoked; the fact cited to S2420 is $h_A(k)\le D_k(\dim A)$ of S0047.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
