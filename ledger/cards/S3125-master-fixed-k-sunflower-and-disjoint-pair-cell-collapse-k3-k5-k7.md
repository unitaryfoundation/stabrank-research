---
id: S3125
aliases: [S3125]
kind: theorem
title: "Master fixed-k sunflower and disjoint-pair cell collapse synthesis with zero-crosstalk 3-cell pruning at k = 3, 5, 7"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0052, S2343, S2346, S2402, S2620, S2622, S2802, S2820, S2821, S2825, S2826, S2905, S3120, S3121, S3122, S3123, S3124]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-61]
referees: []
tags: [dicke, fixed-k, zero-crosstalk, sunflower-collapse, disjoint-pair-slicing, third-layer, fifth-layer, seventh-layer, round31]
superseded_by: S3957
statement_sha: 125be3f7c9cdf3a5
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ for fixed $k \in \{3, 5, 7\}$, set $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil = O(k\log n)$ ($a_N = \lceil \log_2 \binom{n}{k} \rceil$), and let $L = \{l \in [M] : \dim A_l \le T_*\}$ and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$.
1. **(Zero-Crosstalk High-3-Cell Elimination + Sunflower/Disjoint-Pair Slicing on $\mathrm{Ov}_3^{\mathrm{lo}}$):** Unconditionally (`S2802`),
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{\substack{T \in \binom{H_{\mathrm{deep}}}{3} \\ E_T \ne \emptyset,\; d_T^{(k)} \le T_* + 1}} h_{E_T}(k) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k),$$
   where every surviving 3-cell $E_T = (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Lambda_k$ ($d_T^{(k)} = \dim \mathrm{aff}(E_T) \le T_* + 1$) satisfies
   $$h_{E_T}(k) \le \min\!\Big(D_{k - r_1(F_T^{(k)})}\!\big(d_T^{(k)}\big),\;\; \big(1 + c_k s_{\max}^{(k)}(F_T^{(k)})\big) D_{k-1}\!\big(d_T^{(k)}\big),\;\; k\, p_{\max}(T)\, D_{k-1}\!\big(d_T^{(k)}\big),\;\; k!\, p_{\max}(T)^k\Big)$$
   ($c_k = \frac{k-1}{2} + \frac{1}{k}$), and whenever $\Omega_T^\circ \setminus \Lambda_k = \emptyset$ and $\nu(E_T) \ge 4$, $100\%$ of $E_T$ is covered by two translates $u_{12} + (A_{l'} \cap F_T^{(k)})$ and $u_{34} + (A_{l'} \cap F_T^{(k)})$ of codimension-$\ge 2$ punctures in $\mathrm{Ov}_4(H_{\mathrm{deep}}) \cup U_{\le T_*}$ of dimension $\le d_T^{(k)} - 2$.
2. **(Codimension-2 Sunflower Downward Induction Across Multiplicity $m \in [1, \mu_0]$):** For any $\mu_0 \ge 3$ (in particular $\mu_0 = 8$ via `S2905`), define
   $$P_{\mathrm{cut}}^{\mathrm{sf}}(m) := T_* + \sum_{s=m}^{\mu_0} \big(\psi_*(s) + \lceil \log_2 M \rceil + 2\big) + 1 \qquad (1 \le m \le \mu_0), \qquad \psi_*(s) = \min\!\big(3(s-1),\; \lceil 12\sqrt{s\log_2(2s)}\rceil\big).$$
   Whenever every active cell $T' \subseteq H$ of size $|T'| = \mu_0 + 1$ has $\dim(A_{T'} \cap A_T^{(k)}) \le T_*$, every active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) satisfies $p_{\max}(T) \le P_{\mathrm{cut}}^{\mathrm{sf}}(|T|) = O_{\mu_0}(\log(n M))$ and $|E_T| \le k!\, (P_{\mathrm{cut}}^{\mathrm{sf}}(|T|))^k = O_{\mu_0, k}(\log^k(n M))$.

## Description

Synthesizes the Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ isomorphism and codimension-2 outside-subflat restriction (`S3120`–`S3122`), two-pair remainder-free translation slicing (`S3123`), and Erdős–Rado sunflower collapse (`S3124`) with Agent 26's zero-crosstalk high-3-cell elimination (`S2802`), Agent 27's layer-hull compression (`S2820`–`S2826`), and Agent 31's $\mu_0 = 8$ ceiling (`S2905`) for fixed $k \in \{3, 5, 7\}$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 6 (Theorem 6.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R16.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Wrong. (2) refuted by Ex B: cube minus decision-tree subcubes, $T=\{l\}$, no $(\mu_0+1)$-cells, $p_{\max}\ge n-k+1\gg O(\log nM)$. Induction confuses $p_{\max}$ with $\dim(A_{T'}\cap F_p)$. (1) sum drops off
- 2026-10-30 attacks/round35-repair/W2-I-report.md: clause (2) refuted by R16 Ex B and the sum in (1) has no proof (in-layer counts); only the per-cell minimum survives, in S3957.
