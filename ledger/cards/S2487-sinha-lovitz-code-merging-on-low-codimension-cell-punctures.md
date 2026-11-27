---
id: S2487
aliases: [S2487]
kind: proposition
title: Sinha-Lovitz code merging on low-codimension cell punctures
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2486]
assumes: []
concludes: []
related: [S2108, S2149, S2240, S2484]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round37-referee/referee-R10.md]
superseded_by:
tags: [cells, code-merging, sinha-lovitz, low-codimension, clustering, round31]
statement_sha: 39d72105ab3495d0
---

## Statement

Let $A_T \subseteq \mathbb{F}_2^n$ ($\dim A_T = d$) be an intersection flat and let $B_l = A_T \cap A_l \subsetneq A_T$ ($l \in S_{\mathrm{low}}(T)$, $|S_{\mathrm{low}}(T)| = k_{\mathrm{low}}$) be punctures of codimension $c_l = \mathrm{codim}_{A_T}(B_l) \le c_*$. For $j \in T$ and $l \in S_{\mathrm{low}}(T)$, let $|\hat{s}_{j, A_T}\rangle := 2^{-d/2}\tau_j \mathbf{1}_{A_T}$ and $|\hat{s}_{l, B_l}\rangle := 2^{-(d - c_l)/2}\tau_l \mathbf{1}_{B_l}$ be the normalized cell stabilizer states.
1. **(Code Merging Between Cell States and Low-Codimension Punctures):** The computational-basis ($Z$-stabilizer) codes $\mathcal{C}(A_T)$ and $\mathcal{C}(A_l)$ satisfy $\mathrm{Tr}(\Pi_{A_T}\Pi_{A_l}) / \dim \mathcal{C}(A_T) = 2^{-c_l} \ge 2^{-c_*}$. For any $j \in T$ and $l \in S_{\mathrm{low}}(T)$ such that $\overline{\tau_j}\tau_l$ has non-zero sum on $B_l$ with polar bilinear rank $r_{j, l} = \mathrm{rank}(B_{q_l - q_j}|_{B_l})$,
   $$\eta_{j, l} := \big|\langle \hat{s}_{j, A_T} \mid \hat{s}_{l, B_l} \rangle\big| = 2^{-(c_l + r_{j, l})/2} \ge 2^{-(c_* + r_{j, l})/2} > 0,$$
   and $|\hat{s}_{j, A_T}\rangle, |\hat{s}_{l, B_l}\rangle$ are jointly contained in a stabilizer code $\mathcal{C}_{j, l}$ of dimension at most $2^{c_l + r_{j, l}} \le 2^{c_* + r_{j, l}}$.
2. **(Low-Codimension Puncture Clustering Dichotomy):** For any linear combination $|v_{\mathrm{low}}\rangle = \sum_{l \in S_{\mathrm{low}}(T)} a_l |\hat{s}_{l, B_l}\rangle$ with $k_{\mathrm{low}} \ge 2$ and integer $2 \le r \le k_{\mathrm{low}}$, either at least $r$ of the puncture states $\{|\hat{s}_{l, B_l}\rangle : l \in S_{\mathrm{low}}(T)\}$ lie in a single stabilizer code $\mathcal{C}$ of dimension $\dim \mathcal{C} \le (2 k_{\mathrm{low}})^{4r - 6} \le (2 k_{\mathrm{low}})^{4r}$, or $\{|\hat{s}_{l, B_l}\rangle : l \in S_{\mathrm{low}}(T)\}$ partitions into clusters $I_1, \dots, I_h$ ($|I_q| \le r - 1$) inside stabilizer codes $\mathcal{C}_q$ of dimension $d_q \le (2 k_{\mathrm{low}})^{2(r - 2)}$ such that
   $$\big\||v_{\mathrm{low}}\rangle\big\|_2^2 \ge \frac{1}{2}\sum_{q=1}^h \Big\|\sum_{l \in I_q} a_l |\hat{s}_{l, B_l}\rangle\Big\|_2^2 \qquad\text{and}\qquad \xi(|v_{\mathrm{low}}\rangle) \le (2 k_{\mathrm{low}})^{2r - 3}\big\||v_{\mathrm{low}}\rangle\big\|_2^2.$$

## Description

Applies Sinha–Lovitz code merging and state clustering (arXiv:2610.06819 Lemmas 3.1–3.3) to the low-codimension puncture branch ($k_{\mathrm{low}}(T)$ large) on an intersection flat $A_T$. Because each low-codimension puncture $B_l = A_T \cap A_l$ fills at least a $2^{-c_*}$ fraction of $A_T$, non-orthogonal phase restrictions on $B_l$ have inner product $2^{-(c_l + r_{j,l})/2}$ with $|\hat{s}_{j, A_T}\rangle$ and merge into a stabilizer code of dimension $2^{c_l + r_{j,l}}$, while the collection of low-codimension puncture states either clusters into a bounded-dimension stabilizer code or satisfies a quasi-orthogonal $L^2$-norm lower bound on $A_T$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 5.2 (Proposition 5.2) and arXiv:2610.06819 Section 3.

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: no invocation of S2483 in the proofs.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R10.md`): Minor. Clause 1 holds with $r_{j,l}$ the rank of the polar form of the $\mathbb Z_4$-valued phase $\overline{\tau_j}\tau_l$; $q_j$ is undefined, and I supply the Gauss sum. Clause 2 is Lemma 3.3's proof with $K=k_{\mathrm{low}}
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
