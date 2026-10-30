---
id: S3542
kind: theorem
title: "Unified k-independent point-indicator Grassmannian slicing and universal codimension-2 hull drop"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2620, S2820, S2821, S2824, S2825, S3000, S3001, S3002, S3003, S3004, S3751, S3752, S3876, S3877]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004, S2944, S2963, S3222, S3240]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [dicke, grassmannian-slicing, point-indicator, layer-hull, codimension-2, referee-synthesis]
superseded_by: S2825
statement_sha: fd7f532072cad465
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T_* = a_N - 1 + \lceil 5k/2 \rceil$, and let $S \subseteq H$ be any deep cluster of size $r = |S| \in \{3, 4\}$ with active cell $C_S^H \setminus U_{\le T_*}$ inside its layer hull $A_S^{(k)} = \operatorname{aff}(A_S \cap \Lambda_k)$ of dimension $d = d^{(k)}(A_S) \ge T_* + 2$.

1. **($k$-Independent Point-Indicator Polynomial and Grassmannian Threshold, `S3000`–`S3005`):**
   For any point $x^* \in (C_S^H \setminus U_{\le T_*}) \cap \Lambda_k$, the affine indicator $\mathbf{1}_{\{x^*\}}(x) = \prod_{j=1}^d (1 + u_j(x) + u_j(x^*))$ on $A_S^{(k)}$ has degree $d$ and eliminates the weight-$k$ factor $\prod_{i \in I}(1 + x_i)$ of [[S2824]]. Consequently, if every puncture $P_m^{(k)} = A_S^{(k)} \cap A_m$ ($m \in H \setminus S$) has $\dim P_m^{(k)} \le d_{r+1}^{\mathrm{hull}}$, then the active cell is $100\%$ empty whenever
   $$d > d_{\mathrm{cut}}^{\mathrm{pt}}(r) := d_{r+1}^{\mathrm{hull}} + 3r - 1 + \lceil \log_2 M \rceil,$$
   strictly improving the $k$-dependent threshold $d_{\mathrm{cut}}^{\mathrm{hull}}(r) = d_{r+1}^{\mathrm{hull}} + k + 3r - 1 + \lceil \log_2 M \rceil$ by $k$ dimensions.
2. **(Universal Codimension-2 Layer-Hull Drop on All Surviving Deep 3-Cells, `S3140`–`S3145`):**
   For every surviving deep 3-cell $T = \{l_1, l_2, l_3\}$ ($r = 3$, $\delta \in \{1, 2\}$) and every $m \in H \setminus T$, either $T$ is absorbed into $\operatorname{Ov}_4(H)$ or the layer-hull puncture $P_m^{(k)} = \operatorname{aff}(A_{T \cup \{m\}} \cap \Lambda_k)$ has codimension at least $2$ in $A_T^{(k)}$ ($\dim P_m^{(k)} \le d^{(k)}(A_T) - 2$). By 2-flag Grassmannian slicing (`S3143`), all codimension-2 punctures are exhausted at threshold $d_{\mathrm{cut}}^{\mathrm{hull,codim2}}(3) = d_4^{\mathrm{hull}} + 5 + \lceil \frac{1}{2}\log_2 M \rceil$.
3. **(Multi-4-Cell Packing Ceiling inside a Fixed 3-Cell Layer Hull, `S3145`):**
   For any surviving deep triple $T$ with $d = d^{(k)}(A_T)$ and any $M' \le M$ distinct fourth flats $A_{m_1}, \dots, A_{m_{M'}}$,
   $$\left|\Lambda_k \cap \bigcup_{j=1}^{M'} (A_T \cap A_{m_j})\right| \le \min\!\big\{M' D_k(d - 2),\; D_k(d)\big\}.$$

## Proof

Combine `S3000`–`S3005` for (1) and `S3140`–`S3146` for (2)–(3). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; the $k$-free cutoff $d_{\mathrm{cut}}^{\mathrm{pt}}$ and the 2-flag cutoff have no card.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: same replacement as S3142 where the card uses only those clauses.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3005 re-pointed to S3876, S3877; card already stated, generic citation.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: proof withdrawn; the card cites the range S3140-S3146 with no step, verdict Unverifiable in the review.
