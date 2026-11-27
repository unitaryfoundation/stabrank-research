---
id: S4004
aliases: [S4004]
kind: theorem
title: Bidirectional self-reduction recurrence for Dicke decompositions
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S4001, S4002]
assumes: []
concludes: []
related: [S3186, S3990, S3184]
proofs: [attacks/round35-repair/W2-K-note.md#sec-5, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-71]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [Dicke, subcube-self-reduction, bidirectional-cascade, round35]
statement_sha: b002deacb8962f7c
---

## Statement

Let $k \ge 3$ be odd. Call $(c_l, \phi_l)_{l \in I}$ a **decomposition on** $S$ if $I$ is finite, $\phi_l = \tau_l\mathbf{1}_{W_l}$ as in [[S4000]](2) on $\mathbb{F}_2^S$, and $\sum_{l \in I} c_l\phi_l = \mathbf{1}_{\Lambda_k^{|S|}}$. A **move** replaces a decomposition on $S$ by a decomposition on a set $S'$ with $k \le |S'| < |S|$ in one of two ways.

- **Drop-out** of cost $r$: $S' \subsetneq S$, $\mathcal{Q} := \mathbb{F}_2^{S'} \times \{0\}$, and $D \subseteq I$ with $|D| = r$, $\mathcal{Q} \subseteq W_l$ for $l \in D$ and $\sum_{l \in D} c_l\tau_l \equiv 0$ on $\mathcal{Q}$. The new terms are the non-zero restrictions to $\mathcal{Q}$ of $\phi_l$, $l \in I \setminus D$.
- **Contraction** of cost $r$: an application of [[S4001]] ($r = 1$) or of [[S4002]] ($r = |K|$), with $S' = S \setminus J$ and new terms the non-zero $\gamma_l c_l\tilde\phi_l$.

If a decomposition of $\mathbf{1}_{\Lambda_k^n}$ on $[n]$ with $M$ terms is carried by a finite sequence of moves of costs $r_1, \dots, r_m$ to a decomposition on a set of size $n_{\mathrm{term}} \ge k$, then
$$M \ge \chi(D^{n_{\mathrm{term}}}_k) + \sum_{i=1}^m r_i.$$

## Description

Successor of the refuted [[S3186]], carding route Theorem 7.1(1). The sealed card is a different text. It claims two "complementary branches" that the route does not contain, and three of them are false (referee R19): $\binom{5}{5} = 1 \ne 0$; the bound $n_r\binom{s_*-1}{k-1}$ fails for origin-avoiding $l_*$ ($k = 3$, $n_r = 6$: $10 > 6$); and "S2422 vanishes on every cell of dimension $\ge 6$" fails. It also cites S3180(5) and S3183(3), which do not exist, and repeats the $|D\rangle - |0\rangle$ error of [[S3185]].

The route assumes an optimal decomposition and writes $\chi(D^n_k) = M$. The induction gives the bound for any $M$-term decomposition; the optimal case is then $\chi(D^n_k) \ge \chi(D^{n_{\mathrm{term}}}_k) + \sum r_i$ whenever such a sequence of moves exists. Existence of the moves is the whole question: this card supplies none. A drop-out needs a zero-sum full set ([[S3990]](A)), a contraction needs a large column class ([[S4005]]).

Proof. A drop-out has $\le |I| - r$ terms, exact because the deleted sum vanishes on $\mathcal{Q}$. A contraction has $\le |I| - r$ terms by [[S4001]](2), [[S4002]](2). Terms remain of the form of [[S4000]](2). The final decomposition has at least $\chi(D^{n_{\mathrm{term}}}_k)$ terms since $n_{\mathrm{term}} \ge k$ makes its sum a non-zero multiple of $D^{n_{\mathrm{term}}}_k$.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 5.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 7.1(1).
- `attacks/round35-repair/referee-R19.md`, notes on S3186.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 7.1(1) in place of S3186.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Correct. Each move yields a decomposition with at most $\lvert I\rvert-r$ terms; the term form, the target restriction and $\lvert S\rvert\ge2k+1\ge k+2$ all checked; the end sum is a non-zero multiple of $D^{n_{\mathrm{term}}}_k
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
