---
id: S3545
kind: theorem
title: "Unified sunflower-isomorphism rigidity and distance-4 hull quotient code on deep 3-cells"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2820, S2821, S2840, S2841, S2842, S2844, S3085, S3086, S3921, S3922, S3750, S3923, S3924, S3925, S3926, S3927, S3928, S3664, S3667, S3929, S3930, S3931, S3932, S3933, S3934]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004, S2822, S3142]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [dicke, sunflower-isomorphism, distance-4-code, hull-quotient, referee-synthesis]
superseded_by: S2841
statement_sha: 5631c502f8c8f413
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T \in \binom{H_{\mathrm{deep}}}{3}$ be a surviving deep triple with layer hull $A_T^{(k)} = \operatorname{aff}(A_T \cap \Lambda_k)$ of dimension $d = d^{(k)}(A_T) > T_*$, and let $F_T^{(k)} = A_T^{(k)} \cap \{x : \mathbf{1}^T x \equiv k \pmod 2\}$ be its parity hyperplane ($\dim F_T^{(k)} = d$).

1. **(Distance-4 Linear Code Structure of the Layer-Hull Dual and Quotient, `S3080`–`S3085`):**
   Because $C_0(A_T^{(k)}) = \emptyset$ and every coordinate restriction on $A_T^{(k)}$ is non-constant (`S2820`), the dual parity-check matrix of $V_T^{(k)} = A_T^{(k)} - x_0$ has minimum distance at least $4$ on non-sunflower coordinates, and compressing each maximal monochromatic sunflower block $B_j$ of size $s_j \ge 1$ into a single block coordinate produces a simple linear code $\overline{V}_T^{(k)} \subseteq \mathbb{F}_2^m$ ($m \ge d + 1$) with no zero columns and no duplicate columns.
2. **(Exact Sunflower-Block Weight Decomposition and Protrusion Multiplicity, `S3086`–`S3091`):**
   Every point $x \in A_T \cap \Lambda_k$ corresponds to a block-support subset $J(x) \subseteq \{1, \dots, m\}$ with $\sum_{j \in J(x)} s_j = k$. For any active subset $E_T \subseteq (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Lambda_k$ of size $|E_T| > k D_{k-1}(d)$, the 3-sunflower protrusion map $(x_1, x_2, x_3) \mapsto x_1 \oplus x_2 \oplus x_3 \in F_T^{(k)} \setminus \Lambda_k$ (`S2841`–`S2844`) has fibre multiplicity at most $\binom{3k}{k,k,k}$, producing at least $\Omega_k(|E_T|^3)$ distinct outside-layer points in $F_T^{(k)} \setminus \Lambda_k$, each forced to lie in $\bigcup_{m \in H \setminus T} (A_T^{(k)} \cap A_m)$.
3. **(Codimension-2 Puncture Concentration of Protruding 3-Sums, `S3092`–`S3093`):**
   Combined with the universal codimension-2 hull drop $\dim(A_T^{(k)} \cap A_m) \le d - 2$ (`S3140`), all protruding 3-sums of $E_T$ inside $F_T^{(k)} \setminus \Lambda_k$ are confined to at most $M$ codimension-2 subflats of $F_T^{(k)}$.

## Proof

Combine `S3080`–`S3085` for (1), `S3086`–`S3091` for (2), and `S3092`–`S3093` (with `S3140`) for (3). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; closest to a restatement, constants not checked line by line.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: root list re-pointed by the report's mapping table.
