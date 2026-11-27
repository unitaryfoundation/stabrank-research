---
id: S3362
aliases: [S3362]
kind: theorem
title: "Universal sub-sunflower full-support law, affinely-independent linear intersection bound, and core free-cone dichotomy"
status: refuted
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S2140, S2541, S2560, S2562, S2820, S2822, S2841, S3360]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-21]
referees: []
tags: [Dicke, sub-sunflower, full-support-law, linear-intersection-bound, free-cone-dichotomy, round32]
superseded_by: S3704
statement_sha: 0d2d92219f37dc5b
---

## Statement

Let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ ($p \ge 1$) be any $p$-sunflower of core $S$ ($|S| = r \in [0, k-1]$) and petals $P_1, \dots, P_p$ ($|P_i| = k - r \ge 1$), spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(\mathcal{X}) = \iota(\mathrm{Odd}(\mathbb{F}_2^p))$ and $\widetilde{F}_p = \tilde{\iota}(\mathbb{F}_2^p)$. For any affine flat $A \subseteq \mathbb{F}_2^n$, define its petal incidence set $I_A := \{i \in [p] : x_i \in A\} = \iota^{-1}(A \cap \mathcal{X})$ and $s_A := |I_A| = |A \cap \mathcal{X}| \in \{0, 1, \dots, p\}$.
1. **(Universal Sub-Sunflower Full-Support Law):** Whenever $s_A \ge 1$, the flat $A$ (and its $k$-layer hull $A^{(k)} = \mathrm{aff}_{\mathbb{F}_2}(A \cap \Lambda_k)$) automatically contains the entire $(s_A - 1)$-dimensional sub-sunflower flat
   $$F_{I_A} := \mathrm{aff}_{\mathbb{F}_2}\{x_i : i \in I_A\} = \iota\!\big(\mathrm{Odd}(\mathbb{F}_2^{I_A})\big) \subseteq F_p \cap A^{(k)} \subseteq F_p \cap A$$
   ($|F_{I_A}| = 2^{s_A - 1}$), on which $A$ has $100\%$ full support, while $F_{I_A} \cap \Lambda_k = \{x_i : i \in I_A\}$ has size strictly $s_A$, every pair $i_1, i_2 \in I_A$ gives a swap vector $x_{i_1} + x_{i_2} = \mathbf{1}_{P_{i_1}} + \mathbf{1}_{P_{i_2}} \in \mathrm{dir}(A^{(k)}) \cap \Lambda_{2(k-r)}$, and all $2^{s_A - 1} - s_A = \sum_{j \ge 1} \binom{s_A}{2j+1}$ higher odd combinations lie strictly outside $\Lambda_k$ inside $A^{(k)} \cap \Lambda_{k + 2j(k-r)}$.
2. **(Affinely-Independent Linear Intersection Bound):** Because $\{x_i : i \in I_A\}$ is affinely independent over $\mathbb{F}_2$, the number of petals of $\mathcal{X}$ contained in $A$ is bounded linearly by $\dim(A \cap F_p)$ and $\dim A^{(k)}$:
   $$|A \cap \mathcal{X}| = s_A = \dim F_{I_A} + 1 \le \dim(A \cap F_p) + 1 \le \dim A^{(k)} + 1 \le \dim A + 1.$$
   In particular, every low-dimension flat $A$ with $\dim A^{(k)} \le T_*$ contains at most $T_* + 1$ points of any sunflower $\mathcal{X} \subseteq \Lambda_k(\mathbb{F}_2^n)$.
3. **(Core-Containing Free-Cone vs. Origin-Avoiding Dichotomy on $\widetilde{F}_p$):** Let $\widetilde{W}_A := \tilde{\iota}^{-1}(\widetilde{F}_p \cap A) \subseteq \mathbb{F}_2^p$. If $\mathbf{1}_S = \tilde{\iota}(0) \in A$ and $s_A \ge 1$, then $A$ contains the entire $s_A$-dimensional free subcube $\tilde{\iota}(\mathbb{F}_2^{I_A}) = \mathbf{1}_S + \mathrm{span}_{\mathbb{F}_2}(\mathbf{1}_{P_i} : i \in I_A) \subseteq A$; if $\mathbf{1}_S \notin A$, then $\widetilde{W}_A \cap \mathbb{F}_2^{I_A} = \mathrm{Odd}(\mathbb{F}_2^{I_A})$ is origin-avoiding with zero free coordinates on $\mathbb{F}_2^{I_A}$.

## Description

Establishes that because the petals $x_1, \dots, x_p$ of any $p$-sunflower in $\Lambda_k(\mathbb{F}_2^n)$ correspond to the standard basis vectors $e_1, \dots, e_p \in \Lambda_1(\mathbb{F}_2^p)$, every subset $\{x_i : i \in I_A\} = A \cap \mathcal{X}$ is affinely independent and spans an $(s_A - 1)$-dimensional sub-sunflower flat $F_{I_A} \subseteq F_p \cap A^{(k)}$ on which $A$ has $100\%$ full support. This immediately caps $|A \cap \mathcal{X}| \le \dim(A \cap F_p) + 1 \le \dim A^{(k)} + 1$ linearly in dimension (rather than $D_k(\dim A)$).

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 2 (Theorem 2.1) and verified in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-07-report.md`, under this card.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Wrong: (2) $\dim(A\cap F_p)\le\dim A^{(k)}$ false: $A=\{x_1,x_1+x_2+x_3\}$; (1),(3) and the end bounds correct, and downstream cards use only those
- 2026-10-30 attacks/round35-repair/succ-07-report.md: clauses (1), (3) true as S3703, S3705, but the link $\dim(A\cap F_p)\le\dim A^{(k)}$ in clause (2) is false; the corrected chain is S3704.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the step cites S2841(1) as well, so S3120 leaves `uses`.
