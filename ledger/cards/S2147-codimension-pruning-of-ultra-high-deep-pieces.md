---
id: S2147
aliases: [S2147]
kind: theorem
title: Codimension pruning of ultra-high deep pieces on a Dicke layer
status: deprecated
priority: normal
date: 2026-04-14
round: attacks/round30-structure
uses: [S0052, S2140]
assumes: []
concludes: []
related: [S0744, S1922, S2145, S2148, S2144, S2240]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-34]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S2240
lean:
statement_sha: 02d3b3a1350e6c3a
---

## Statement

In the setting of `S2144`, let $T_0 = 3\mu + k + \lceil k \log_2 n \rceil$ and let $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ be the family of inclusion-maximal flats in $\{A_{T'} : T' \subseteq W_{> T_0},\ 2 \le |T'| \le \mu,\ 0 \le \dim A_{T'} \le T_0\}$. Then every $A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ satisfies
$$\sum_{l \in T'} \operatorname{codim}(A_l) \ge n - \dim A_{T'} \ge n - T_0,$$
and therefore contains at least one piece $l \in T'$ with
$$T_0 < \dim A_l \le \left(1 - \frac{1}{\mu}\right)n + \frac{T_0}{\mu}.$$
In particular, if $W_{> T_0}$ contains no pieces in the intermediate dimension window $\left(T_0,\ (1 - \frac{1}{\mu})n + \frac{T_0}{\mu}\right]$ (i.e., every high deep piece has $\dim A_l > (1 - 1/\mu)n + T_0/\mu$), then $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$ and
$$M_{\mathrm{lo}} = |W_{\le T_0}| \ge \frac{\binom{n}{k} - |E_{\mathrm{sh}} \cup H_{\mu, > T_0}|}{D_k(3\mu + k + \lceil k \log_2 n \rceil)}.$$

## Description

Combines the master layer cell-pruning theorem (`S2144`) with subadditivity of affine codimension $\operatorname{codim}(A_{T'}) \le \sum_{l \in T'} \operatorname{codim}(A_l)$. For any intersection of $|T'| \le \mu$ high deep flats to drop to dimension $\le T_0$ and survive pruning in `S2144`, the average codimension of its constituent flats must be at least $(n - T_0)/\mu$. Consequently, ultra-high deep flats of codimension $< (n - T_0)/\mu$ can never form low-dimension intersections of order $\le \mu$ with one another; their $\le \mu$-wise intersections automatically have dimension $> T_0$ and are pruned at zero cost by `S2144`.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 3.3, Theorem 3.4).

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 audited by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.2): Part (1) repaired unconditionally off U_{<= T_*} in S2240; marked deprecated (superseded_by: S2240).
