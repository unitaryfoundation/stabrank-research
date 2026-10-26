---
id: S2145
aliases: [S2145]
kind: theorem
title: Ladder-free Dicke layer deep-web multiplicity bound eliminating the Dickson factor
status: deprecated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0052, S2143]
assumes: []
concludes: []
related: [S1926, S1927, S2146, S2147, S2148, S2144, S2243, S2263]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#cor-32]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S2263
lean:
statement_sha: 346986b63213220b
---

## Statement

In the setting of `S2144`, for any exact decomposition $\sum_{l=1}^M c_l \tau_l = \mathbf{1}_{\Lambda_k}$ over $R \subseteq \mathbb{Q}(\zeta_8)$ with deep web $W$ ($M_{\mathrm{deep}} = |W| \le M$), shallow exceptional set $E_{\mathrm{sh}} \subseteq \Lambda_k$, and any integer $\mu \ge 1$, let $H_\mu(W) = \{x \in \Lambda_k : m_W(x) \ge \mu + 1\}$ and $T_0 = 3\mu + k + \lceil k \log_2 n \rceil$. Then:
1. **Ladder-Free Layer Coverage Inequality:**
   $$\binom{n}{k} - |E_{\mathrm{sh}} \cup H_\mu(W)| \le D_k(T_0) \sum_{j=1}^\mu \binom{M_{\mathrm{deep}}}{j} \le D_k(T_0)\left((M_{\mathrm{deep}} + 1)^\mu - 1\right).$$
2. **Rank Lower Bound under Bounded Layer Multiplicity:** If $|E_{\mathrm{sh}} \cup H_\mu(W)| \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$, then
   $$M \ge M_{\mathrm{deep}} \ge \left(\frac{\delta \binom{n}{k}}{D_k(3\mu + k + \lceil k \log_2 n \rceil)}\right)^{1/\mu} - 1 = \Omega_{k, \mu, \delta}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu}\right).$$
3. **Unconditional Layer Multiplicity of Cheap Decompositions:** For fixed $k \ge 3$ and $\epsilon > 0$, any decomposition with $M \le n^{2 + \epsilon}$ must have deep-web multiplicity
   $$m_W(x) \ge \left\lfloor \frac{k}{2 + \epsilon} \right\rfloor + 1 \quad \text{on } (1 - o(1))\binom{n}{k} \text{ points of } \Lambda_k.$$
   In particular, for $k = 5$ and $M = o((n/\log n)^{5/2})$, $m_W(x) \ge 3$ on $(1 - o(1))\binom{n}{5}$ points of $\Lambda_5$.

## Description

Eliminates the ambient Dickson-polynomial ladder factor $(4\lfloor n/2 \rfloor + 5)^\mu$ from the Dicke layer multiplicity bounds of `S1724` and `S1922`. Because `S2144` restricts each active polynomial $\Psi_{T'}$ to the intersection flat $A_{T'}$ before applying `S0047`, no ambient coordinate expansion of $\mathbf{1}_{A_{T'}}$ is ever needed; the total number of low-dimension flats in $W_{\le T_0}$ and $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ is at most $\sum_{j=1}^\mu \binom{M_{\mathrm{deep}}}{j} \le (M_{\mathrm{deep}} + 1)^\mu - 1$. Removing $n^\mu$ from the right-hand side strengthens the rank bound for bounded-multiplicity decompositions by a full factor of $n$ (from $\Omega((n/\log n)^{k/\mu - 1})$ to $\Omega((n/\log n)^{k/\mu})$) and raises the forced deep-web multiplicity of $M \le n^{2+\epsilon}$ decompositions from $\mu \ge \frac{k}{3+\epsilon} - o(1)$ (`S1922`) to $\mu \ge \frac{k}{2+\epsilon} - o(1)$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 3.2, Corollary 3.2). Supersedes the $(4\lfloor n/2 \rfloor + 5)^\mu$ factor in `S1724` and `S1922`.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 audited by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.2): inherits the outside-layer induction gap of S2144(3); superseded by the unconditional cell-closure and acell-closure multiplicity bounds S2104 and S2263.
