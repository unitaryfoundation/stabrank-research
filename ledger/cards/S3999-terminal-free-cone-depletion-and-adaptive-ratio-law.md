---
id: S3999
aliases: [S3999]
kind: theorem
title: Terminal free-cone depletion and adaptive ratio law for the subcube cascade
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3992, S3993, S3997, S3998]
assumes: []
concludes: []
related: [S3184, S2886]
proofs: [attacks/round35-repair/W2-K-note.md#sec-3, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-5]
referees: [attacks/round36-referee/referee-N99.md]
superseded_by:
tags: [Dicke, subcube-cascade, adaptive-stepping, free-cone-depletion, round35]
statement_sha: 5264d0ac89c3f838
---

## Statement

Let a cascade of [[S3997]] stop at step $R$ with $n_R > T_*$. Let $K \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_R)$ be any subfamily, with flats $W_l := A_l \cap \mathcal{Q}_R$, and $K^{(0)}$ and $\mathrm{Ov}_\mu^{\mathrm{cone}}$ as in [[S3992]], [[S3993]] on $\mathcal{Q}_R$. Let $\mu \ge t$.

1. Every $t$-subset $T' \subseteq K^{(0)}$ has $s_0^{\mathcal{Q}_R}(W_{T'}) \le s_1(n_R)$, and
$$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}(K)\big| \le \frac{1}{\binom{\mu}{t}}\binom{|K^{(0)}|}{t}\binom{s_1(n_R)}{k} \le \frac{1}{\binom{\mu}{t}}\binom{M - tR}{t}\binom{s_1(n_R)}{k}.$$
2. Suppose moreover $M \ge \mu$, $\delta_0 \in (0,1)$, $\alpha := \big(\delta_0\binom{\mu}{t}/\binom{M}{t}\big)^{1/k}$, and $s_1(m) = \lfloor \alpha m \rfloor$ for all $m$. Then $\alpha < 1$, $n_R \ge \alpha^R n$, and
$$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}(K)\big| \le \delta_0\binom{n_R}{k}.$$

The bound $n_R \ge \alpha^R n$ holds also when $n_R \le T_*$.

## Description

Successor of [[S3184]](2),(3). These clauses of the root are true (referee R19), but the root is deprecated, and it invoked the refuted [[S3182]]; this card rests on [[S3993]]. Three changes. The bound is stated for every subfamily $K$, not just all of $F_{\mathrm{prop}}^H(\mathcal{Q}_R)$. That is what [[S4007]] needs: $\mathrm{Ov}^{\mathrm{cone}}$ of the deep sub-web is not contained in $\mathrm{Ov}^{\mathrm{cone}}$ of the whole web, so the root's clause alone does not reach it. The hypothesis $M \ge \mu$ makes $\alpha$ well defined and $< 1$; for $M < \mu$ the overlap set is empty. And the proof uses $U = \emptyset$ in [[S3993]].

Proof sketch. Stopping at $R$ with $n_R > T_*$ means no $t$-subset of $F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_R)$ passes the step test, and $|S_R \cap C_0(A_{T'})| = s_0^{\mathcal{Q}_R}(W_{T'})$. Apply [[S3993]] at $U = \emptyset$, then $|K^{(0)}| \le M - tR$ from [[S3998]](2). For clause 2, each transition has $n_i > \lfloor \alpha n_{i-1} \rfloor$, so $n_i > \alpha n_{i-1}$, and $\binom{\lfloor \alpha m \rfloor}{k} \le \alpha^k\binom{m}{k}$ for $\alpha \le 1$.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 3.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 5.1(2),(3) and proof.
- `attacks/round35-repair/referee-R19.md`, notes on S3184.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of S3184(2),(3), for arbitrary subfamilies.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N99.md`): Correct. The stopping test reads $s_0^{\mathcal{Q}_R}(W_{T'}) = |S_R \cap C_0(A_{T'})|$; the double count at $U = \emptyset$ runs over $K^{(0)}$ only; $n_i > \alpha n_{i-1}$ and $\binom{\lfloor \alpha m \rfloor}{k} \le \alpha^k\b
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
