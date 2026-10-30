---
id: S3100
aliases: [S3100]
kind: lemma
title: "Unconditional polylogarithmic threshold audit for S2346, S2802, and S2805"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0620, S2343, S2345, S2346, S2640, S2669, S2800, S2803, S2805]
assumes: []
concludes: []
related: [S0622, S0023]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [dicke-layer, 2-adic-closure, threshold-audit, pair-web-exchange, zero-crosstalk]
superseded_by: S3906
statement_sha: 7e7088d9eeb204d9
---

## Statement

Let $k \ge 2$ be a fixed integer, let $N = \binom{n}{k}$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l \in I} c_l \phi_l$ ($c_l \in R[\varpi^{-1}]$, $R = \mathbb{Z}_{(2)}[i]$, $\varpi = 1+i$) be any exact stabilizer decomposition of rank $M = |I|$.

1. **Exact Definition of $a_2 = a_N$:**
   In the 2-adic closure theorem `S0052` (Round 24 `04-slack.md` Theorem 4.2), for a replaced high web $\widetilde{G}_H$ of $\varpi$-adic depth $e = 2 N_{\mathrm{eff}} - 2 = 2$ ($N_{\mathrm{eff}} = 2$), the dimension threshold is
   $$T_* = a_{N_{\mathrm{eff}}} - 1 + \left\lceil \frac{2 N_{\mathrm{eff}} + 1}{2}\, k \right\rceil = a_2 - 1 + \left\lceil \frac{5k}{2} \right\rceil,$$
   where $a_2 = a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil \le k\lceil \log_2 n \rceil$ is the binary logarithm of the layer size $N = \binom{n}{k}$, and **not** a 2-adic valuation tower depth.

2. **Unconditional Depth Collapse to $\varpi^{-2} R$:**
   Regardless of the initial maximum valuation $E_{\max} = \max_{l \in I}(-v_\varpi(c_l))$, the Spanning-Tree Pair-Web Exchange (`S2343`), Universal Shell Reference Subtraction (`S2640`), and Top-Shell Valuation Induction (`S2669`) each produce a replaced high web $\widetilde{G}_H = \sum_{l \in H} \tilde{c}_l \phi_l$ supported on the original high flats $\{A_l\}_{l \in H}$ with $\tilde{c}_l \in \varpi^{-2} R$ for all $l \in H$.

3. **Removal of the Redundant Tower Cutoff Hypothesis in `S2805`:**
   For every fixed $k \ge 2$ and every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$, the threshold $T_* = \lceil \log_2 \binom{n}{k} \rceil - 1 + \lceil 5k/2 \rceil = O_k(\log n)$ and the polynomial coverage factor $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} = O_k((\log n)^k)$ are **unconditionally polylogarithmic in $n$**. Consequently, the "Uniform Deep Tower Cutoff" hypothesis ($a_2 \le C_k$) in `S2805(2)` and `S2805(3)` is vacuous and may be omitted completely.

## Description

Audits the notation $a_2$ in `S2345`, `S2346`, `S2802`, and `S2805`, confirming that $a_2 = a_N = \lceil \log_2 \binom{n}{k} \rceil \le k\lceil \log_2 n \rceil$ is unconditionally $O_k(\log n)$ because the replaced high web after `S2343`/`S2640`/`S2669` has $\varpi$-adic depth $e \le 2$ ($N_{\mathrm{eff}} = 2$) independent of $E_{\max}$. This makes the polylogarithmic bound $D_k(T_*) = O_k((\log n)^k)$ in `S2802` and `S2805` 100% unconditional.

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 2, Lemma 2.1).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Overclaimed. Clauses 1, 2 and the polylog bounds hold. Last sentence fails: with $a_2=a_N$ the cutoff $a_2\le C_k$ is unsatisfiable, not vacuous, and S2805(3)'s $O_k(1)$ factor and $\Omega(n^{k/3})$ lose a polylog
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; last sentence false as written; successor S3906.
