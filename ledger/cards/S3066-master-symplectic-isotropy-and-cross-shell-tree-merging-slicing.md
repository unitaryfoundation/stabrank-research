---
id: S3066
slug: master-symplectic-isotropy-and-cross-shell-tree-merging-slicing
title: Master Symplectic Isotropy, 3-Cell Coefficient Locking, and Cross-Shell Slicing Theorem
kind: theorem
status: deprecated
priority: high
tags: [dicke-state, magic-kernel, round31-argon, symplectic-isotropy, master-theorem, cross-shell-slicing]
uses: [S0001, S0420, S0425, S2342, S2522, S2524, S2621, S2860, S2864, S2880, S2882, S3971, S3750, S3900, S3901, S3902, S3903, S3904, S3905, S3924, S3926, S4261, S4262]
related: [S0023, S2803, S3693, S3750, S3902, S3903, S3904, S3905]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3902
statement_sha: 7c7c0edee6fe7fc1
---

## Statement

Fix odd $k \in \{3, 5, 7\}$ and $n \ge 2k + 2$. Combining the Symplectic Quadric-Atom Exclusion theorems (`S2860`–`S2865`), Zero-Crosstalk 3-Cell Elimination (`S2802`), Cross-Shell Spanning-Forest Rigidity (`S2340`–`S2345`, `S2621`–`S2622`), Defect-1 Container Shift Algebra (`S2522`–`S2524`), and Telescoping Coset-Hub Elimination (`S2880`–`S2883`), every optimal stabilizer decomposition of $\ket{D^n_k}$ satisfies the following four structural laws on all high-dimension intersections ($\dim A_{12} = r \ge 6$, $\mathrm{rank}(\Omega|_W) = 2m \ge 4$, $\dim A_{123} \ge r - 2$, $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1) \ge 2$):

1. **Universal Symplectic Isotropy and Phase Collapse (`S3060`)**: Every such 2-cell $A_{12}$ and 3-cell $A_{123}$ has identically vanishing quadratic phase differences ($\Delta q_{ab} \equiv 0 \pmod 2$) and vanishing alternating bilinear coboundary ($B_{abc} \equiv 0 \pmod 2$), reducing all $2^r$ possible relative phase values on each weight-$k$ slice to a single constant sign $\varepsilon_{ab} \in \{\pm 1\}$.
2. **Defect-1 Single-Sign Confinement (`S3060`)**: For every $\delta = 1$ container $A_3 = u_0 + W \oplus \mathbb{F}_2 v_3$ of $A_{12} = u_0 + W$, the symplectic shift functional $\Omega(v_3, \cdot)|_W$ vanishes identically ($v_3 \in W^\perp$), confining $\Delta q_{13}|_{A_3}$ to depend only on the single bit $x_3 \in \{0, 1\}$.
3. **Sibling Shallow-Difference Law and Spanning-Forest Collapse (`S3061`–`S3062`)**: All pure exchange 3-cell discrepancies $\Delta_e$ in the `S2622` cross-shell spanning-forest system vanish identically ($\Delta_e = 0$), collapsing every connected component of $\mathcal{G}_2(k) \cup \mathcal{G}_3^{\mathrm{symp}}(k)$ across shells to a single scalar degree of freedom $\lambda_{\mathcal{C}}$.
4. **Elimination of Pure High-Dimension 3-Cells and Mandatory 4-Cell / Lagrangian Cascade (`S3063`–`S3065`)**: Every non-phantom 3-cell $A_{123} \cap \Sigma^n_k \neq \emptyset$ with $\dim(A_{123}) \ge r - 2$ and $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2$ has empty pure 3-cell locus ($A_{123}^{\circ} = \emptyset$) and is completely covered on $\Sigma^n_k$ by 4-cells $A_{123m}$, while any merged flat-phase tree component is bounded in dimension by the Lagrangian threshold $d_a - m_a$.

## Proof

See Section 5 (Theorem 5.2) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Overclaimed. Route Thm 5.2 is a slicing bound; none of the four laws appears. They restate S3060-S3065; optimality is never used, no proof for optimal decompositions. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 entry unclear in the text.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; no proof of any of the four laws for optimal decompositions, route 5.2 is another theorem whose true form is S3693 with S3902; tainted anyway through S3063-S3065.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 39 uses S2622(3) on a subflat, S3971(3). S2344 is a range citation only; the route never names it. Card stays stated.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: range citation only; the card has no proof of its four laws (R14), so no step invokes S2883.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: range citation S2340-S2345 only; route 39 never names S2345. Card stays stated.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S3060 to S3750, S3924; S3061, S3065 to S3900, S3926; S3062 to S3901, S3902; S3063 to S3903; S3064 to S3904, S3905. Stays stated: no proof for optimal decompositions.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 39 never cites S2422 and the card body does not either; edge dropped so that deprecating S2422 does not taint it.
- 2026-10-30 Range citation only: route 39 Thm 5.2 names none of them and the card has no proof of its laws; stays stated; attacks/round36-referee/Z8-report.md.
- 2026-10-30 Range citation only; route 39 Theorem 5.2 never names S2881 and the card has no proof of its laws; stays stated, attacks/round36-referee/Z9-report.md.
- 2026-10-30 Route 39 never cites S0065; the card stays stated; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Route 39 sections 3, 4 cite S2340(1),(2) and S2341(1), which stand in S4261, S4262; status stays stated; see attacks/round36-referee/Y10-report.md.
- 2026-10-31 Law 3 uses undefined objects, all sources are dead, Laws 1, 4 fail without optimality and no proof uses it; sound content S3902 with S3693; see attacks/round38-prove/P05-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q09.md` confirmed the rejection of the sealed text.
