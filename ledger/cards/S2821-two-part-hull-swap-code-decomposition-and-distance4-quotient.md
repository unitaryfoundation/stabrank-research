---
id: S2821
aliases: [S2821]
kind: theorem
title: "Two-part swap-code decomposition of Dicke layer hulls, distance-4 even quotient code, and free-cone-free hull layer bounds"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N11.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0047, S1640, S2560, S2561, S2562, S2820, S4101, S2542]
related: [S0338, S0351, S2149, S2823, S2826]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, layer-hull, swap-classes, distance-4-code, column-multiplicity, third-layer]
statement_sha: fa7b56713daf698f
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have dimension $d = d^{(k)}(A)$ and core size $r_1 = |F_1(A^{(k)})| \in [0, k]$, and partition $V_{\mathrm{var}}(A^{(k)}) = \bigsqcup_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})} C_w(A^{(k)})$ into the hull swap classes under $i \sim_{A^{(k)}} j \iff e_i + e_j \in \mathrm{dir}(A^{(k)})$, with sizes $s_w^{(k)}(A) := |C_w(A^{(k)})| \ge 1$, maximum hull swap multiplicity $s_{\max}^{(k)}(A) := \max_w s_w^{(k)}(A)$, and class count $q_{\mathrm{nz}}^{(k)}(A) := |\mathcal{V}_{\mathrm{nz}}(A^{(k)})| \le (k - r_1)(d + 1)$.

1. **(Pure Two-Part Hull Direction Split and Hull Swap Refinement):** Because $C_0(A^{(k)}) = \emptyset$ (`S2820`), the 3-part decomposition (`S2560`) on $V_{\mathrm{var}}(A^{(k)})$ collapses to the pure 2-part direct sum
   $$\mathrm{dir}(A^{(k)}) = V_{\mathrm{pair}}(A^{(k)}) \oplus L_{\mathrm{code}}(A^{(k)}), \qquad d^{(k)}(A) = d_{\mathrm{pair}}^{(k)}(A) + d_{\mathrm{code}}^{(k)}(A),$$
   where $V_{\mathrm{pair}}(A^{(k)}) := \bigoplus_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})} \mathrm{Even}\big(C_w(A^{(k)})\big)$ has dimension $d_{\mathrm{pair}}^{(k)}(A) := \sum_w (s_w^{(k)}(A) - 1) = |V_{\mathrm{var}}(A^{(k)})| - q_{\mathrm{nz}}^{(k)}(A)$. Moreover, every hull swap class $C_w(A^{(k)})$ is contained either in $C_0(A)$ or in a single non-zero column class $C_v(A)$ of $A$, so
   $$s_{\max}^{(k)}(A) \le \min\!\Big(\max\big(s_0(A),\; s_{\max}(A)\big),\;\; (k - r_1)\big(d^{(k)}(A) + 1\big)\Big).$$

2. **(Distance-$\ge 4$ Even Hull Quotient Code):** Let $\pi_{A^{(k)}} : \mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})} \to \mathbb{F}_2^{q_{\mathrm{nz}}^{(k)}(A)}$ be the block-parity map $\pi_{A^{(k)}}(z)_w = \sum_{i \in C_w(A^{(k)})} z_i \pmod 2$. Then the hull quotient code $\bar{A}_0^{(k)} := \pi_{A^{(k)}}(\mathrm{dir}(A^{(k)}))$ of dimension $d_{\mathrm{code}}^{(k)}(A)$ is an even-weight linear code of minimum Hamming distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$, and every word $u$ in the reduced coset $\bar{A}^{(k)} := \pi_{A^{(k)}}(A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})})$ satisfies $|u| \equiv k - r_1 \pmod 2$. Consequently:
   - $N_1(\bar{A}^{(k)}) := |\bar{A}^{(k)} \cap \Lambda_1| \le 1$;
   - $\bar{A}^{(k)} \cap \Lambda_2$ is a matching of pairwise disjoint pairs of size $N_2(\bar{A}^{(k)}) \le \min\big(d_{\mathrm{code}}^{(k)}(A) + 1,\; \lfloor q_{\mathrm{nz}}^{(k)}(A)/2 \rfloor\big)$;
   - $\bar{A}^{(k)} \cap \Lambda_3$ is a linear 3-uniform hypergraph in which every coordinate $w \in [q_{\mathrm{nz}}^{(k)}(A)]$ has degree $\deg_{\bar{A}^{(k)} \cap \Lambda_3}(w) \le d_{\mathrm{code}}^{(k)}(A) + 1$, so
     $$N_3(\bar{A}^{(k)}) \le \min\!\left(\frac{q_{\mathrm{nz}}^{(k)}(A)}{3}\big(d_{\mathrm{code}}^{(k)}(A) + 1\big),\; \big(d_{\mathrm{code}}^{(k)}(A) + 1\big)^2,\; D_2\big(d_{\mathrm{code}}^{(k)}(A)\big) + \frac{1}{3}\binom{d_{\mathrm{code}}^{(k)}(A)}{2}\right).$$

3. **(Free-Cone-Free Hull Layer Bound and Exact $k = 3$ Formula):** For every affine flat $A \subseteq \mathbb{F}_2^n$ and every $k \ge 2$, the $\binom{s_0}{k}$ term of `S2562` vanishes on $A^{(k)}$:
   $$|A \cap \Lambda_k| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right) s_{\max}^{(k)}(A)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A)\big) \le \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) s_{\max}^{(k)}(A)\right) D_{k-1}\!\big(d^{(k)}(A)\big).$$
   At $k = 3$ with $r_1 = 0$, only $(p, r) \in \{(1, 1), (0, 3)\}$ occur in `S2561`, yielding
   $$|A \cap \Lambda_3| = \binom{s_b^{(3)}(A)}{3} + s_b^{(3)}(A) \sum_{w \ne b} \binom{s_w^{(3)}(A)}{2} + \sum_{u \in \bar{A}^{(3)} \cap \Lambda_3} \prod_{w \in \mathrm{supp}(u)} s_w^{(3)}(A) \le s_{\max}^{(3)}(A)\, P^{(3)}(A) + \big(s_{\max}^{(3)}(A)\big)^3 N_3(\bar{A}^{(3)}).$$

## Description

Applies `S2560`–`S2562` to the $k$-layer hull $A^{(k)}$ on $V_{\mathrm{var}}(A^{(k)})$, showing that $C_0(A^{(k)}) = \emptyset$ compresses any ambient free cone $C_0(A)$ into a hull swap class, upgrades the quotient code $\bar{A}_0^{(k)}$ from minimum distance $\ge 3$ to an even-weight code of minimum distance $\ge 4$, and eliminates the $\binom{s_0(A)}{k}$ term from `S2562` unconditionally.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§2, Theorem 2.1) and verified in `scripts/r31_27_layer_hull_check.py`.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N11.md`): Minor. Bounds and identity hold. Repaired: $1/(k-r_1)$ range; S0740 does not state the cited bound; S2561 gives no equality; $L_{\mathrm{code}}$, $b$, $P^{(3)}$ undefined. |
- 2026-10-30 S2540 never invoked (N11); the hull and the support bound are S4101(1). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: S0740 does not state the cited bound, S1640(b) or the pivot count does; S2542(2) gives the $k=3$ identity (attacks/round36-referee/referee-N11.md).
