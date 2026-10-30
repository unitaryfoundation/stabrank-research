---
id: S2883
aliases: [S2883]
kind: theorem
title: Subflat 2-adic full-support absorption and proper-subflat pair-exchange slicing on heavy hubs
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S0100, S0425, S2142, S2161, S2240, S2342, S2343, S2421, S2880, S2881, S3783]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149, S2346, S2882, S4040, S3880, S3797]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-3, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, subflat-closure, full-support-absorption, ax-mceliece, heavy-hub, round31]
superseded_by: S4041
statement_sha: c7d4537fc7628b08
---

## Statement

Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F > T_* := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ ($e_{\mathrm{sh}} \ge 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$). Partition the active deep pieces on $F$ into $F_{\mathrm{full}}^{\mathrm{deep}}(F) := \{l \in H_{\mathrm{deep}} : F \subseteq A_l\}$ ($s_{\mathrm{full}}^{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(F)|$), $F_{\mathrm{prop}}^{\mathrm{deep}}(F) := \{l \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F) : \dim(A_l \cap F) > T_*\}$, and include any $l$ with $0 \le \dim(A_l \cap F) \le T_*$ in $L(F) := \{l \in [M] : A_l \cap F \ne \emptyset,\, \dim(A_l \cap F) \le T_*\}$ with $U_{\le T_*}(F) := \bigcup_{l \in L(F)}(A_l \cap F)$. Put $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) := \sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)} c_l \tau_l(x)$ ($x \in F$). Then:
1. **(Layer-Independent 2-Adic Bad-Locus Inclusion and Global Congruence on $F$):** The bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F) := \{x \in F : g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ has Boolean degree $\le 3 s_{\mathrm{full}}^{\mathrm{deep}}$ on $F$ and satisfies
   $$B_{\mathrm{full}}^{\mathrm{bad}}(F) \subseteq U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} (A_l \cap F).$$
   If $d > 3 s_{\mathrm{full}}^{\mathrm{deep}} + T_* + \lceil\log_2 M\rceil + 1$ and $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} \dim(A_l \cap F) \le d - 3 s_{\mathrm{full}}^{\mathrm{deep}} - \lceil\log_2 M\rceil - 1$, then $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \emptyset$, so $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$.
2. **(Full-Support Exchange Absorption and Proper-Subflat Slicing on $F$):** Suppose $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$, and let $a_{\mathrm{full}}(F) := a_{\max}(\mathrm{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}) \le 2 s_{\mathrm{full}}^{\mathrm{deep}}$. Whenever
   $$d = \dim F \ge a_N - 1 + \left\lceil \frac{k}{2}\big(e_{\mathrm{sh}} + a_{\mathrm{full}}(F) + 3\big) \right\rceil,$$
   the single-flat exchange replacement of $g_{\mathrm{full}, F}^{\mathrm{deep}}$ on $F$ has support dimension $d = \dim F$ and is annihilated modulo $\varpi$ by Ax-McEliece ([[S2363]](1), [[S0052]]) on $F$, while [[S2343]] and [[S2880]] applied to the proper-subflat deep web $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ yield:
   $$|F \cap \Lambda_k| \le h_{F \cap \Lambda_k}(k) \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k).$$

## Description

Shows that on any heavy intersection hub $F = A_*$, the 2-adic congruence $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ has no obstruction from $F \cap \Lambda_k$ (since $\mathbf{1}_{\Lambda_k}(x) \in R \subseteq \varpi^{-e_{\mathrm{sh}}} R$). Once $g_{\mathrm{full}, F}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ on $F$, all full-support pieces in $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ have full dimension $d = \dim F$ on $F$, so Ax-McEliece kills them without $p_1$ vanishing on $F$, and $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ is completely removed from the 3-overlap locus on $F$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 3.2 (Theorem 3.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X2.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Wrong. (2) false: the all-character decomposition at $n=12$, $k=2$ meets every hypothesis with $a_{\mathrm{full}}=0$, and the display reads $66\le0$. R12's example breaks a proof step only. (1) stands. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clause (2) false as written (R12), missing expansion of $g$ by rays of the stated dimension and depth; corrected form S3798, notation S3797, clause (1) is S3880.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: (2) refuted by X2 Example E; inclusion of (1) is S4040, degree and emptiness S3880, notation S3797, repaired slicing S4041.
