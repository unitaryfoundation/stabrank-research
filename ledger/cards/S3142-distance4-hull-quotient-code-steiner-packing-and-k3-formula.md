---
id: S3142
aliases: [S3142]
kind: theorem
title: "Distance-4 hull quotient code partial Steiner r-system packing, cross-layer support exclusion, and quadratic k = 3 hull bounds"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0740, S1640, S2560, S2561, S2703, S2820, S2821, S3751, S3752]
related: [S0351, S0622, S2149, S3144, S3145]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [Dicke, layer-hull, distance-4-code, steiner-system, third-layer, cross-layer-exclusion]
referees: [attacks/round35-repair/referee-R17.md]
statement_sha: 667f4bc4255fa270
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), and let $\bar{A}_0^{(k)} \subseteq \mathbb{F}_2^q$ ($q = q_{\mathrm{nz}}^{(k)}(A)$) be its even-weight hull quotient code of dimension $d_{\mathrm{code}} = d_{\mathrm{code}}^{(k)}(A)$ and minimum distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$, with reduced coset $\bar{A}^{(k)} = \pi_{A^{(k)}}(A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})})$ (`S2821`).

1. **(Universal Overlap Bound, Partial Steiner $(r-1, r, q)$-System Packing, and Cross-Layer Support Exclusion):** For any two distinct words $u \in \bar{A}^{(k)} \cap \Lambda_r$ and $u' \in \bar{A}^{(k)} \cap \Lambda_{r'}$ ($r \equiv r' \equiv k - r_1 \pmod 2$),
   $$\big|\mathrm{supp}(u) \cap \mathrm{supp}(u')\big| \le \frac{r + r'}{2} - 2.$$
   Consequently:
   - *(Same-Layer Partial Steiner $(r-1, r, q)$-System, $r' = r \ge 2$):* Every $(r-1)$-element subset of $[q]$ is contained in at most one word of $\bar{A}^{(k)} \cap \Lambda_r$. On any RREF information set $I_{\mathrm{piv}} \subseteq [q]$ of size $d_{\mathrm{code}}$ for $\bar{A}_0^{(k)}$, the slice counts $m_w^{(r)} := |\{u \in \bar{A}^{(k)} \cap \Lambda_r : |\mathrm{supp}(u) \cap I_{\mathrm{piv}}| = w\}|$ satisfy
     $$m_{r-1}^{(r)} + r \cdot m_r^{(r)} \le \binom{d_{\mathrm{code}}}{r - 1}, \qquad N_r(\bar{A}^{(k)}) := \big|\bar{A}^{(k)} \cap \Lambda_r\big| \le \min\!\left(\frac{1}{r}\binom{q}{r - 1},\;\; D_{r-1}(d_{\mathrm{code}}) - \mathbf{1}_{0 \in \bar{A}^{(k)}} - (r - 1) m_r^{(r)}\right).$$
   - *(Cross-Layer Support Exclusion, $r' = r - 2 \ge 0$):* For every $u' \in \bar{A}^{(k)} \cap \Lambda_{r-2}$ and every $u \in \bar{A}^{(k)} \cap \Lambda_r$, $|\mathrm{supp}(u) \cap \mathrm{supp}(u')| \le r - 3 < |\mathrm{supp}(u')|$, so $\mathrm{supp}(u') \not\subseteq \mathrm{supp}(u)$.

2. **(Steiner Triple Disjointness and Exact Quadratic Variable-Support Bound at $k = 3$):** At $k = 3$ with $r_1 = 0$, let $s_w = s_w^{(3)}(A)$ ($w \in [q]$), let $s_b = |C_b(A^{(3)})|$ if $\bar{A}^{(3)} \cap \Lambda_1 = \{e_b\}$ and $s_b = 0$ if $\bar{A}^{(3)} \cap \Lambda_1 = \emptyset$, and let $P_{\ne b}^{(3)}(A) := \sum_{w \ne b} \binom{s_w}{2}$. Then:
   - whenever $\bar{A}^{(3)} \cap \Lambda_1 = \{e_b\}$, no triple $u \in \bar{A}^{(3)} \cap \Lambda_3$ contains $b$ ($b \notin \mathrm{supp}(u)$), every coordinate $w \in [q] \setminus \{b\}$ has degree $\deg_{\bar{A}^{(3)} \cap \Lambda_3}(w) \le d_{\mathrm{code}}$, and
     $$N_3(\bar{A}^{(3)}) \le \min\!\left(\frac{1}{3}\binom{q - \mathbf{1}_{s_b \ge 1}}{2},\;\; \frac{q - \mathbf{1}_{s_b \ge 1}}{3}\big(d_{\mathrm{code}} + 1 - \mathbf{1}_{s_b \ge 1}\big),\;\; D_2(d_{\mathrm{code}}) - \mathbf{1}_{s_b \ge 1} - 2 m_3^{(3)}\right);$$
   - across all swap profiles $(s_w)_{w \in [q]}$,
     $$\begin{aligned}
     |A \cap \Lambda_3| &= \binom{s_b}{3} + s_b P_{\ne b}^{(3)}(A) + \sum_{\{w_1, w_2, w_3\} \in \bar{A}^{(3)} \cap \Lambda_3} s_{w_1} s_{w_2} s_{w_3} \\
     &\le \binom{s_b}{3} + s_b P_{\ne b}^{(3)}(A) + \frac{s_{\max}^{(3)}(A)}{3}\left(\binom{|V_{\mathrm{var}}(A^{(3)})| - s_b}{2} - P_{\ne b}^{(3)}(A)\right) \\
     &\le \frac{s_{\max}^{(3)}(A)}{3}\binom{|V_{\mathrm{var}}(A^{(3)})|}{2} \le \frac{s_{\max}^{(3)}(A)}{3}\binom{\min\!\big(n,\; 3(d^{(3)}(A) + 1)\big)}{2}.
     \end{aligned}$$

## Description

Exploits the even-weight minimum distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$ (`S2821(2)`) to show that each weight-$r$ slice $\bar{A}^{(k)} \cap \Lambda_r$ is a partial Steiner $(r-1, r, q)$-system and cannot contain the support of any word in $\bar{A}^{(k)} \cap \Lambda_{r-2}$. At $k = 3$, this proves that $\bar{A}^{(3)} \cap \Lambda_3$ is a partial Steiner triple system disjoint from $b$ and yields the quadratic variable-support bound $|A \cap \Lambda_3| \le \frac{1}{3} s_{\max}^{(3)}(A) \binom{|V_{\mathrm{var}}(A^{(3)})|}{2}$.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§3, Theorem 3.1) and verified in `scripts/r31_43_distance4_hull_quotient_check.py`.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Minor. Every clause proved. One chain link at $k=3$ is cited to S3140(2), which does not give it; repaired below in three lines. |
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: S3140, S3141 replaced by S3751, S3752; the card then stands (R17 Minor, yes).
- 2026-10-30 attacks/round35-repair/W2-I-report.md: S3141 is not invoked in route section 3, and the one S3140 citation is replaced by R17's repair, so both leave `uses`.
- 2026-10-30 Route 43 never cites S0065; attacks/round36-referee/Y1-report.md.
