---
id: S4131
aliases: [S4131]
kind: theorem
title: Weight-1 and weight-2 shell structure of flats and odd-leader free-cone Kraft law, corrected forms
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S2400, S2560]
assumes: []
concludes: []
related: [S2743, S2540, S2568, S3043]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round36-referee/referee-N08.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, Dicke, weight-1-shell, weight-2-shell, free-cone-inheritance, kraft-sum-rule]
lean:
statement_sha: eaac94dbda16b2ba
---

## Statement

In the setting of [[S2400]] with $k \ge 3$, write $A_l = \{x \in \mathbb{F}_2^n : M_l x = b_l\}$, use the column classes of [[S2560]], and for a flat $A \ni 0$ put $\mathcal{Q}_0(A) := \mathbb{F}_2^{C_0(A)} \times \{0\}$ and $\Lambda_k^{\mathrm{cone}}(A) := \mathcal{Q}_0(A) \cap \Lambda_k$.

1. **(Weight-1 and weight-2 shell structure):** For every flat $A_l$,
   $$A_l \cap \Lambda_1 = \begin{cases} \{e_i : i \in C_0(A_l)\} & \text{if } 0 \in A_l \quad (|A_l \cap \Lambda_1| = s_0(A_l)), \\ \{e_i : i \in C_{b_l}(A_l)\} & \text{if } 0 \notin A_l \quad (|A_l \cap \Lambda_1| = s_{b_l}(A_l) \le s_{\max}(A_l)). \end{cases}$$
   For any $T \subseteq [M]$ with $0 \in A_T$ and any external flat $A_{l'}$:
   - if $0 \in A_{l'}$, then $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_1 = \{e_i : i \in C_0(A_{T \cup \{l'\}})\}$ and $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_2 = \binom{C_0(A_{T \cup \{l'\}})}{2} \sqcup \bigsqcup_{v \ne 0} \binom{C_0(A_T) \cap C_v(A_{l'})}{2}$;
   - if $0 \notin A_{l'}$, then $|(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_1| = |C_0(A_T) \cap C_{b_{l'}}(A_{l'})| \le \min(s_{\max}(A_{l'}),\, s_0(A_T))$.

2. **(Odd-leader covering, weight-1 inheritance and subcube Kraft law):** Let $T \subseteq H_{\mathrm{deep}}$ be non-empty with $0 \in A_T$ and $|T_{\max}(T)|$ odd, let $e_T$ be as in [[S2400]], and put $N_T := H_{\ge e_T} \setminus T$. Then:
   - **(Covering):** $A_T \setminus U_{\le T_*} \subseteq \bigcup_{l' \in N_T} (A_T \cap A_{l'})$.
   - **(Weight-1 inheritance):**
     $$s_0(A_T) \le \sum_{\substack{l' \in N_T \\ 0 \in A_{l'}}} s_0(A_{T \cup \{l'\}}) + \sum_{\substack{l' \in N_T \\ 0 \notin A_{l'}}} \min\big(s_{\max}(A_{l'}),\, s_0(A_T)\big) + |L| \cdot (T_* + 1).$$
   - **(Subcube Kraft rule):** For $l' \in N_T$ let $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'})$, with $2^{-c_0(T; l')} := 0$ if $\mathcal{Q}_0(A_T) \cap A_{l'} = \emptyset$. Either some $l' \in N_T$ has $c_0(T; l') = 0$ (so $0 \in A_{l'}$, $C_0(A_{T \cup \{l'\}}) = C_0(A_T)$ and $\Lambda_k^{\mathrm{cone}}(A_T) = \Lambda_k^{\mathrm{cone}}(A_{T \cup \{l'\}})$), or $c_0(T; l') \ge 1$ for all $l' \in N_T$ and
     $$\sum_{l' \in N_T} 2^{-c_0(T; l')} \ge 1 - |L| \cdot 2^{T_* - s_0(A_T)},$$
     forcing $\min_{l' \in N_T} c_0(T; l') \le \lceil \log_2 |N_T| \rceil + 1$ whenever $s_0(A_T) \ge T_* + \lceil \log_2(2|L|) \rceil$.

## Description

Successor of S2743. Two displays of its clause 2 were false; clause 1 and the Kraft sum rule stand.

- Weight-1 inequality: a low flat missing $0$ holds $\dim + 1$ weight-1 points, not $\dim$. N08's Counterexample A reads $4 \le 3$ on $\mathbb{F}_2^5$. Now $|L| \cdot (T_* + 1)$.
- Forcing: $|H_{\ge e_T}| - |T|$ undercounts $N_T$ when $T$ has non-leaders. N08's Counterexample B has $|H_{\ge14}| - |T| = 1$ with all $c_0 = 2$. Now $|N_T|$; the two agree exactly when $T = T_{\max}(T)$.
- $c_0$ gets the convention for empty intersections.
- The covering is now a stated clause, since S2400(3) is sealed for single flats only.

Proof. Clause 1 is the column test from S2560: $e_i \in A_l$ iff $M_l e_i = b_l$, and for $0 \in A_{l'}$, $e_i + e_j \in A_{l'}$ iff columns $i, j$ of $M_{l'}$ agree. The route cites S2540(2) for the second fact; only that one line is needed, so S2540 is not a dependency.

Covering: for $x \in A_T \setminus U_{\le T_*}$ let $T(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\} \supseteq T$. By S2400(1), $|T_{\max}(T(x))|$ is even. If no piece of $N_T$ passed through $x$, then $T_{\max}(T(x)) = T_{\max}(T)$ would be odd.

Weight-1: union bound over the $e_i$, $i \in C_0(A_T)$, with $|A_{l'} \cap \Lambda_1| \le \dim A_{l'} + 1$ on $L$ and clause 1 on $N_T$. Kraft: count $\mathcal{Q}_0(A_T)$ with $|\mathcal{Q}_0(A_T) \cap U_{\le T_*}| \le |L| 2^{T_*}$. Forcing: the right side is $\ge \frac12$, then average over $N_T$.

$\mathcal{Q}_0(A_T) \subseteq A_T$ follows from S2560(1), so S2568 is not needed. S0047, S1640, S2561 are never invoked; S2240 gave notation only, which S2400 restates (N08).

## Evidence

- `attacks/round31-argon/23-lower-weight-shells-pinning.md`, Theorem 4.1.
- `attacks/round36-referee/referee-N08.md`, sections 2 and 4 (S2743).

## History

- 2026-10-30 created in round 36 by agent Z6, successor of S2743.
- 2026-10-30 Successor of S2743 with corrected weight-1 inequality and forcing bound; attacks/round36-referee/Z6-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Column test from S2560 gives clause 1. Covering via S2400(1) at $T(x)$, then the $\dim + 1$ count on $L$, Kraft and averaging over $N_T$ all check. |
