---
id: S3563
aliases: [S3563]
kind: computation
title: "Numerical verification of intersection-level three-regime coordinate pinning and anchor-difference nullvector law"
status: proved
priority: normal
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2621, S3761, S3762, S3981, S3992, S4282]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: []
tags: [computation, three-regime, coordinate-pinning, anchor-difference, nullvector, phantom-immunity, round32, krypton]
statement_sha: 5a0b7e1340e56c6a
---

## Statement

Exact memory-capped numerical audit (`scripts/round32_krypton_audit.py`, Experiment 2) of [[S3562]], [[S3182]], [[S2981]], and [[S3164]] across $n \in \{7, 8, 9, 10\}$, $k \in \{3, 5, 7\}$, and cell multiplicities $m \in \{2, 3, 4\}$ confirms with zero violations:

1. **(Intersection-Level Three-Regime Law and Shared Single Non-Free Coordinate $i_*$ at $m_{\mathrm{nf}}(y; A_T) = 1$):** Across $1,620$ intersection cells $A_T$ ($m \in \{2, 3, 4\}$) containing $22,612$ Dicke layer points $y \in A_T \cap \Lambda_k$ ($1,640$ with $m_{\mathrm{nf}} = 0$, $8,922$ with $m_{\mathrm{nf}} = 1$, and $12,050$ with $m_{\mathrm{nf}} \ge 2$), the free-coordinate meet identity $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ holds in $1,620 / 1,620$ cells ($100\%$), every point with $m_{\mathrm{nf}}(y; A_T) = 1$ shares a single non-free coordinate $i_* \in \operatorname{supp}(y)$ across all $l \in T$ in $8,922 / 8,922$ cases ($100\%$), and $|\Lambda_k^{(\ge 2)}(A_T)| \le R_k(A_T)$ holds in $1,620 / 1,620$ cells ($100\%$).
2. **(In-Layer Anchor-Difference Nullvector Collapse into $\varpi^{-1} R$ and Phantom Subflat Immunity):** Across $720$ realized parity hulls $F_*(T,a)$ ($m \in \{2, 3, 4\}$, depths $e_j \in \{3, 4, 5, 6\}$, $13,200$ points $x \in F_*(T,a)$ and $1,573$ in-layer core points $x \in \Omega_{T,a}^\circ$), the universal anchor difference identity $\overline{\tau_{l_1}(x)} g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^*$ holds at $13,200 / 13,200$ points ($100\%$), the in-layer nullvector law $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^* = \frac{1}{2}(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}) \in \varpi^{-1} R$ holds at $1,573 / 1,573$ points of $\Omega_{T,a}^\circ$ ($100\%$), and [[S3164]](2) deep phantom subflat immunity $P_T^{\in \mu_4}|_{A_{T'}} \equiv 0$ holds in $720 / 720$ trials ($100\%$).

## Description

Computationally verifies the intersection-level three-regime decomposition and shared single non-free coordinate pinning at $m_{\mathrm{nf}}(y; A_T) = 1$, together with the in-layer anchor-difference nullvector identity $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^* = \frac{1}{2}(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}) \in \varpi^{-1} R$ of [[S3562]] across $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5, 7\}$.

## Evidence

Executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_krypton_audit.py` (Experiment 2, runtime $3.21\text{s}$, peak RSS $0.04\text{ GiB}$); documented in `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 2.2.

## History

- 2026-10-26 created in round 32 by agent 16.
- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 16, Agent 16): verdict Overclaimed: 2B "realized hulls" are synthetic random systems; immunity check tautological; row (5,3) mislabeled Status unchanged.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: $\hat q_{1j}$ is as on S3562, the polynomial of S3761 in the integer-exponent convention; the script checks S3762 in that synthetic model; stays proved, with the review's restatement.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: computation auditing clause (2) of S3164, now S3981.
- 2026-10-30 attacks/round35-repair/W2-K-report.md: S3182 here means S3182(1), now S3992; item 1 audits clause 1 identities only.
- 2026-10-31 Round 36: audits S3562 part 1 and the nullvector law with the sign of S3761, the script's convention; both stand; re-pointed to S4282; attacks/round36-referee/Y12-report.md.
