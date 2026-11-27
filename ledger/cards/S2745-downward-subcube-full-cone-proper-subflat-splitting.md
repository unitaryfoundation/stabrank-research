---
id: S2745
aliases: [S2745]
kind: proposition
title: "Downward subcube full-cone versus proper-subflat splitting of stabilizer decompositions on Lambda_k"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N08.md]
priority: archived
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: [S2560, S2562]
related: [S2149, S2740, S2741, S2742]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, downward-subcube, free-cone, proper-subflat, incidence-bound, round31]
statement_sha: de0674ae9c3fdcf9
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$). For each $x = \mathbf{1}_S \in \Lambda_k$ ($S \in \binom{[n]}{k}$), let $Q_S := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\} \cong \mathbb{F}_2^k$ be the downward coordinate $k$-subcube spanned by $S$, and partition the pieces meeting $Q_S$ into
$$T_{\mathrm{cone}}(S) := \{l \in [M] : Q_S \subseteq A_l\} = \{l \in T(x) : 0 \in A_l \text{ and } S \subseteq C_0(A_l)\},$$
$$T_{\mathrm{prop}}(S) := \{l \in [M] : \emptyset \ne A_l \cap Q_S \subsetneq Q_S\}, \qquad T_{\mathrm{rest}}(x) := T(x) \setminus T_{\mathrm{cone}}(S) \subseteq T_{\mathrm{prop}}(S).$$
Then:
1. **(Point-Indicator Restriction on $Q_S$):** On $Q_S \cong \mathbb{F}_2^k$, all $2^k - 1$ lower-weight vertices $y \in Q_S \setminus \{x\}$ lie in $\Lambda_0 \cup \dots \cup \Lambda_{k-1} \subseteq \mathbb{F}_2^n \setminus \Lambda_k$, so $\mathbf{1}_{\Lambda_k}|_{Q_S} = \mathbf{1}_{\{x\}}$ and for all $y \in Q_S$:
   $$\sum_{l \in T_{\mathrm{cone}}(S)} c_l \tau_l(y) + \sum_{l \in T_{\mathrm{prop}}(S)} c_l \tau_l(y) \mathbf{1}_{A_l \cap Q_S}(y) = \mathbf{1}_{\{x\}}(y),$$
   where each $l \in T_{\mathrm{cone}}(S)$ acts as a full-support $\mathbb{Z}_4$-quadratic phase on $Q_S$ and each $l \in T_{\mathrm{prop}}(S)$ is supported on a proper affine subflat $A_l \cap Q_S \subsetneq Q_S$ of size $\le 2^{k-1}$.
2. **(Global Incidence Bound for Proper-Subflat Coverage at Top Vertices):** Across all $x = \mathbf{1}_S \in \Lambda_k$,
   $$\sum_{x \in \Lambda_k} |T_{\mathrm{rest}}(x)| = \sum_{l=1}^M |\Lambda_k^{\mathrm{rest}}(A_l)| \le \sum_{l=1}^M \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_l)\right) D_{k-1}(\dim A_l).$$

## Description

Decomposes the local restriction of any stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$ to the downward $k$-subcube $Q_S \cong \mathbb{F}_2^k$ of $x = \mathbf{1}_S \in \Lambda_k$ into full-cube free-cone phases $T_{\mathrm{cone}}(S)$ and proper affine subflats $T_{\mathrm{prop}}(S)$, bounding the total incidence of proper-subflat coverage at top vertices $x \in \Lambda_k$ via [[S2562]].

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 5 (Proposition 5.2).

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Correct. Both clauses follow from the weight count on $Q_S$, double counting, and S2562(1) minus the cone term. |
- 2026-10-30 N08 uses correction: S0047, S1640 are never invoked; attacks/round36-referee/Z6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
