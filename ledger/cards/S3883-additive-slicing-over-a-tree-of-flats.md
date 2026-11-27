---
id: S3883
aliases: [S3883]
kind: theorem
title: Additive outer-branch-free slicing inequality over a rooted tree of flats satisfying subflat slicing
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0047, S2880, S3797]
assumes: []
concludes: []
related: [S3026, S2889, S3884, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-2, attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-4]
referees: [attacks/round36-referee/referee-N78.md]
superseded_by:
tags: [round35, Dicke, recursive-hub-tree, additive-hub-bound, outside-layer]
lean:
statement_sha: 41a5333332f80fca
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$) with $\varpi^3$-normalized coefficients as in [[S2880]], fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$. Let $\mathcal{H}$ be a finite rooted tree with vertex set $\mathcal{V}$, $|\mathcal{V}| = B_{\mathrm{tot}} + 1$, whose root carries $F_{\mathrm{root}} = \mathbb{F}_2^n$ and whose other vertices $u$ carry affine flats $F_u$ of dimension $> T_*$. Put $L(F_{\mathrm{root}}) := L$ and $\Delta_3(F_{\mathrm{root}}) := \Delta_3(H_{\mathrm{deep}})$ ([[S2880]]), and for $u$ non-root, in the notation of [[S3797]], $\Delta_3(F_u) := \Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_u))$. Suppose every non-root $u$ satisfies
$$|F_u \cap \Lambda_k| \le |L(F_u)| \cdot D_k(T_*) + h_{\Delta_3(F_u)}(k).$$
For $u \in \mathcal{V}$ with children $C(u)$ set $\Delta_3^{\mathrm{in}}(F_u) := \Delta_3(F_u) \cap \Lambda_k$, $\Delta_3^{\mathrm{out}}(F_u) := \Delta_3(F_u) \setminus \Lambda_k$ and $\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u) := \Delta_3^{\mathrm{in}}(F_u) \setminus \bigcup_{v \in C(u)} F_v$. Then
$$\binom{n}{k} \le \sum_{u \in \mathcal{V}} |L(F_u)| \cdot D_k(T_*) + \sum_{u \in \mathcal{V}} \Big(\big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)\big| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big) \le (B_{\mathrm{tot}} + 1) M \cdot D_k(T_*) + \sum_{u \in \mathcal{V}} \Big(\big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)\big| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big).$$

## Description

Successor of clause (1) of S3026. Two things changed. The root convention $\Delta_3(F_{\mathrm{root}}) = \Delta_3(H_{\mathrm{deep}})$, in the route but dropped from the sealed card, is restored: without it clause (1) fails when a deep piece has $A_l = \mathbb{F}_2^n$ (R12). And "hub-regular" is replaced by the inequality the proof uses, so the card does not inherit the regimes of S3023(2b); S3885 lists the proved sufficient conditions.

The false clause (3) of S3026 (outside-layer confinement) is dropped: $g_J \equiv 0$ does not remove web discrepancy, and a 3-term null relation puts an $(n-2)$-flat in $\Delta_3^{\mathrm{out}}$ (`attacks/round35-repair/referee-R12.md`, S3026 note, explicit counterexample).

Proof: at each node, subadditivity of $h$ and $h_S(k) = |S|$ for $S \subseteq \Lambda_k$ split the in-layer discrepancy off; the part inside a child flat is charged to that child; induct from the root, where S2880(3) starts the recursion.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 2.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 4.2(1).
- `attacks/round35-repair/referee-R12.md`, S3026 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3026(1).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N78.md`): Correct. Root by S2880(3) with the sealed convention, other nodes by hypothesis; $h_S(k)=|S|$ on the layer, subadditivity, and a leaf-up induction give both inequalities. Nesting of flats is not needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
