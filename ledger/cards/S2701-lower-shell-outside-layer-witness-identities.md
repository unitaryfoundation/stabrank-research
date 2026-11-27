---
id: S2701
aliases: [S2701]
kind: lemma
status: refereed
priority: archived
title: "Lower-shell outside-layer witness identities for free-touching weight-3 and weight-k flat sections"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S2560, S2700, S4100]
related: [S0351, S2141, S2568, S2704, S2705]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, outside-layer-protrusion, lower-weight-shells, free-subcube]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: 5d8b9fcc4c5ad5bc
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty affine flat with free coordinate cone $C_0(A)$ of size $s_0(A) = |C_0(A)|$. For any $k \ge 1$, partition $A \cap \Lambda_k = (A \cap \Lambda_k)_{\mathrm{free}} \sqcup (A \cap \Lambda_k)_{\mathrm{red}}$, where $(A \cap \Lambda_k)_{\mathrm{free}} := \{x \in A \cap \Lambda_k : \mathrm{supp}(x) \cap C_0(A) \ne \emptyset\}$ and $(A \cap \Lambda_k)_{\mathrm{red}} := \{0\} \times (A_{\mathrm{red}} \cap \Lambda_k)$.

1. **(Universal Downward Free-Flip Witness Map):** For every $x \in (A \cap \Lambda_k)_{\mathrm{free}}$ and every $1 \le r \le |\mathrm{supp}(x) \cap C_0(A)|$, flipping any $r$-subset $R \in \binom{\mathrm{supp}(x) \cap C_0(A)}{r}$ yields an outside-layer point $y = x + \mathbf{1}_R \in A \cap \Lambda_{k-r}$. In particular, at $r = 1$:
   $$\big|(A \cap \Lambda_k)_{\mathrm{free}}\big| \le \sum_{j=0}^{k-1} (k - j)\binom{s_0(A)}{k-j}|A_{\mathrm{red}} \cap \Lambda_j| = \sum_{y \in A \cap \Lambda_{k-1}} \big|C_0(A) \setminus \mathrm{supp}(y)\big| \le s_0(A)\big|A \cap \Lambda_{k-1}\big|.$$
   Consequently, if $A \cap \Lambda_{k-1} = \emptyset$, then $(A \cap \Lambda_k)_{\mathrm{free}} = \emptyset$ and $A \cap \Lambda_k = A_{\mathrm{red}} \cap \Lambda_k$.

2. **(Exact Lower-Shell Witness Identities at $k = 3$ for $0 \in A$):** When $0 \in A$, we have $|A \cap \Lambda_1| = s_0(A)$ and $|A \cap \Lambda_2| = \binom{s_0(A)}{2} + P(A)$, and the free-touching locus $(A \cap \Lambda_3)_{\mathrm{free}} = \mathcal{F}_{3,0}(A) \sqcup \mathcal{F}_{3,2}(A)$ is completely determined by the outside-layer sections $A \cap \Lambda_1$ and $A \cap \Lambda_2$:
   $$\mathcal{F}_{3,0}(A) = \binom{A \cap \Lambda_1}{3}, \qquad \mathcal{F}_{3,2}(A) = (A \cap \Lambda_1) \times \left((A \cap \Lambda_2) \setminus \binom{A \cap \Lambda_1}{2}\right),$$
   $$\big|(A \cap \Lambda_3)_{\mathrm{free}}\big| = \binom{|A \cap \Lambda_1|}{3} + |A \cap \Lambda_1|\left(|A \cap \Lambda_2| - \binom{|A \cap \Lambda_1|}{2}\right).$$

3. **(Exact Lower-Shell Witness Identities at $k = 3$ for $0 \notin A$):** When $0 \notin A$, we have $|A \cap \Lambda_1| = s_b(A)$ and $|A \cap \Lambda_2| = s_0(A) s_b(A) + P_b(A)$, and
   $$\big|(A \cap \Lambda_3)_{\mathrm{free}}\big| = |\mathcal{F}_{3,1}(A)| + |\mathcal{F}_{3,2}(A)| = \binom{s_0(A)}{2}|A \cap \Lambda_1| + s_0(A)\Big(|A \cap \Lambda_2| - s_0(A)|A \cap \Lambda_1|\Big) \le s_0(A)|A \cap \Lambda_2|.$$

## Description

Proved in Lemma 2.1 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Because $e_i \in \mathrm{dir}(A)$ for every $i \in C_0(A)$, deleting ones from $\mathrm{supp}(x) \cap C_0(A)$ keeps the vector inside $A$ while dropping its Hamming weight into $\Lambda_{k-r}$. At $k = 3$, this expresses all of $\mathcal{F}_{3,0}(A) \sqcup \mathcal{F}_{3,1}(A) \sqcup \mathcal{F}_{3,2}(A)$ directly in terms of $s_0(A)$ and the lower-weight outside-layer sections $A \cap \Lambda_1$ and $A \cap \Lambda_2$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§2, Lemma 2.1).
- Computational verification: `scripts/r31_21_verify.py` (`S2709`).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Correct. The incidence bijection gives the equality chain; the lower-shell formulas and $\binom{s_0}{2} - s_0^2 \le 0$ check at $k = 3$. |
- 2026-10-30 The $\Lambda_2$ counts of clauses 2, 3 are the clique and biclique counts, S4100(2), (3). See attacks/round36-referee/Z3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
